# README — `src/preprocessing.py`

## Rôle

`preprocessing.py` normalise les textes MEDLINE pour que les documents et les requêtes puissent être comparés de façon cohérente.

Le pipeline reprend les règles du Lab 2.

## Pipeline de prétraitement

Pour chaque texte :

1. **Minuscules** : uniformiser la casse avec `lower()`.
2. **Tokenisation** : découper le texte avec `RegexpTokenizer` et l'expression régulière du laboratoire.
3. **Suppression des stop words** : retirer les mots fréquents anglais, à l'aide du corpus NLTK `stopwords`.
4. **Filtrage par longueur** : retirer les tokens d'un seul caractère (`len(token) > 1`).
5. **Stemming** : appliquer `PorterStemmer` pour rapprocher les variantes morphologiques d'un terme.

## Expression régulière

Le module conserve le motif fourni pour le Lab 2 :

```python
REGEX_PATTERN = (
    r'(?:[A-Za-z]\.)+'
    r'|[A-Za-z]+[\-@]\d+(?:\.\d+)?'
    r'|\d+(?:[\.\-]\d+)*%?'
    r'|[A-Za-z]+'
)
```

Il reconnaît différentes formes de tokens : suites de lettres, certaines abréviations, formes alphanumériques et nombres.

## Fonctions principales

### `get_english_stopwords()`

Récupère les stop words anglais depuis NLTK. Si le corpus n'est pas installé, la fonction affiche une erreur indiquant la commande à exécuter :

```powershell
python -m nltk.downloader stopwords
```

### `preprocess_text(text)`

Prend une chaîne de caractères et retourne une liste de tokens prétraités.

Exemple d'utilisation :

```python
from src.preprocessing import preprocess_text

tokens = preprocess_text("Medical treatments are effective.")
print(tokens)
```

La sortie exacte dépend de la tokenisation et du stemming appliqués.

La fonction vérifie également que l'entrée est une chaîne de caractères.

### `preprocess_collection(records)`

Applique `preprocess_text()` à chaque élément d'un dictionnaire `{record_id: texte}` et retourne un dictionnaire `{record_id: liste_de_tokens}`.

Les identifiants sont conservés afin de pouvoir relier les textes transformés aux documents MEDLINE d'origine.

## Dépendances

```powershell
python -m pip install nltk
python -m nltk.downloader stopwords
```

Le téléchargement du corpus `stopwords` est à effectuer une seule fois dans l'environnement Python utilisé par Jupyter.

## Point d'attention : import NLTK et `KeyboardInterrupt`

La version initiale fournie dans l'archive importe NLTK et initialise les stop words dès l'import du module. Cela peut ralentir l'import ou donner l'impression que le notebook est bloqué.

Pour éviter ce problème, on recommande une variante à **imports différés** : déplacer les imports NLTK et l'initialisation du tokenizer, des stop words et du stemmer dans une fonction appelée au premier prétraitement (par exemple `get_nltk_tools()`), puis mémoriser le résultat avec `lru_cache`.

Le Notebook 2 corrigé utilise déjà ce principe dans ses propres cellules. Pour que le Notebook 1 et le Notebook 2 aient une seule implémentation, il faudra également appliquer ce principe dans `src/preprocessing.py`.

## Cohérence scientifique

Il faut appliquer exactement le même pipeline aux documents et aux requêtes. Si les règles diffèrent, deux formes qui devraient correspondre peuvent être représentées différemment et ne plus être rapprochées par le moteur de recherche.

## Ce que ce module ne fait pas

Il ne construit pas le vocabulaire, ne calcule pas TF, DF ou TF-IDF et ne crée pas l'index inversé. Il prépare les tokens qui seront utilisés par le module d'indexation.
