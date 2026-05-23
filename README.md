# 🏭 Lean 4.0 Maturity Diagnosis — v2

Application web interactive d'évaluation de la maturité **Lean 4.0** des
entreprises industrielles, fondée sur les travaux de thèse de doctorat de
**Oussama Ben Ali** (ENI Carthage, 2026).

> *« Évaluation de la maturité Lean 4.0 : Une approche basée sur l'apprentissage*
> *automatique pour l'alignement organisationnel et technologique. »*

---

## ✨ Fonctionnalités

| | |
|---|---|
| 🎯 **Diagnostic intelligent** | Score TOPSIS absolu + niveau K-Means + prédiction Decision Tree |
| 🧭 **Alignement** | Identification automatique des scénarios RT / RO / AL |
| 💡 **Recommandations** | Sous-dimensions, méthodes Lean et technologies I4.0 priorisées |
| 📊 **Vue globale** | ACP, heatmaps, distribution sectorielle sur le panel de 59 entreprises |
| 📄 **Export PDF** | Rapport complet téléchargeable, prêt à partager |
| 🌐 **Bilingue FR / EN** | Sélecteur de langue dynamique |
| 🎨 **Design premium** | Hero animé, KPI cards, gradients, animations Plotly |

---

## 🚀 Lancement local

```bash
# 1. Cloner le dépôt (ou ce dossier)
cd app_v2

# 2. Créer un environnement virtuel
python -m venv .venv
.venv\Scripts\activate         # Windows
# source .venv/bin/activate    # Mac/Linux

# 3. Installer les dépendances
pip install -r requirements.txt

# 4. Lancer
streamlit run app.py
```

L'app s'ouvre dans le navigateur à l'adresse `http://localhost:8501`.

---

## 📂 Structure

```
app_v2/
├── app.py                          ← page d'accueil (hero, KPIs)
├── pages/
│   ├── 1_📋_Questionnaire.py      ← auto-évaluation guidée 5 étapes
│   ├── 2_📊_Diagnostic.py         ← résultats : score + niveaux + alignement
│   ├── 3_💡_Recommandations.py    ← plan d'action priorisé
│   ├── 4_📈_Vue_Globale.py        ← ACP, heatmaps, secteurs
│   └── 5_ℹ️_Methodologie.py       ← méthodes (K-Means, TOPSIS, DT)
├── core/
│   ├── constants.py                ← dimensions, sous-dim, palette
│   ├── engine.py                   ← K-Means, TOPSIS, Decision Tree, alignement
│   ├── i18n.py                     ← traductions FR / EN
│   ├── styles.py                   ← CSS premium injecté
│   ├── viz.py                      ← graphiques Plotly
│   └── pdf_export.py               ← génération du rapport PDF
├── data/
│   └── df_cleaned_with_dummies.xlsx
├── .streamlit/config.toml          ← thème
├── requirements.txt
└── README.md
```

---

## 🧪 Méthodes scientifiques

| Étape | Méthode | Référence |
|---|---|---|
| Clustering | **K-Means** (k=3, n_init=20) | scikit-learn |
| Réduction | **ACP** (2 composantes) | Jolliffe (2002) |
| Scoring | **TOPSIS absolu** (vⱼ⁺=5, vⱼ⁻=1) | Hwang & Yoon (1981) ; Ben Ali (2026) |
| Classification | **Decision Tree** (Gini, leaf=3) | Breiman et al. (1984) |
| Validation | **5-fold CV stratifiée** | — |

Précisions :
- Le score TOPSIS est calculé sans normalisation ni pondération
  (justifié par l'unicité de l'échelle Likert 1–5).
- L'arbre de décision prédit le **niveau organisationnel attendu** à partir des
  pratiques, ce qui permet de mesurer l'écart à la situation observée.

---

## 🌐 Déploiement Streamlit Cloud

1. Pousser le dossier `app_v2/` sur un dépôt GitHub.
2. Se connecter à <https://share.streamlit.io>.
3. New app → sélectionner le dépôt → fichier principal `app.py`.
4. Aucune secret nécessaire — l'app fonctionne en lecture seule sur les données.

---

## 📜 Licence

Code distribué sous licence académique pour usage de recherche et d'enseignement.
Citation académique :

> Ben Ali, O. (2026). *Évaluation de la maturité Lean 4.0 : Une approche basée sur*
> *l'apprentissage automatique pour l'alignement organisationnel et technologique.*
> Thèse de doctorat, ENI Carthage.

---

## 🙏 Remerciements

- **Encadrement de thèse** : F. H'Mida, S. Hammami.
- **8 experts** (5 académiques, 3 industriels) ayant validé le questionnaire.
- **59 entreprises industrielles** ayant participé à la collecte de données.
