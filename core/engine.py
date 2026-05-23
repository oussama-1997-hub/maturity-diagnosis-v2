# -*- coding: utf-8 -*-
"""Moteur de calcul : chargement, K-Means, TOPSIS, Decision Tree, alignement, reco."""
from __future__ import annotations
from dataclasses import dataclass, field
from typing import Dict, List, Tuple
import numpy as np
import pandas as pd
import streamlit as st
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import StratifiedKFold, cross_val_score

from .constants import (
    DATASET, SUBDIM_COLS, ALL_SUBDIMS, LEAN_PRACTICES, TECH_PRACTICES,
    LEVELS, ALIGNMENT,
)

# ─────────────────────────────────────────────────────────────────────────────
#  Chargement & nettoyage du dataset
# ─────────────────────────────────────────────────────────────────────────────
@st.cache_data(show_spinner=False)
def load_dataset() -> pd.DataFrame:
    """Charge df_cleaned_with_dummies.xlsx, fusionne les doublons FR/EN."""
    df = pd.read_excel(DATASET)
    # Fusion des alias Lean
    for canon, aliases in LEAN_PRACTICES.items():
        cols = [c for c in aliases if c in df.columns]
        merged = df[cols].max(axis=1) if cols else 0
        df[f"L::{canon}"] = (merged > 0).astype(int)
    # Fusion des alias Tech
    for canon, aliases in TECH_PRACTICES.items():
        cols = [c for c in aliases if c in df.columns]
        merged = df[cols].max(axis=1) if cols else 0
        df[f"T::{canon}"] = (merged > 0).astype(int)
    return df

def lean_cols(df: pd.DataFrame) -> List[str]:
    return [c for c in df.columns if c.startswith("L::")]

def tech_cols(df: pd.DataFrame) -> List[str]:
    return [c for c in df.columns if c.startswith("T::")]

# ─────────────────────────────────────────────────────────────────────────────
#  K-Means clustering (entraîné sur les 16 sous-dimensions)
# ─────────────────────────────────────────────────────────────────────────────
@st.cache_resource(show_spinner=False)
def fit_kmeans(_df: pd.DataFrame, k: int = 3, seed: int = 42):
    X = _df[SUBDIM_COLS].to_numpy()
    km = KMeans(n_clusters=k, random_state=seed, n_init=20)
    km.fit(X)
    # Ré-étiquetage : trier les clusters par score TOPSIS moyen pour avoir
    # Initial (le moins mature) → Intégré → Avancé (le plus mature)
    labels = km.labels_
    scores = compute_topsis_scores(_df[SUBDIM_COLS].to_numpy())
    means  = [scores[labels == c].mean() for c in range(k)]
    order  = np.argsort(means)              # croissant
    remap  = {old: LEVELS[new] for new, old in enumerate(order)}
    ordered_labels = np.array([remap[l] for l in labels])
    return km, remap, ordered_labels

def predict_level_kmeans(km, remap: Dict[int, str], scores: np.ndarray) -> str:
    raw = km.predict(scores.reshape(1, -1))[0]
    return remap[raw]

# ─────────────────────────────────────────────────────────────────────────────
#  TOPSIS « absolu » (vj+ = 5, vj- = 1, pas de pondération, pas de normalisation)
# ─────────────────────────────────────────────────────────────────────────────
def compute_topsis_scores(M: np.ndarray) -> np.ndarray:
    """Score TOPSIS pour une matrice (n_companies × n_subdims)."""
    d_plus  = np.sqrt(((M - 5) ** 2).sum(axis=1))
    d_minus = np.sqrt(((M - 1) ** 2).sum(axis=1))
    return d_minus / (d_minus + d_plus) * 100

def compute_topsis_single(scores: np.ndarray) -> float:
    return float(compute_topsis_scores(scores.reshape(1, -1))[0])

# ─────────────────────────────────────────────────────────────────────────────
#  Decision Tree : pratiques Lean + Tech → niveau de maturité organisationnel
# ─────────────────────────────────────────────────────────────────────────────
@st.cache_resource(show_spinner=False)
def fit_decision_tree(_df: pd.DataFrame, _labels: np.ndarray):
    feat = lean_cols(_df) + tech_cols(_df)
    X = _df[feat].to_numpy()
    y = _labels
    dt = DecisionTreeClassifier(
        criterion="gini", min_samples_leaf=3, random_state=42
    )
    dt.fit(X, y)
    # Évaluation
    in_sample = dt.score(X, y)
    cv_scores = cross_val_score(
        DecisionTreeClassifier(criterion="gini", min_samples_leaf=3, random_state=42),
        X, y, cv=StratifiedKFold(n_splits=5, shuffle=True, random_state=42),
        scoring="accuracy",
    )
    return dt, feat, {
        "in_sample": in_sample,
        "cv_mean": float(cv_scores.mean()),
        "cv_std": float(cv_scores.std()),
    }

def predict_tech_level(dt, feat: List[str], lean: Dict[str, bool], tech: Dict[str, bool]) -> str:
    row = []
    for c in feat:
        prefix, name = c.split("::", 1)
        if prefix == "L":
            row.append(int(bool(lean.get(name, False))))
        else:
            row.append(int(bool(tech.get(name, False))))
    return dt.predict(np.array(row).reshape(1, -1))[0]

# ─────────────────────────────────────────────────────────────────────────────
#  Diagnostic d'alignement
# ─────────────────────────────────────────────────────────────────────────────
def diagnose_alignment(org_level: str, tech_level: str) -> str:
    """Retourne 'AL', 'RT' ou 'RO'."""
    idx_org  = LEVELS.index(org_level)
    idx_tech = LEVELS.index(tech_level)
    if idx_org == idx_tech:
        return "AL"
    if idx_org > idx_tech:
        return "RT"   # capacités orga > outils → retard techno
    return "RO"       # outils > capacités orga → retard organisationnel

