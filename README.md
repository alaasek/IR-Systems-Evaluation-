# Information Retrieval Systems Evaluation

A Python-based academic project focused on the implementation, experimentation, and evaluation of Information Retrieval (IR) models using the **MEDLINE collection**.

The project covers the main stages of an Information Retrieval system, from document preprocessing and indexing to document ranking, retrieval evaluation, and model comparison.

---

## Project Overview

The objective of this project is to study and compare different Information Retrieval models by implementing them and evaluating their effectiveness on the MEDLINE dataset.

The project follows a modular architecture, separating data loading, text preprocessing, indexing, retrieval models, and evaluation.

### Main objectives

- Prepare and preprocess the MEDLINE document collection and queries.
- Build an inverted index and term-document representations.
- Implement classical and probabilistic Information Retrieval models.
- Retrieve and rank relevant documents for user queries.
- Evaluate retrieval effectiveness using standard IR metrics.
- Compare the behavior and performance of different retrieval approaches.

## Information Retrieval Models

The project includes the following models:

| Model | Description |
|---|---|
| VSM | Vector Space Model using cosine similarity |
| LSI | Latent Semantic Indexing using dimensionality reduction |
| Classic BIR | Classical Binary Independence Retrieval |
| Extended BIR | Extended probabilistic retrieval model |
| BM25 | Probabilistic ranking function |
| MLE | Maximum Likelihood Estimation |
| Laplace | Add-one smoothing |
| Jelinek–Mercer | Linear interpolation smoothing |
| Dirichlet | Dirichlet prior smoothing |

The probabilistic models explore different approaches to estimating the relevance of documents to a query.

## Dataset: MEDLINE

The project uses the MEDLINE collection, a standard test collection for Information Retrieval experiments.

The dataset consists of:

- `MED.ALL`: document collection.
- `MED.QRY`: information retrieval queries.
- `MED.REL`: relevance judgments (qrels).
- `MED.REL.OLD`: an additional relevance file supplied with the collection.

The collection contains 1,033 documents and 30 queries.

**Dataset availability:** The raw dataset is not included in this repository. Place the required files in the local `data/` directory before running the notebooks. Obtain the dataset from the course-provided source.

## Project Structure

```text
IR-Systems-Evaluation-/
│
├── notebooks/
│   ├── 01_preparation_MEDLINE.ipynb
│   ├── 02_indexation_MEDLINE.ipynb
│   ├── README_01_preparation_MEDLINE.md
│   └── README_02_indexation_MEDLINE.md
│
├── src/
│   ├── __init__.py
│   ├── config.py
│   ├── data_loader.py
│   ├── preprocessing.py
│   ├── indexing.py
│   ├── experiment.py
│   │
│   ├── models/
│   │   ├── vsm.py
│   │   ├── lsi.py
│   │   ├── bir.py
│   │   ├── extended_bir.py
│   │   ├── bm25.py
│   │   └── language_models.py
│   │
│   ├── evaluation/
│   │   ├── metrics.py
│   │   ├── curves.py
│   │   └── comparision.py
│   │
│   ├── README_config.md
│   ├── README_data_loader.md
│   └── README_preprocessing.md
│
├── results/
│   ├── phase1/
│   └── indexing/
│
├── .gitignore
└── README.md
```

## Methodology

The project is organized into several stages.

### Phase 1 — Data Preparation and Preprocessing

The first stage loads the MEDLINE documents, queries, and relevance judgments.

Text preprocessing includes:

1. Lowercasing.
2. Tokenization using regular expressions.
3. Stop-word removal.
4. Removing tokens that contain only one character.
5. Stemming using the Porter Stemmer.

The resulting documents and queries are represented as lists of processed tokens.

See: `notebooks/01_preparation_MEDLINE.ipynb`

### Phase 2 — Indexing

The second stage builds the representations required by the retrieval models.

It includes:

- Term Frequency (TF).
- Vocabulary construction.
- Term-document frequency matrix.
- Binary term-document matrix.
- Document Frequency (DF).
- Normalized TF.
- Inverse Document Frequency (IDF).
- TF-IDF weighting.
- Weighted inverted index.
- Document length statistics.

The TF-IDF representation is calculated using:

\[
TF_{norm}(t,d)=\frac{TF(t,d)}{\max_{t'}TF(t',d)}
\]

\[
IDF(t)=\log_{10}\left(\frac{N}{DF(t)}+1\right)
\]

\[
TFIDF(t,d)=TF_{norm}(t,d)\times IDF(t)
\]

where:

- \(N\) is the number of documents.
- \(DF(t)\) is the number of documents containing term \(t\).
- \(TF(t,d)\) is the frequency of term \(t\) in document \(d\).

