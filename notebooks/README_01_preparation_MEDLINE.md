# README — Notebook 1 : Préparation de MEDLINE

## Objectif

Ce notebook correspond à la **Phase 1 du projet de Recherche d'Information (RI)**. Il charge le corpus MEDLINE, prépare les textes, vérifie leur contenu et produit des visualisations descriptives.

Il répond à la question : **« Mes données sont-elles correctement chargées et préparées avant l'indexation ? »**

## Fichiers nécessaires

Le notebook doit être placé dans le projet, par exemple dans `notebooks/`, avec cette structure :

```text
ProjetRI/
├── data/
│   ├── MED.ALL
│   ├── MED.QRY
│   └── MED.REL
├── src/
│   ├── __init__.py
│   ├── config.py
│   ├── data_loader.py
│   └── preprocessing.py
└── notebooks/
    └── 01_preparation_MEDLINE_visualisations_corrige.ipynb
```

## Déroulement du notebook

1. **Préparer l'environnement** : retrouver la racine du projet et ajouter celle-ci au chemin de recherche Python (`sys.path`).
2. **Importer les modules** : importer les fonctions de `src/`.
3. **Charger MEDLINE** : récupérer les documents, les requêtes et les jugements de pertinence.
4. **Prétraiter les textes** : appliquer le même traitement aux documents et aux requêtes.
5. **Examiner des exemples** : comparer quelques textes bruts avec leurs tokens prétraités.
6. **Explorer le corpus** : calculer les longueurs, les fréquences et les statistiques descriptives.
7. **Visualiser les données** :
   - longueur des documents avant/après prétraitement ;
   - nombre de tokens par requête ;
   - 20 termes les plus fréquents ;
   - nombre de documents pertinents par requête.
8. **Produire un tableau récapitulatif** : nombre de documents, requêtes, jugements, taille du vocabulaire et statistiques de longueur.
9. **Sauvegarder les résultats** dans `results/phase1/`.

## Données attendues

- `MED.ALL` : documents du corpus.
- `MED.QRY` : requêtes à traiter.
- `MED.REL` : jugements de pertinence (qrels).

Le corpus utilisé contient normalement 1 033 documents et 30 requêtes. Le nombre de jugements est vérifié à partir du fichier `MED.REL`.

## Résultats produits

Après exécution, le notebook enregistre :

```text
results/
└── phase1/
    ├── documents_preprocessed.json
    ├── queries_preprocessed.json
    └── qrels.csv
```

Les deux fichiers JSON conservent les identifiants et les tokens prétraités. Le CSV contient les jugements de pertinence.

## Exécution

Depuis la racine du projet, sélectionner le kernel Python de l'environnement virtuel du projet dans VS Code, ouvrir le notebook et exécuter les cellules dans l'ordre.

Dépendances principales :

```powershell
python -m pip install numpy pandas matplotlib nltk
python -m nltk.downloader stopwords
```

## Point important

Ce notebook importe `preprocess_collection` depuis `src/preprocessing.py`. Il faut donc que ce module soit fonctionnel et que le corpus NLTK `stopwords` soit installé dans le même environnement Python que le kernel Jupyter.

Si l'import NLTK bloque ou provoque un `KeyboardInterrupt`, utiliser une version de `preprocessing.py` qui charge NLTK à la demande (imports différés), puis redémarrer le kernel.

## Place dans le projet

Le Notebook 1 prépare les données. Ses résultats et les mêmes fonctions de prétraitement servent de base à l'indexation et aux modèles de recherche des phases suivantes.