def composite_index(scenario: str, score: float) -> str:
    return f"{scenario}-{int(round(score))}"

# ─────────────────────────────────────────────────────────────────────────────
#  Niveau cible (étape suivante de progression)
# ─────────────────────────────────────────────────────────────────────────────
def target_level(current_level: str) -> str:
    i = LEVELS.index(current_level)
    return LEVELS[min(i + 1, len(LEVELS) - 1)]

# ─────────────────────────────────────────────────────────────────────────────
#  Recommandations : sous-dimensions, méthodes Lean, technologies I4.0
# ─────────────────────────────────────────────────────────────────────────────
@dataclass
class Recommendations:
    org_gaps: List[Tuple[str, str, float, float]] = field(default_factory=list)
    # (dim, short, user_score, target_mean, gap)  → gap = target - user
    lean_to_adopt: List[Tuple[str, float]] = field(default_factory=list)
    # (practice_name, adoption_rate_target)
    tech_to_adopt: List[Tuple[str, float]] = field(default_factory=list)

def cluster_means_subdims(df: pd.DataFrame, labels: np.ndarray, target: str) -> Dict[str, float]:
    mask = labels == target
    means = df.loc[mask, SUBDIM_COLS].mean()
    return means.to_dict()

def adoption_rates(df: pd.DataFrame, labels: np.ndarray, target: str, cols: List[str]) -> Dict[str, float]:
    mask = labels == target
    return df.loc[mask, cols].mean().to_dict()

def build_recommendations(
    df: pd.DataFrame,
    labels: np.ndarray,
    user_scores: Dict[str, float],
    user_lean: Dict[str, bool],
    user_tech: Dict[str, bool],
    target: str,
) -> Recommendations:
    rec = Recommendations()

    # Sous-dimensions : écarts négatifs
    target_means = cluster_means_subdims(df, labels, target)
    for dim, short, full in ALL_SUBDIMS:
        u = user_scores.get(full, 3.0)
        t = target_means.get(full, 3.0)
        gap = t - u
        if gap > 0.2:   # seuil sensibilité
            rec.org_gaps.append((dim, short, float(u), float(t)))
    rec.org_gaps.sort(key=lambda x: (x[3] - x[2]), reverse=True)

    # Méthodes Lean non encore adoptées
    l_cols = lean_cols(df)
    l_rates = adoption_rates(df, labels, target, l_cols)
    for col in l_cols:
        name = col.split("::", 1)[1]
        if not user_lean.get(name, False):
            r = l_rates.get(col, 0.0)
            if r >= 0.20:   # ignorer les pratiques marginales au niveau cible
                rec.lean_to_adopt.append((name, float(r)))
    rec.lean_to_adopt.sort(key=lambda x: x[1], reverse=True)

    # Technologies I4.0 non encore adoptées
    t_cols = tech_cols(df)
    t_rates = adoption_rates(df, labels, target, t_cols)
    for col in t_cols:
        name = col.split("::", 1)[1]
        if not user_tech.get(name, False):
            r = t_rates.get(col, 0.0)
            if r >= 0.15:
                rec.tech_to_adopt.append((name, float(r)))
    rec.tech_to_adopt.sort(key=lambda x: x[1], reverse=True)

    return rec

# ─────────────────────────────────────────────────────────────────────────────
#  ACP pour la vue globale
# ─────────────────────────────────────────────────────────────────────────────
@st.cache_resource(show_spinner=False)
def fit_pca(_df: pd.DataFrame, n_components: int = 2):
    X = _df[SUBDIM_COLS].to_numpy()
    pca = PCA(n_components=n_components, random_state=42)
    coords = pca.fit_transform(X - X.mean(axis=0))
    return pca, coords

# ─────────────────────────────────────────────────────────────────────────────
#  Diagnostic complet (point d'entrée orchestrant tout)
# ─────────────────────────────────────────────────────────────────────────────
@dataclass
class Diagnosis:
    score:        float
    org_level:    str
    tech_level:   str
    alignment:    str          # AL / RT / RO
    composite:    str          # ex. RO-35
    target:       str          # niveau cible
    user_scores:  Dict[str, float]
    user_lean:    Dict[str, bool]
    user_tech:    Dict[str, bool]
    user_profile: Dict[str, str]
    cv_metrics:   Dict[str, float]
    target_means: Dict[str, float]
    recs:         Recommendations

def run_full_diagnosis(user_scores: Dict[str, float],
                       user_lean:   Dict[str, bool],
                       user_tech:   Dict[str, bool],
                       user_profile: Dict[str, str]) -> Diagnosis:
    df = load_dataset()
    km, remap, labels = fit_kmeans(df)
    dt, feat, metrics = fit_decision_tree(df, labels)

    vec_scores = np.array([user_scores.get(full, 3.0) for _, _, full in ALL_SUBDIMS])
    score      = compute_topsis_single(vec_scores)
    org_lvl    = predict_level_kmeans(km, remap, vec_scores)
    tech_lvl   = predict_tech_level(dt, feat, user_lean, user_tech)
    align      = diagnose_alignment(org_lvl, tech_lvl)
    composite  = composite_index(align, score)
    target     = target_level(org_lvl)
    tmeans     = cluster_means_subdims(df, labels, target)
    recs       = build_recommendations(df, labels, user_scores, user_lean, user_tech, target)
    return Diagnosis(
        score=score, org_level=org_lvl, tech_level=tech_lvl,
        alignment=align, composite=composite, target=target,
        user_scores=user_scores, user_lean=user_lean, user_tech=user_tech,
        user_profile=user_profile, cv_metrics=metrics, target_means=tmeans,
        recs=recs,
    )
