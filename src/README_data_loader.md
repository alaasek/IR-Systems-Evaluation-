# README — `src/data_loader.py`

## Rôle

`data_loader.py` lit les fichiers MEDLINE et convertit leur contenu en structures Python utilisables par le projet.

Il sépare le chargement des documents, le chargement des requêtes et la lecture des jugements de pertinence.

## Fonctions

### 1. `load_medline_records(file_path)`

**Entrée :** chemin vers `MED.ALL` ou `MED.QRY`.

**Sortie :** dictionnaire `{identifiant: texte}`.

Le format MEDLINE utilise notamment :

- `.I` pour commencer un enregistrement et annoncer son identifiant ;
- `.W` pour commencer le texte à récupérer.

La fonction lit le fichier ligne par ligne. Lorsqu'elle rencontre un nouvel identifiant `.I`, elle sauvegarde l'enregistrement précédent. Elle rassemble les lignes de texte en une seule chaîne.

Elle vérifie également :
- que le fichier existe ;
- que les enregistrements possèdent un texte ;
- qu'un identifiant n'est pas dupliqué ;
- qu'au moins un enregistrement a été lu.

### 2. `load_qrels(file_path)`

**Entrée :** chemin vers `MED.REL`.

**Sortie :** dictionnaire imbriqué :

```python
{
    query_id: {
        document_id: relevance_grade
    }
}
```

Chaque ligne du fichier doit contenir quatre colonnes :

```text
query_id iteration document_id relevance
```

La fonction convertit les valeurs en entiers, vérifie le format des lignes et détecte les jugements dupliqués.

Les qrels indiquent quels documents sont considérés pertinents pour chaque requête. Ils servent à évaluer les modèles, pas à construire le texte des documents.

### 3. `load_dataset(...)`

Cette fonction orchestre le chargement :

```python
documents = load_medline_records(documents_file)
queries = load_medline_records(queries_file)
qrels = load_qrels(qrels_file)
```

Elle vérifie ensuite que les identifiants de requête et de document présents dans les qrels existent réellement dans les collections chargées.

**Valeur retournée :**

```python
documents, queries, qrels
```

## Exemple d'utilisation

Depuis la racine du projet :

```python
from src.data_loader import load_dataset

documents, queries, qrels = load_dataset()

print(len(documents))
print(len(queries))
print(len(qrels))
```

Quantités attendues pour ce corpus :
- 1 033 documents ;
- 30 requêtes ;
- 696 jugements dans `MED.REL`.

## Gestion des erreurs

Le module déclenche des erreurs explicites en cas de :
- fichier absent ;
- ligne qrels mal formée ;
- valeur non entière ;
- identifiant dupliqué ;
- texte absent dans un enregistrement ;
- référence à une requête ou un document inconnu.

Ces contrôles permettent de détecter les problèmes de données dès le chargement.

## Dépendances

- `pathlib`, `re` et `typing` : bibliothèque standard Python ;
- `src.config` : chemins par défaut des trois fichiers MEDLINE.

## Ce que ce module ne fait pas

Il ne supprime pas les stop words, ne fait pas de stemming, ne calcule pas TF-IDF et ne classe pas les documents. Ces opérations appartiennent aux étapes suivantes.
