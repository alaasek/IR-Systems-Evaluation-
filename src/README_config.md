# README — `src/config.py`

## Rôle

`config.py` centralise les chemins du projet, les paramètres des modèles et les quantités attendues du corpus.

L'objectif est d'éviter de répéter les mêmes chemins et constantes dans plusieurs fichiers Python ou notebooks.

## Éléments définis

### Racine du projet et dossier de données

```python
PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data"
```

- `__file__` désigne le fichier `config.py`.
- `resolve()` obtient son chemin absolu.
- `parents[1]` remonte jusqu'au dossier racine du projet.
- `DATA_DIR` désigne le dossier `data/`.

### Chemins des données

```python
DOCUMENTS_FILE = DATA_DIR / "MED.ALL"
QUERIES_FILE = DATA_DIR / "MED.QRY"
QRELS_FILE = DATA_DIR / "MED.REL"
```

Ces variables indiquent au chargeur où trouver les documents, les requêtes et les jugements de pertinence.

### Paramètres des modèles

| Constante | Valeur | Utilisation |
|---|---:|---|
| `LSI_K` | 100 | Nombre de dimensions latentes LSI |
| `BM25_K1` | 1.2 | Paramètre de saturation TF de BM25 |
| `BM25_B` | 0.75 | Paramètre de normalisation de longueur de BM25 |
| `JELINEK_MERCER_LAMBDA` | 0.2 | Paramètre de lissage Jelinek–Mercer |

Ces valeurs doivent correspondre aux consignes du sujet de laboratoire.

### Quantités attendues

```python
EXPECTED_DOCUMENTS = 1033
EXPECTED_QUERIES = 30
```

Ces constantes servent aux contrôles de cohérence du corpus.

## Pourquoi centraliser ?

Si une valeur doit changer, on la modifie dans un seul fichier. Les autres modules importent ensuite la constante :

```python
from src.config import BM25_K1, BM25_B
```

## Dépendances

`pathlib` fait partie de la bibliothèque standard de Python. Aucune installation supplémentaire n'est nécessaire.

## Attention

Ce fichier ne charge pas les données et ne calcule aucun score. Il ne fait que définir des chemins et des paramètres.
