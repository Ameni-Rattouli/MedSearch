# Rapport synthétique — Mini moteur de recherche médicale

## 1. Objectif
L'objectif est de concevoir un moteur de recherche documentaire pour un corpus textuel français spécialisé dans la réanimation médicale. Le système prétraite les documents, construit un index inversé et classe les résultats selon leur pertinence.

## 2. Démarche et choix techniques
Chaque fichier `.txt` est chargé comme un document distinct. Les textes sont convertis en minuscules, les accents sont normalisés, les caractères non alphabétiques sont nettoyés et les espaces multiples sont réduits. Les textes sont tokenisés et lemmatisés avec spaCy (`fr_core_news_md`). Les mots vides français sont filtrés. Une liste blanche préserve les sigles médicaux O2, FiO2, pH et PEEP.

Le vocabulaire est construit à partir des lemmes. Le programme calcule TF, DF et IDF, puis construit un index inversé qui associe chaque terme aux identifiants des documents et aux positions de ses occurrences. Les fichiers produits sont `index.json`, `vocab.csv`, `docs.csv` et `stats.json`.

Le classement repose sur BM25 avec `k1=1.2` et `b=0.75`. L'interface Streamlit permet de saisir une requête, d'afficher les termes après prétraitement et de consulter les meilleurs résultats avec leur score et un extrait.

## 3. Tests et résultats
Après indexation du corpus officiel, tester :
- `ventilation mécanique`
- `insuffisance respiratoire`
- `oxygène FiO2`
- `PEEP`

À compléter avec les résultats réellement obtenus : nombre de documents indexés : **[à renseigner]** ; taille du vocabulaire : **[à renseigner]** ; exemples de résultats pertinents : **[à renseigner]**.

## 4. Difficultés et améliorations
Les difficultés possibles concernent l'encodage des fichiers, l'hétérogénéité des textes, la conservation des sigles médicaux et l'installation du modèle spaCy. Des améliorations possibles sont l'extraction automatique des titres, la mise en évidence des mots recherchés, la prise en charge de synonymes médicaux et l'évaluation de la qualité du classement.

## 5. Limite de la version fournie
Un document pédagogique fictif est inclus pour vérifier le fonctionnement initial. Il ne provient pas de l'archive de l'enseignant. Les statistiques et exemples définitifs doivent être produits après indexation du corpus officiel.
