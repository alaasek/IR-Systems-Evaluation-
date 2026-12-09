"""
Prétraitement MEDLINE — pipeline du Lab 2.

Les imports NLTK sont volontairement différés jusqu'au premier appel de
preprocess_text(). Ainsi, importer src.preprocessing ne déclenche pas
immédiatement le chargement de toute la bibliothèque NLTK.
"""
import re
from functools import lru_cache

REGEX_PATTERN = (
    r"(?:[A-Za-z]\.)+"
    r"|[A-Za-z]+[\-@]\d+(?:\.\d+)?"
    r"|\d+(?:[\.\-]\d+)*%?"
    r"|[A-Za-z]+"
)


@lru_cache(maxsize=1)
def _get_nltk_tools():
    """Charge NLTK une seule fois, au premier prétraitement."""
    from nltk.tokenize import RegexpTokenizer
    from nltk.corpus import stopwords
    from nltk.stem import PorterStemmer

    tokenizer = RegexpTokenizer(REGEX_PATTERN)
    stop_words = set(stopwords.words("english"))
    stemmer = PorterStemmer()
    return tokenizer, stop_words, stemmer


def preprocess_text(text):
    """Tokenisation, minuscules, stopwords, filtre longueur et stemming."""
    tokenizer, stop_words, stemmer = _get_nltk_tools()
    tokens = tokenizer.tokenize(str(text).lower())
    return [
        stemmer.stem(token)
        for token in tokens
        if token not in stop_words and len(token) > 1
    ]


def preprocess_collection(collection):
    """
    Prétraite une collection en conservant ses identifiants.

    Accepte :
      - dict {identifiant: texte} -> dict {identifiant: liste de tokens}
      - list/tuple de textes -> liste de listes de tokens
    """
    if isinstance(collection, dict):
        return {
            identifier: preprocess_text(text)
            for identifier, text in collection.items()
        }
    if isinstance(collection, (list, tuple)):
        return [preprocess_text(text) for text in collection]
    raise TypeError(
        "collection doit être un dictionnaire, une liste ou un tuple."
    )
