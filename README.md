# Mini-projet — Indexation et recherche d'information médicale

## Objectif
Créer un moteur de recherche documentaire en français spécialisé dans la réanimation médicale. Le projet comprend le prétraitement linguistique, la construction d'un vocabulaire, les statistiques TF/DF/IDF, un index inversé, le classement BM25 et une interface Streamlit.

## Fichiers
- `pipeline.py` : chargement, nettoyage, lemmatisation et indexation.
- `search_engine.py` : recherche et classement BM25.
- `app.py` : interface Web.
- `data/corpus/` : fichiers `.txt` à indexer.
- `index/` : fichiers générés lors de l'exécution.
- `rapport_synthetique.md` : rapport à finaliser après les tests.
- `GUIDE_DEMARRAGE.txt` : instructions rapides.

## Important concernant le corpus
Le fichier `document_demo_ventilation_mecanique.txt` est un texte pédagogique fictif inclus uniquement pour faire un premier essai. Il ne provient PAS de l'archive du professeur. Pour le rendu universitaire, télécharge l'archive indiquée dans l'énoncé, décompresse-la et place les fichiers `.txt` dans `data/corpus/`. Supprime le fichier de démonstration si tu utilises le corpus officiel afin de ne pas mélanger les sources.

## Installation (Windows)
Dans un terminal ouvert dans ce dossier :

```bash
python -m venv .venv
.venv\\Scripts\\activate
pip install -r requirements.txt
python -m spacy download fr_core_news_md
```

## Exécution
```bash
python pipeline.py
streamlit run app.py
```

Requêtes de test : `ventilation mécanique`, `insuffisance respiratoire`, `oxygène FiO2`, `PEEP`.

## Méthode
Le classement utilise BM25 avec `k1=1.2` et `b=0.75`. L'IDF est la variante BM25 : `log(1 + (N - DF + 0.5) / (DF + 0.5))`.

Les résultats et statistiques finaux doivent être calculés sur le corpus réel. Ne pas inventer le nombre de documents, la taille du vocabulaire ou les performances.

## Interface MedSearch - nouveau design
Interface Streamlit redesignée : barre laterale bleu nuit, banniere, recherche,
cartes statistiques, resultats avec surlignage, pages A propos / Statistiques / Guide.
Le style est centralise dans `style.css`. Le pipeline et le moteur BM25 sont conserves.
