# 🔎 MedSearch
### Medical Information Retrieval System

<p align="center">
  <strong>A French Medical Search Engine Based on Inverted Indexing and BM25 Ranking</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?logo=python" alt="Python"/>
  <img src="https://img.shields.io/badge/Streamlit-Application-FF4B4B?logo=streamlit" alt="Streamlit"/>
  <img src="https://img.shields.io/badge/Information-Retrieval-purple" alt="Information Retrieval"/>
  <img src="https://img.shields.io/badge/Ranking-BM25-green" alt="BM25"/>
</p>

---

## 📌 Overview

**MedSearch** is a medical information retrieval system developed to search and retrieve relevant documents about **mechanical ventilation in intensive care**.

The application processes a collection of French medical documents, builds an inverted index and uses the **BM25 ranking algorithm** to identify the most relevant documents according to a user's search query.

MedSearch provides an interactive interface that allows users to search medical information, explore ranked results, view relevance scores and consult document excerpts.

## 🎯 Project Objectives

- Develop a functional medical information retrieval system.
- Process a collection of French medical documents.
- Apply Natural Language Processing (NLP) techniques.
- Build a vocabulary and an inverted index.
- Implement BM25 for document relevance ranking.
- Retrieve relevant documents based on user queries.
- Develop an interactive search interface.

## ✨ Main Features

- 🔍 Medical document search.
- 🇫🇷 French text preprocessing.
- 🧹 Text cleaning and normalization.
- 🔤 Tokenization.
- 🚫 Stopword removal.
- 🧠 Lemmatization using spaCy.
- 📖 Vocabulary construction.
- 📚 Inverted index generation.
- 📊 TF, DF and IDF statistics.
- ⚖️ BM25 relevance scoring.
- 🏆 Ranked search results.
- 📄 Document titles and text excerpts.
- 📑 Full-document consultation.
- 🖥️ Interactive Streamlit interface.

---

## 🖥️ Application Screenshots

### 🏠 1. Home Page

<p align="center">
  <img src="Accueil.png" alt="MedSearch Home Page" width="850"/>
</p>

### 🔍 2. Search Results

<p align="center">
  <img src="Accueil%20Resultat.png" alt="MedSearch Search Results" width="850"/>
</p>

### ℹ️ 3. About MedSearch

<p align="center">
  <img src="%C3%80%20propos.png" alt="About MedSearch" width="850"/>
</p>

---

## 🏗️ System Architecture

MedSearch follows a modular architecture organized into four main layers.

<div align="center">

<table>
<tr>
<td align="center" bgcolor="#E8F0FE">
<h3>📚 1. DOCUMENT COLLECTION</h3>
<strong>Medical Document Corpus</strong>
<br/><br/>
Mechanical Ventilation<br/>
Intensive Care Documents<br/>
French Medical Texts
</td>
</tr>
<tr><td align="center">⬇️</td></tr>
<tr>
<td align="center" bgcolor="#E8F5E9">
<h3>⚙️ 2. PREPROCESSING & INDEXING</h3>
<strong>pipeline.py</strong>
<br/><br/>
Text Cleaning<br/>
↓<br/>
Tokenization<br/>
↓<br/>
Stopword Removal<br/>
↓<br/>
Lemmatization<br/>
↓<br/>
Vocabulary Construction<br/>
↓<br/>
Inverted Index Generation
</td>
</tr>
<tr><td align="center">⬇️</td></tr>
<tr>
<td align="center" bgcolor="#FFF3E0">
<h3>🔎 3. SEARCH ENGINE</h3>
<strong>search_engine.py</strong>
<br/><br/>
Query Processing<br/>
↓<br/>
Candidate Document Retrieval<br/>
↓<br/>
BM25 Score Calculation<br/>
↓<br/>
Document Ranking
</td>
</tr>
<tr><td align="center">⬇️</td></tr>
<tr>
<td align="center" bgcolor="#F3E8FF">
<h3>🖥️ 4. PRESENTATION LAYER</h3>
<strong>app.py + style.css</strong>
<br/><br/>
Search Interface<br/>
↓<br/>
Ranked Search Results<br/>
↓<br/>
Document Titles & Scores<br/>
↓<br/>
Relevant Excerpts<br/>
↓<br/>
Full Document Consultation
</td>
</tr>
</table>

</div>

### Architecture Components

| Component | Description |
|---|---|
| `pipeline.py` | Text preprocessing and index construction |
| `index/` | Stores the inverted index and statistics |
| `search_engine.py` | Query processing and BM25 ranking |
| `app.py` | Streamlit application |
| `style.css` | Interface design and styling |

