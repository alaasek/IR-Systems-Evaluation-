# README — Notebook 2 : Indexation de MEDLINE

## Objectif

Ce notebook correspond à la **Phase 2 : Indexation**. Il transforme les documents prétraités en représentations numériques et en structures d'indexation qui seront utilisées par les modèles de recherche d'information.

Il répond à la question : **« Comment représenter efficacement les documents pour pouvoir les rechercher et les classer ? »**

## Prérequis

- Les fichiers `MED.ALL`, `MED.QRY` et `MED.REL` dans `data/`.
- Les modules `src/config.py` et `src/data_loader.py`.
- Python avec `numpy`, `pandas`, `matplotlib` et `nltk`.
- Le corpus NLTK `stopwords`.

Le notebook charge lui-même les données et définit dans ses cellules les fonctions de prétraitement avec chargement différé de NLTK. Il ne dépend donc pas d'un import direct de `src.preprocessing` pour cette étape.

## Déroulement du notebook

1. **Imports et configuration** : bibliothèques scientifiques, recherche de la racine du projet et import du chargeur.
2. **Chargement** : lecture des documents, requêtes et qrels.
3. **Prétraitement** : minuscules, tokenisation par expression régulière, suppression des stop words anglais, suppression des tokens d'un caractère et Porter stemming.
4. **Fréquences TF** : compter les occurrences de chaque terme dans chaque document.
5. **Vocabulaire** : construire la liste des termes distincts et les correspondances terme-indice et document-colonne.
6. **Matrice TF** : créer une matrice termes × documents contenant les fréquences brutes.
7. **Matrice binaire et DF** : représenter la présence/absence des termes et calculer le nombre de documents contenant chaque terme.
8. **TF normalisé, IDF et TF-IDF** : calculer les poids des termes.
9. **Index inversé pondéré** : associer chaque terme aux documents dans lesquels il apparaît, avec TF et poids.
10. **Longueurs des documents** : calculer la longueur de chaque document et la longueur moyenne.
11. **Visualisations** :
    - distribution des longueurs ;
    - top 20 des termes par fréquence totale ;
    - distribution de DF ;
    - extrait de la matrice TF-IDF sous forme de heatmap.
12. **Vérifications** : contrôler les dimensions et la cohérence des matrices.
13. **Sauvegarde** : exporter les structures d'indexation.

## Notions principales

### TF — Term Frequency

Nombre d'occurrences du terme `t` dans le document `d` :

\[
tf(t,d)=f(t,d)
\]

### DF — Document Frequency

Nombre de documents contenant le terme `t` :

\[
df(t)=|\{d : t \in d\}|
\]

### IDF

La formule implémentée dans ce notebook est :

\[
idf(t)=\log_{10}\left(\frac{N}{df(t)}+1\right)
\]

où `N` est le nombre total de documents.

### TF-IDF

Le poids combine la fréquence normalisée et le caractère discriminant du terme :

\[
w(t,d)=tf_{\mathrm{norm}}(t,d)\times idf(t)
\]

Le notebook normalise TF en divisant la fréquence du terme par la fréquence maximale du document.

### Index inversé

L'index inversé associe un terme à la liste des documents qui le contiennent. Il évite de parcourir tous les documents pour chaque terme de requête.

## Résultats produits

Le notebook enregistre les matrices et structures dans `results/indexing/`, notamment :

- `freq.csv` : matrice des fréquences brutes ;
- `binary.csv` : matrice de présence/absence ;
- `tfidf.csv` : matrice TF-IDF ;
- `idf.csv` : poids IDF ;
- `document_lengths.csv` : longueur des documents ;
- `inverted_index.json` : index inversé pondéré.

Les noms exacts dépendent des cellules de sauvegarde du notebook.

## Exécution

Dans VS Code :

1. Ouvrir le dossier racine du projet.
2. Ouvrir ce notebook.
3. Sélectionner le kernel de l'environnement virtuel du projet.
4. Exécuter les cellules dans l'ordre.

Si NLTK ou les stop words sont absents :

```powershell
python -m pip install nltk
python -m nltk.downloader stopwords
```

Puis redémarrer le kernel.

## Remarque sur la cohérence du projet

Le prétraitement du notebook 2 est défini dans le notebook pour éviter l'import NLTK immédiat qui avait causé le blocage. Le Notebook 1 utilise `src/preprocessing.py`. Pour garantir des résultats strictement identiques, conserver la même expression régulière, les mêmes stop words et le même PorterStemmer dans les deux endroits. À terme, il est préférable de centraliser le pipeline dans `src/preprocessing.py` avec des imports NLTK différés.

## Place dans le projet

Le Notebook 2 prépare les représentations nécessaires aux étapes de modélisation et d'évaluation : VSM, LSI, BIR, BM25 et modèles de langue.
