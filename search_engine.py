"""Moteur BM25 et préparation des requêtes."""
import json, math
from collections import Counter
from pathlib import Path
import pandas as pd
import spacy
from pipeline import normalize_text, FRENCH_STOPWORDS, WHITELIST, K1, B, load_nlp

ROOT = Path(__file__).resolve().parent
INDEX_DIR = ROOT / "index"

class MedicalSearchEngine:
    def __init__(self):
        self.nlp = load_nlp()
        self.index = json.loads((INDEX_DIR/"index.json").read_text(encoding="utf-8"))
        self.docs = pd.read_csv(INDEX_DIR/"docs.csv").fillna("")
        self.stats = json.loads((INDEX_DIR/"stats.json").read_text(encoding="utf-8"))
        self.n_docs = self.stats["n_docs"]
        self.avgdl = self.stats["avgdl"]
        self.k1 = self.stats.get("k1", K1)
        self.b = self.stats.get("b", B)
        self.doc_lengths = dict(zip(self.docs.doc_id, self.docs.longueur_tokens.astype(int)))

    def tokenize_query(self, query):
        cleaned = normalize_text(query)
        doc = self.nlp(cleaned)
        terms = []
        for token in doc:
            lemma = token.lemma_.lower().strip()
            if lemma and lemma not in FRENCH_STOPWORDS and (len(lemma) >= 2 or lemma in WHITELIST):
                terms.append(lemma)
        return terms

    def search(self, query, top_k=10):
        terms = self.tokenize_query(query)
        if not terms:
            return [], terms
        scores = Counter()
        for term in terms:
            postings = self.index.get(term, {})
            df = len(postings)
            if df == 0:
                continue
            idf = math.log(1 + (self.n_docs - df + 0.5)/(df + 0.5))
            for doc_id, positions in postings.items():
                tf = len(positions)
                dl = self.doc_lengths.get(doc_id, 0)
                denominator = tf + self.k1*(1-self.b+self.b*(dl/self.avgdl if self.avgdl else 0))
                scores[doc_id] += idf * (tf*(self.k1+1)/denominator)
        docs_by_id = self.docs.set_index("doc_id").to_dict("index")
        results = []
        for doc_id, score in scores.most_common(top_k):
            row = docs_by_id.get(doc_id, {})
            text = str(row.get("texte", ""))
            # Extrait simple autour de la première occurrence d'un terme de requête.
            low = text.lower()
            position = next((low.find(t) for t in query.lower().split() if low.find(t) >= 0), 0)
            start, end = max(0, position-100), min(len(text), position+260)
            excerpt = ("..." if start else "") + text[start:end].replace("\n", " ") + ("..." if end < len(text) else "")
            results.append({
                "doc_id": doc_id,
                "titre": row.get("titre", doc_id),
                "score": round(float(score), 4),
                "extrait": excerpt
            })
        return results, terms
