# -*- coding: utf-8 -*-
"""Test rapide du moteur sans lancer Streamlit (mocke st.cache_*).

Lance : python _smoke_test.py
"""
import sys, types, io, os
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

# ── Mock minimal de streamlit pour tester le moteur en CLI ────────────────────
class _Cache:
    def __init__(self, **kw): pass
    def __call__(self, f, *a, **kw): return f
def _identity(f=None, *a, **kw):
    if callable(f): return f
    return lambda g: g
fake_st = types.ModuleType("streamlit")
fake_st.cache_data     = _identity
fake_st.cache_resource = _identity
sys.modules["streamlit"] = fake_st

# ── Test ──────────────────────────────────────────────────────────────────────
sys.path.insert(0, os.path.dirname(__file__))
from core.engine import run_full_diagnosis, load_dataset, fit_kmeans, fit_decision_tree
from core.constants import ALL_SUBDIMS, LEAN_PRACTICES, TECH_PRACTICES

print("─── 1. Chargement du dataset ───")
df = load_dataset()
print(f"  Shape: {df.shape}")
print(f"  Lean canoniques: {len([c for c in df.columns if c.startswith('L::')])}")
print(f"  Tech canoniques: {len([c for c in df.columns if c.startswith('T::')])}")

print("\n─── 2. K-Means (k=3) ───")
km, remap, labels = fit_kmeans(df)
import numpy as np
unique, counts = np.unique(labels, return_counts=True)
print("  Répartition niveaux:", dict(zip(unique, counts)))

print("\n─── 3. Decision Tree + métriques ───")
dt, feat, metrics = fit_decision_tree(df, labels)
print(f"  Features: {len(feat)}")
print(f"  In-sample accuracy: {metrics['in_sample']:.3f}")
print(f"  5-fold CV: {metrics['cv_mean']:.3f} ± {metrics['cv_std']:.3f}")

print("\n─── 4. Diagnostic complet (entreprise fictive) ───")
# Profil mixte : organisationnellement intermédiaire, peu d'outils techniques
scores = {full: 3 for _, _, full in ALL_SUBDIMS}
scores[ALL_SUBDIMS[0][2]] = 4   # Engagement Lean élevé
lean = {p: False for p in LEAN_PRACTICES}; lean["5S"] = True; lean["Kaizen"] = True
tech = {p: False for p in TECH_PRACTICES}; tech["ERP (Enterprise Resource Planning)"] = True
prof = {"taille": "PME", "secteur": "Aéronautique", "pays": "Tunisie"}
diag = run_full_diagnosis(scores, lean, tech, prof)
print(f"  Score TOPSIS:     {diag.score:.2f}")
print(f"  Niveau orga:      {diag.org_level}")
print(f"  Niveau techno:    {diag.tech_level}")
print(f"  Alignement:       {diag.alignment} ({diag.composite})")
print(f"  Cible:            {diag.target}")
print(f"  Reco orga:        {len(diag.recs.org_gaps)} sous-dim")
print(f"  Reco Lean:        {len(diag.recs.lean_to_adopt)} pratiques")
print(f"  Reco Tech:        {len(diag.recs.tech_to_adopt)} technologies")

print("\n─── 5. Génération PDF ───")
from core.pdf_export import build_pdf
pdf = build_pdf(diag, lang="fr")
out = os.path.join(os.path.dirname(__file__), "_test_diagnostic.pdf")
with open(out, "wb") as f: f.write(pdf)
print(f"  PDF généré: {out} ({len(pdf)} octets)")

print("\n✅ Smoke test OK")
