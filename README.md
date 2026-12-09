# MEDLINE IR Evaluation — LAB 5

USTHB — Information Retrieval — M2 SII — 2026/2027

## 1. Project structure

```text
MEDLINE-IR-EVALUATION/
├── data/
│   ├── MED.ALL
│   ├── MED.QRY
│   └── MED.REL
├── src/
│   ├── __init__.py
│   ├── config.py
│   ├── data_loader.py
│   └── preprocessing.py
├── tests/
│   └── validate_data.py
└── requirements.txt
```

## 2. Create and activate a virtual environment (Windows PowerShell)

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python -m nltk.downloader stopwords
```

If PowerShell blocks activation, you can run the environment's Python directly:
`.\.venv\Scripts\python.exe`

## 3. Validate the dataset

Run from the project root (the folder containing `src/` and `data/`):

```powershell
python -m tests.validate_data
```

Expected core counts from LAB5.pdf and the supplied archive:
- 1,033 documents
- 30 queries
- 696 rows in MED.REL
- qrels refer only to known query and document IDs

The exact number of positive relevance judgments is printed by the script.

## 4. Preprocessing

`src/preprocessing.py` reproduces the tokenizer and preprocessing function from Lab 2:
- lowercase
- the same regular expression
- English stopword removal
- removal of tokens whose length is 1
- Porter stemming

Example:

```python
from src.preprocessing import preprocess_text

tokens = preprocess_text("Large language models improve information retrieval.")
print(tokens)
```

## 5. Parameters explicitly stated in LAB5.pdf

- LSI: k = 100
- BM25: k1 = 1.2, b = 0.75
- Jelinek–Mercer: lambda = 0.2

Dirichlet smoothing must use the mu formula from the previous lab. That formula will be carried over only after checking the exact previous-lab instruction/code.
