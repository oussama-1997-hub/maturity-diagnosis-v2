# -*- coding: utf-8 -*-
"""Page Méthodologie : explication des méthodes (K-means, ACP, TOPSIS, Decision Tree)."""
import streamlit as st
from core.styles import inject as inject_css
from core.i18n   import t, lang, set_lang
from core.constants import COLORS

st.set_page_config(page_title="Méthodologie", page_icon="ℹ", layout="wide")
inject_css()

with st.sidebar:
    st.markdown("### 🏭 Lean 4.0"); st.markdown("---")
    options = {"fr": "🇫🇷 Français", "en": "🇬🇧 English"}
    pick = st.radio(t("lang.label"), list(options.values()),
                    index=0 if lang() == "fr" else 1)
    nl = "fr" if "Français" in pick else "en"
    if nl != lang(): set_lang(nl); st.rerun()

is_fr = lang() == "fr"

st.markdown(f"""
<div class="section-header" style="margin-top:8px;">
  <span class="label">À PROPOS</span>
  <h2 style="margin:6px 0 4px;">{t('m.title')}</h2>
  <p>{t('m.lead')}</p>
</div>
""", unsafe_allow_html=True)

CONTENT = {
    "fr": """
### 🎯 Démarche d'ensemble
L'application opérationnalise un cadre d'évaluation Lean 4.0 issu de la thèse de
doctorat de **Oussama Ben Ali (ENI Carthage, 2026)**. Elle combine quatre méthodes
complémentaires pour caractériser la maturité d'une entreprise industrielle.

### 1. Clustering K-Means (k = 3)
Les 59 entreprises du panel sont regroupées en **3 clusters homogènes** sur la base
des 16 sous-dimensions du modèle Lean 4.0. Ces clusters sont ré-étiquetés en
*Initial*, *Intégré* et *Avancé* selon leur score TOPSIS moyen, garantissant un
ordonnancement cohérent.

### 2. Score TOPSIS (variante absolue)
Pour chaque entreprise, on calcule sa distance à la solution **idéale absolue**
(score 5 pour toutes les sous-dimensions) et à la solution **anti-idéale absolue**
(score 1). Le score TOPSIS est :

$$\\text{score} = \\frac{d^-}{d^- + d^+} \\times 100$$

Cette variante (sans normalisation ni pondération, justifiée par l'unicité de
l'échelle Likert) produit un score absolu comparable entre entreprises et entre
sessions, indépendant de la composition de l'échantillon.

### 3. Arbre de décision (Decision Tree)
Un classifieur supervisé (criterion = Gini, `min_samples_leaf` = 3) est entraîné
sur les **29 pratiques canoniques** (méthodes Lean + technologies I4.0) pour
prédire le niveau organisationnel. La prédiction représente le **niveau
technologique** d'une nouvelle entreprise sur la base de ses pratiques.

### 4. Diagnostic d'alignement
La comparaison entre maturité organisationnelle (K-Means sur sous-dimensions) et
maturité technologique (Decision Tree sur pratiques) identifie trois situations :

| Code | Sens                       | Interprétation                                        |
|------|----------------------------|-------------------------------------------------------|
| **AL** | Alignement                | Cohérence capacités/outils                            |
| **RT** | Retard technologique      | Capacités > outils → investir dans les technologies   |
| **RO** | Retard organisationnel    | Outils > capacités → renforcer l'organisation         |

### 5. Génération de recommandations
- **Volet organisationnel :** sous-dimensions où l'écart à la moyenne du niveau
  cible est le plus important.
- **Volet Lean :** méthodes Lean adoptées par ≥ 20 % des entreprises du niveau
  cible mais absentes chez l'utilisateur.
- **Volet I4.0 :** technologies I4.0 adoptées par ≥ 15 % des entreprises du
  niveau cible mais absentes chez l'utilisateur.

Les recommandations sont classées par taux d'adoption décroissant au niveau cible.

### ⚠ Limites et précautions
- Échantillon de **n = 59** entreprises : généralisation à confirmer sur un panel
  plus large.
- Les pratiques marginales (< 20 %) du niveau cible ne sont pas recommandées
  pour éviter le bruit.
- Le diagnostic est un **outil d'aide à la décision**, non une prescription
  universelle : à adapter au contexte spécifique de chaque organisation.

### 📚 Pour aller plus loin
Mémoire de thèse complet, biblio (96 réf.) et annexes méthodologiques disponibles
auprès de l'auteur.
""",
    "en": """
### 🎯 Overall approach
The app operationalizes a Lean 4.0 assessment framework from the doctoral thesis
of **Oussama Ben Ali (ENI Carthage, 2026)**. It combines four complementary
methods to characterize industrial-company maturity.

### 1. K-Means clustering (k = 3)
The 59 companies in the panel are grouped into **3 homogeneous clusters** based
on the 16 sub-dimensions of the Lean 4.0 model. Clusters are relabeled
*Initial*, *Integrated* and *Advanced* according to their average TOPSIS score.

### 2. TOPSIS score (absolute variant)
For each company we compute the distance to the **absolute ideal** (score 5
across all sub-dimensions) and to the **absolute anti-ideal** (score 1).
TOPSIS score:

$$\\text{score} = \\frac{d^-}{d^- + d^+} \\times 100$$

This variant (no normalization, no weighting, justified by the uniqueness of the
Likert scale) produces an absolute score, comparable across companies and
sessions, independent of sample composition.

### 3. Decision Tree
A supervised classifier (criterion = Gini, `min_samples_leaf` = 3) is trained on
the **29 canonical practices** (Lean methods + I4.0 technologies) to predict the
organizational level. The prediction represents the **technological level** of a
new company based on its practices.

### 4. Alignment diagnosis
| Code | Meaning                  | Interpretation                                |
|------|--------------------------|-----------------------------------------------|
| **AL** | Alignment             | Coherent capabilities/tools                   |
| **RT** | Technological lag     | Capabilities > tools → invest in technologies |
| **RO** | Organizational lag    | Tools > capabilities → strengthen organization|

### 5. Recommendations
- **Organizational:** sub-dimensions with the largest gap to the target-level mean.
- **Lean:** Lean methods adopted by ≥ 20 % of target-level companies, but absent
  from your profile.
- **I4.0:** I4.0 technologies adopted by ≥ 15 % of target-level companies, but
  absent from your profile.

Recommendations are ranked by decreasing adoption rate at the target level.

### ⚠ Limits and caveats
- Sample size: **n = 59** companies — generalization to confirm on a larger panel.
- Marginal practices (< 20 %) at the target level are not recommended to avoid noise.
- The diagnosis is a **decision-support tool**, not a universal prescription:
  adapt to each organization's specific context.

### 📚 Further reading
Full thesis, bibliography (96 refs) and methodological annexes available from the author.
""",
}

st.markdown(CONTENT["fr" if is_fr else "en"])

st.markdown("---")
st.markdown(f"""
<div style="background:{COLORS['bg_soft']};padding:24px;border-radius:14px;border-left:4px solid {COLORS['primary']};">
<b>Auteur :</b> Oussama Ben Ali · <b>Institution :</b> ENI Carthage — Génie Industriel<br/>
<b>Année :</b> 2026 · <b>Thèse :</b> « Évaluation de la maturité Lean 4.0 : Une approche
basée sur l'apprentissage automatique pour l'alignement organisationnel et technologique »
</div>
""", unsafe_allow_html=True)