### Data Flow

<p align="center">
  <strong>Medical Corpus → Preprocessing → Inverted Index → Search Query → BM25 Ranking → Relevant Documents</strong>
</p>

---

## 🧠 Information Retrieval Model

MedSearch uses the **BM25 (Best Matching 25)** algorithm to calculate the relevance of documents with respect to a search query.

### BM25 Formula

\[
BM25(d,q)=\sum_{t\in q} IDF(t)\cdot
\frac{TF(t,d)(k_1+1)}
{TF(t,d)+k_1(1-b+b\frac{|d|}{avgdl})}
\]

### Parameters

| Parameter | Description | Value |
|---|---|---:|
| `TF(t,d)` | Frequency of term t in document d | — |
| `IDF(t)` | Inverse document frequency | — |
| `|d|` | Document length | — |
| `avgdl` | Average document length | — |
| `k1` | Term frequency saturation parameter | 1.2 |
| `b` | Document length normalization parameter | 0.75 |

BM25 takes into account term frequency, term rarity and document length to calculate relevance scores.

Documents are sorted in descending order of their BM25 scores.

---

## 📊 Indexing Statistics

The current indexing process produced the following results:

| Metric | Value |
|---|---:|
| Indexed documents | 53 |
| Unique terms | 43,846 |
| Average document length | 29,753.7 tokens |
| BM25 parameter k1 | 1.2 |
| BM25 parameter b | 0.75 |

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Streamlit | Web application interface |
| spaCy | French NLP and lemmatization |
| NLTK | Text processing |
| Pandas | Data manipulation |
| JSON | Index storage |
| CSS | Interface styling |
| BM25 | Document relevance ranking |

---

## 📁 Project Structure

```text
MedSearch/
│
├── app.py                  # Main Streamlit application
├── pipeline.py             # Preprocessing and indexing
├── search_engine.py        # Search and BM25 ranking
├── style.css               # Application styling
├── requirements.txt        # Python dependencies
│
├── data/
│   └── Reanimation/        # Medical document corpus
│
└── index/
    ├── index.json          # Inverted index
    ├── docs.csv            # Document information
    ├── stats.json          # Indexing statistics
    └── vocab.csv           # Vocabulary
```

---

## ⚙️ Installation and Execution

### 1. Clone the Repository

```bash
git clone https://github.com/Ameni-Rattouli/MedSearch.git
cd MedSearch
```

### 2. Install Dependencies

```bash
py -m pip install -r requirements.txt
```

### 3. Prepare the Medical Corpus

Place the medical documents inside:

```text
data/Reanimation/
```

If the corpus is not included in the repository, obtain the authorized dataset separately and place it in the expected directory.

### 4. Build the Index

Run the indexing pipeline:

```bash
py pipeline.py
```

This step performs text preprocessing, vocabulary construction and inverted index generation.

### 5. Launch the Application

```bash
py -m streamlit run app.py
```

Open the local URL displayed in the terminal to access MedSearch.

---

## 🔄 How MedSearch Works

1. **Document Collection:** Load the medical document corpus.
2. **Preprocessing:** Clean and normalize the documents.
3. **Tokenization:** Split text into individual terms.
4. **Stopword Removal:** Remove common French words.
5. **Lemmatization:** Reduce words to their base forms.
6. **Indexing:** Build the vocabulary and inverted index.
7. **Query Processing:** Apply preprocessing to the user's query.
8. **Candidate Retrieval:** Identify documents containing query terms.
9. **BM25 Ranking:** Calculate relevance scores.
10. **Results Display:** Present the most relevant documents.

---

## ⚠️ Limitations

- Search quality depends on the corpus and preprocessing quality.
- The system retrieves existing documents rather than generating new answers.
- BM25 scores represent document relevance, not medical accuracy.
- The application is an academic information retrieval project and does not replace professional medical judgment.

## 🚀 Future Improvements

- Expand the medical document collection.
- Improve query processing and linguistic normalization.
- Add semantic search capabilities.
- Compare BM25 with TF-IDF.
- Evaluate retrieval performance using Precision@K, Recall@K and MAP.
- Improve the user interface and search experience.

---



**Ameni Rattouli**
ameniratouli33@gmail.com

## 🎓 Academic Context

**Mini-Project:** Indexing and Information Retrieval

**Topic:** Mechanical Ventilation in Intensive Care


---

<p align="center">
  <strong>MedSearch — Making Medical Information Easier to Find.</strong>
</p>