See: `notebooks/02_indexation_MEDLINE.ipynb`

### Phase 3 — Retrieval Models

The retrieval models use the processed collection and index to calculate document-query relevance scores.

The system supports different retrieval approaches:

- Vector-based ranking.
- Latent semantic representation.
- Probabilistic retrieval.
- BM25 ranking.
- Statistical language models with smoothing.

### Phase 4 — Evaluation

The evaluation module provides standard Information Retrieval measures, including:

| Metric | Purpose |
|---|---|
| Precision | Proportion of retrieved documents that are relevant |
| Recall | Proportion of relevant documents that are retrieved |
| F1-score | Harmonic mean of precision and recall |
| Precision@K | Precision among the top K retrieved documents |
| Recall@K | Recall among the top K retrieved documents |
| Average Precision (AP) | Ranking-sensitive measure of retrieval effectiveness |
| Mean Average Precision (MAP) | Mean AP across queries |
| R-Precision | Precision after retrieving R documents |
| Reciprocal Rank (RR) | Reciprocal rank of the first relevant result |
| DCG@20 | Discounted cumulative gain at rank 20 |
| nDCG@20 | Normalized discounted cumulative gain at rank 20 |

The evaluation module also includes precision-recall curves and model comparison utilities.

## Visualizations

The preparation and indexing notebooks include visualizations to help understand the collection and the indexing process.

Examples include:

- Document length distributions.
- Query length distributions.
- Most frequent terms.
- Relevant documents per query.
- Document frequency distribution.
- TF-IDF matrix heatmap.

## Installation and Setup

### Requirements

- Python 3.11 recommended.
- Jupyter Notebook or JupyterLab.
- VS Code (optional).
- Git.

### 1. Clone the repository

```bash
git clone https://github.com/alaasek/IR-Systems-Evaluation-.git
cd IR-Systems-Evaluation-
```

### 2. Create a virtual environment

Windows PowerShell:

```powershell
python -m venv ri_env
.\ri_env\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install numpy pandas matplotlib nltk scikit-learn scipy jupyter
```

### 4. Download NLTK stopwords

```bash
python -m nltk.downloader stopwords
```

### 5. Add the MEDLINE dataset

Create a `data/` directory in the project root and place the following files inside:

```text
data/
├── MED.ALL
├── MED.QRY
└── MED.REL
```

The raw dataset is intentionally excluded from version control.

## Running the Notebooks

Start Jupyter:

```bash
jupyter notebook
```

Or open the project in VS Code and run the notebooks using the Jupyter extension.

Recommended execution order:

1. `01_preparation_MEDLINE.ipynb`
2. `02_indexation_MEDLINE.ipynb`

Run the cells in order, from top to bottom.

The notebooks generate intermediate outputs in the `results/` directory.

## Results

The repository includes generated results from the preparation and indexing stages.

### Phase 1

Examples of generated files:

- `documents_preprocessed.json`
- `queries_preprocessed.json`
- `processed_documents.json`
- `processed_queries.json`
- `qrels.csv`
- `qrels.json`

### Indexing

Examples of generated files:

- `freq.csv`
- `binary.csv`
- `idf.csv`
- `tfidf.csv`
- `document_lengths.csv`
- `inverted_index.json`

These files provide the intermediate representations used by subsequent retrieval and evaluation stages.

## Source Code Organization

The `src/` directory contains reusable project modules.

| Module | Responsibility |
|---|---|
| `config.py` | Central project configuration and paths |
| `data_loader.py` | Loading and validating MEDLINE files |
| `preprocessing.py` | Text normalization and tokenization |
| `indexing.py` | Index construction and term weighting |
| `experiment.py` | Experiment execution and coordination |
| `models/` | Retrieval model implementations |
| `evaluation/` | Evaluation metrics, curves, and comparisons |

Individual README files inside `src/` and `notebooks/` provide further explanations.

## Technologies

- **Python** — Main programming language.
- **NumPy** — Numerical computations.
- **Pandas** — Data manipulation and matrices.
- **Matplotlib** — Data visualization.
- **NLTK** — Tokenization, stop words, and stemming.
- **Scikit-learn** — Machine learning and matrix operations.
- **SciPy** — Scientific computing and sparse matrix operations.
- **Jupyter Notebook** — Interactive experimentation.

## Academic Context

This project was developed as part of an academic Information Retrieval course.

It provides practical experience with the complete Information Retrieval workflow, including document representation, indexing, ranking, evaluation, and comparative analysis.

## Author

**Alaa Sekiou**

Information Retrieval Systems — Academic Project

GitHub: [@alaasek](https://github.com/alaasek)

---

*This repository is intended for educational and research purposes.*
