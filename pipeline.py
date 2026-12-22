"""
Mini moteur de recherche médical — Indexation et Recherche d'Information
Pipeline conforme au sujet : chargement, nettoyage, tokenisation, stopwords,
lemmatisation, TF/DF/IDF, index inversé et BM25.
"""
from __future__ import annotations
import argparse, json, math, re, unicodedata
from collections import Counter, defaultdict
from pathlib import Path
import pandas as pd
import spacy

ROOT = Path(__file__).resolve().parent
CORPUS_DIR = ROOT / "data" / "Reanimation"
INDEX_DIR = ROOT / "index"
K1, B = 1.2, 0.75

# Sigles médicaux à préserver, même s'ils sont courts.
WHITELIST = {"o2", "fio2", "ph", "peep"}
FRENCH_STOPWORDS = {
    "alors","au","aucuns","aussi","autre","avant","avec","avoir","bon","car",
    "ce","cela","ces","ceux","chaque","ci","comme","comment","dans","des",
    "du","dedans","dehors","depuis","devrait","doit","donc","dos","droite",
    "début","elle","elles","en","encore","essai","est","et","eu","fait",
    "faites","fois","font","force","haut","hors","ici","il","ils","je",
    "juste","la","le","les","leur","là","ma","maintenant","mais","mes",
    "mine","moins","mon","mot","même","ni","nommés","notre","nous","ou",
    "où","par","parce","parole","pas","personnes","peut","peu","pièce",
    "plupart","pour","pourquoi","quand","que","quel","quelle","quelles",
    "quels","qui","sa","sans","ses","seulement","si","sien","son","sont",
    "sous","soyez","sujet","sur","ta","tandis","tellement","tels","tes",
    "ton","tous","tout","trop","très","tu","voient","vont","votre","vous",
    "vu","ça","étaient","état","étions","été","être"
}

def load_nlp():
    try:
        return spacy.load("fr_core_news_md")
    except OSError as exc:
        raise SystemExit(
            "Modèle spaCy manquant. Exécutez : "
            "python -m spacy download fr_core_news_md"
        ) from exc

def load_corpus(folder: Path) -> dict[str, str]:
    """Charge chaque fichier .txt sous la forme {doc_id: texte}."""
    docs = {}
    for path in sorted(folder.rglob("*.txt")):
        try:
            docs[path.stem] = path.read_text(encoding="utf-8", errors="ignore")
        except OSError as e:
            print(f"Fichier ignoré {path}: {e}")
    if not docs:
        raise SystemExit(
            f"Aucun fichier .txt trouvé dans {folder}. "
            "Ajoutez les fichiers du corpus dans data/corpus/."
        )
    return docs

def normalize_text(text: str) -> str:
    """Minuscules, accents normalisés, ponctuation/chiffres supprimés, espaces réduits."""
    text = text.lower()
    # Protéger les sigles avant la suppression des chiffres.
    protected = {
        "zzfiozz": r"\bfio\s*2\b|\bfio2\b",
        "zzozz": r"\bo\s*2\b|\bo2\b",
        "zzphzz": r"\bp\s*h\b|\bph\b",
        "zzpeepzz": r"\bpeep\b",
    }
    for placeholder, pattern in protected.items():
        text = re.sub(pattern, f" {placeholder} ", text)
    text = "".join(
        c for c in unicodedata.normalize("NFD", text)
        if unicodedata.category(c) != "Mn"
    )
    text = re.sub(r"[^a-z\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    for placeholder, acronym in {
        "zzfiozz": "fio2", "zzozz": "o2", "zzphzz": "ph", "zzpeepzz": "peep"
    }.items():
        text = text.replace(placeholder, acronym)
    return text

def process_document(text: str, nlp) -> list[str]:
    cleaned = normalize_text(text)
    doc = nlp(cleaned)
    tokens = []
    for token in doc:
        lemma = token.lemma_.lower().strip()
        if not lemma or token.is_space or token.is_punct:
            continue
        if lemma in FRENCH_STOPWORDS and lemma not in WHITELIST:
            continue
        if len(lemma) < 2 and lemma not in WHITELIST:
            continue
        # Après nettoyage, les acronymes restent des unités lexicales.
        tokens.append(lemma)
    return tokens

def build_index(tokenized: dict[str, list[str]]):
    """Construit TF, DF, IDF et index inversé avec positions."""
    inverted = defaultdict(dict)
    df = Counter()
    tf_by_doc = {}
    lengths = {}
    for doc_id, tokens in tokenized.items():
        lengths[doc_id] = len(tokens)
        counts = Counter(tokens)
        tf_by_doc[doc_id] = counts
        for term, frequency in counts.items():
            df[term] += 1
        for position, term in enumerate(tokens):
            inverted[term].setdefault(doc_id, []).append(position)

    n_docs = len(tokenized)
    idf = {
        term: math.log(1 + (n_docs - doc_freq + 0.5) / (doc_freq + 0.5))
        for term, doc_freq in df.items()
    }
    avgdl = sum(lengths.values()) / n_docs if n_docs else 0.0
    return inverted, tf_by_doc, df, idf, lengths, avgdl

def save_outputs(raw_docs, tokenized, inverted, tf_by_doc, df, idf, lengths, avgdl):
    INDEX_DIR.mkdir(parents=True, exist_ok=True)
    with (INDEX_DIR / "index.json").open("w", encoding="utf-8") as f:
        json.dump(inverted, f, ensure_ascii=False, indent=2)

    vocab_rows = []
    for term in sorted(df):
        vocab_rows.append({
            "terme": term,
            "df": int(df[term]),
            "idf": float(idf[term]),
            "tf_total": int(sum(counts.get(term, 0) for counts in tf_by_doc.values()))
        })
    pd.DataFrame(vocab_rows).to_csv(INDEX_DIR/"vocab.csv", index=False, encoding="utf-8-sig")

    metadata = []
    for doc_id, raw_text in raw_docs.items():
        metadata.append({
            "doc_id": doc_id,
            "titre": doc_id.replace("_", " ").replace("-", " ").title(),
            "longueur_tokens": lengths[doc_id],
            "texte": raw_text
        })
    pd.DataFrame(metadata).to_csv(INDEX_DIR/"docs.csv", index=False, encoding="utf-8-sig")

    with (INDEX_DIR/"stats.json").open("w", encoding="utf-8") as f:
        json.dump({"n_docs": len(raw_docs), "avgdl": avgdl, "k1": K1, "b": B},
                  f, ensure_ascii=False, indent=2)

def build_pipeline():
    raw_docs = load_corpus(CORPUS_DIR)
    nlp = load_nlp()
    tokenized = {doc_id: process_document(text, nlp)
                 for doc_id, text in raw_docs.items()}
    inverted, tf_by_doc, df, idf, lengths, avgdl = build_index(tokenized)
    save_outputs(raw_docs, tokenized, inverted, tf_by_doc, df, idf, lengths, avgdl)
    print(f"Indexation terminée : {len(raw_docs)} documents, {len(df)} termes uniques.")
    print(f"Fichiers générés dans : {INDEX_DIR}")

if __name__ == "__main__":
    build_pipeline()
