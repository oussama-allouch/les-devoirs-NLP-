![Python](https://img.shields.io/badge/Python-3.10-blue)
![RAG](https://img.shields.io/badge/RAG-Cybersecurity-orange)
# SNORT Rule Generation with RAG
## Devoir 3 — Implémentation et comparaison des architectures RAG

### Sujet du projet
Ce projet applique plusieurs architectures Retrieval-Augmented Generation (RAG) au domaine de la cybersécurité afin de générer des règles SNORT contextualisées à partir d’une base de connaissances spécialisée.

Le système compare différentes approches RAG pour :
- améliorer la pertinence des réponses,
- réduire les hallucinations,
- optimiser le retrieval documentaire,
- analyser les performances des architectures avancées.

---

# Architectures implémentées

Le projet implémente les architectures suivantes :

| Architecture | Description |
|---|---|
| Baseline | Génération sans retrieval |
| Classic RAG | Retrieval vectoriel classique |
| RAG Re-ranking | Re-ranking des documents récupérés |
| Hybrid RAG | Dense + Sparse retrieval |
| Multi-hop RAG | Retrieval multi-étapes |
| Graph RAG | Exploration des relations entre entités |
| Agentic RAG | Décision adaptative et boucle de reasoning |

---

# Fonctionnalités principales

- Génération de règles SNORT contextualisées
- Dense Retrieval
- Sparse Retrieval (BM25)
- Hybrid Search
- Re-ranking
- Graph-based Retrieval
- Multi-hop Retrieval
- Agentic Retrieval Logic
- Intégration FAISS
- Visualisation t-SNE des embeddings
- Interface Gradio interactive
- Analyse des hallucinations
- Évaluation comparative complète

---

# Structure du projet

```text
devoir3_snort_rag/
├── data/
│   ├── snort_knowledge_base.csv
│   ├── snort_knowledge_base.json
│   ├── snort_test_queries.csv
│   ├── snort_test_queries.json
│   └── dataset_metadata.json
│
├── docs/
│   ├── rapport_devoir3.md
│   └── dataset_methodology.md
│
├── notebooks/
│   └── devoir3_snort_rag_comparison.ipynb
│
├── outputs/
│   ├── comparison_summary.csv
│   ├── detailed_results.csv
│   ├── predictions.json
│   └── tsne_embeddings.png
│
├── src/
│   ├── data_generator.py
│   ├── metrics.py
│   ├── rag_snort.py
│   └── run_experiment.py
│
├── app_gradio.py
├── requirements.txt
└── README.md
```

---

# Dataset

Le dataset utilisé contient :
- descriptions d’attaques réseau,
- protocoles,
- ports ciblés,
- catégories d’attaques,
- règles SNORT associées,
- métadonnées cybersécurité.

Formats disponibles :
- CSV
- JSON

---

# Technologies utilisées

| Technologie | Utilisation |
|---|---|
| Python | Développement principal |
| FAISS | Recherche vectorielle rapide |
| Scikit-learn | Similarité et métriques |
| Gradio | Interface utilisateur |
| Pandas | Manipulation des données |
| NumPy | Calcul numérique |
| NetworkX | Graph RAG |
| Matplotlib | Visualisation t-SNE |

---

# Installation

## 1. Cloner le projet

```bash
cd devoir3_snort_rag
```

---

## 2. Créer un environnement virtuel

### Windows

```bash
py -3.10 -m venv venv
venv\Scripts\activate
```

### Linux / macOS

```bash
python3.10 -m venv venv
source venv/bin/activate
```

---

## 3. Installer les dépendances

```bash
pip install -r requirements.txt
```

---

# Exécution du projet

## Lancer les expériences

```bash
python -m src.run_experiment
```

Cette commande :
- lance toutes les architectures RAG,
- génère les prédictions,
- calcule les métriques,
- exporte les résultats.

---

## Lancer l’interface Gradio

```bash
python app_gradio.py
```

Puis ouvrir :

```text
http://127.0.0.1:7860
```

---

# Notebook Jupyter

```bash
jupyter notebook notebooks/devoir3_snort_rag_comparison.ipynb
```

---

# Résultats générés

Les résultats sont exportés dans le dossier `outputs/`.

| Fichier | Description |
|---|---|
| comparison_summary.csv | Résumé global des performances |
| detailed_results.csv | Résultats détaillés |
| predictions.json | Réponses générées |
| tsne_embeddings.png | Visualisation des embeddings |

---

# Métriques d’évaluation

Le projet évalue :

- Precision@K
- Recall@K
- MRR
- NDCG
- Accuracy
- Hallucination Rate
- Validité syntaxique SNORT
- Similarité retrieval
- Latence d’exécution

---

# Observations principales

- Les architectures RAG réduisent fortement les hallucinations.
- Hybrid RAG améliore la robustesse retrieval.
- Graph RAG améliore la cohérence relationnelle.
- Agentic RAG obtient les meilleures performances globales.
- La baseline sans retrieval produit les résultats les moins fiables.

---
