# -*- coding: utf-8 -*-
"""Constantes du modèle Lean 4.0 : dimensions, sous-dimensions, pratiques."""
from pathlib import Path

# ----- Chemins ---------------------------------------------------------------
ROOT     = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
DATASET  = DATA_DIR / "df_cleaned_with_dummies.xlsx"

# ----- Couleurs (palette officielle, alignée sur le mémoire) -----------------
COLORS = {
    "primary":     "#1F4E79",   # bleu marine — niveau Avancé
    "primary_lt":  "#2E74B5",
    "primary_xlt": "#DEE9F4",
    "accent":      "#38761D",   # vert — alignement
    "accent_lt":   "#E0EFD6",
    "warn":        "#C65C00",   # orange — retard
    "warn_lt":     "#FEEBD1",
    "danger":      "#C00000",   # rouge — retard organisationnel
    "danger_lt":   "#FBE5E5",
    "neutral":     "#5A6B7B",
    "ink":         "#1A2332",
    "muted":       "#8896A4",
    "bg_soft":     "#F4F7FB",
    "white":       "#FFFFFF",
    "initial":     "#E07B47",   # niveau Initial
    "integre":     "#E0C147",   # niveau Intégré
    "avance":      "#5BAF6C",   # niveau Avancé
}

LEVEL_COLORS = {
    "Initial":  COLORS["initial"],
    "Intégré":  COLORS["integre"],
    "Avancé":   COLORS["avance"],
}

ALIGNMENT_COLORS = {
    "AL": COLORS["accent"],
    "RT": COLORS["warn"],
    "RO": COLORS["danger"],
}

# ----- Dimensions et sous-dimensions du modèle Lean 4.0 ----------------------
# Mapping {dimension → [(nom court, nom complet de colonne)]}
DIMENSIONS = {
    "Leadership": [
        ("Engagement Lean",       "Leadership - Engagement Lean "),
        ("Engagement DT",         "Leadership - Engagement DT"),
        ("Stratégie",             "Leadership - Stratégie "),
        ("Communication",         "Leadership - Communication"),
    ],
    "Supply Chain": [
        ("Collaboration inter-org.",  "Supply Chain - Collaboration inter-organisationnelle"),
        ("Traçabilité",               "Supply Chain - Traçabilité"),
        ("Impact employés",           "Supply Chain - Impact sur les employées"),
    ],
    "Opérations": [
        ("Standardisation",           "Opérations - Standardisation des processus"),
        ("Juste-à-temps (JAT)",       "Opérations - Juste-à-temps (JAT)"),
        ("Gestion des résistances",   "Opérations - Gestion des résistances"),
    ],
    "Technologies": [
        ("Connectivité",              "Technologies - Connectivité et gestion des données"),
        ("Automatisation",            "Technologies - Automatisation"),
        ("Pilotage du changement",    "Technologies - Pilotage du changement"),
    ],
    "Organisation apprenante": [
        ("Formation & compétences",   "Organisation apprenante  - Formation et développement des compétences"),
        ("Partage des connaissances", "Organisation apprenante  - Collaboration et Partage des Connaissances"),
        ("Flexibilité",               "Organisation apprenante  - Flexibilité organisationnelle"),
    ],
}

DIM_COLORS = {
    "Leadership":              "#1F4E79",
    "Supply Chain":            "#2E74B5",
    "Opérations":              "#5BAF6C",
    "Technologies":            "#C65C00",
    "Organisation apprenante": "#38761D",
}

ALL_SUBDIMS = [(d, short, full) for d, items in DIMENSIONS.items() for short, full in items]
SUBDIM_COLS = [full for _, _, full in ALL_SUBDIMS]
N_SUBDIMS   = len(ALL_SUBDIMS)   # 16

# ----- Pratiques Lean (après fusion des doublons FR/EN) ----------------------
# Pour chaque pratique canonique : alias FR/EN à fusionner par OR logique
LEAN_PRACTICES = {
    "5S":                            ["Lean_5S"],
    "Kaizen":                        ["Lean_Kaizen"],
    "Kanban":                        ["Lean_Kanban"],
    "VSM (Value Stream Mapping)":    ["Lean_Value Stream Mapping (VSM)"],
    "Juste-à-temps (JIT)":           ["Lean_Just in time"],
    "6 Sigma":                       ["Lean_6 sigma"],
    "Poka Yoke":                     ["Lean_Poka Yoke"],
    "Takt Time":                     ["Lean_Takt Time"],
    "TPM / TRS":                     ["Lean_Méthode TPM / TRS", "Lean_TPM / TRS method"],
    "QRQC":                          ["Lean_QRQC"],
    "Heijunka":                      ["Lean_Heijunka"],
    "Hoshin Kanri":                  ["Lean_DDMRP/ hoshin kanri", "Lean_Maki-Gami/Hoshin…etc"],
    "Kata":                          ["Lean_Kata"],
    "DDMRP":                         ["Lean_DDMRP"],
    "QRAP":                          ["Lean_QRAP"],
    "GEMBA":                         ["Lean_GEMBA"],
}

# ----- Technologies Industrie 4.0 (après fusion FR/EN) -----------------------
TECH_PRACTICES = {
    "ERP (Enterprise Resource Planning)": ["Tech_ERP (Enterprise Resource Planning)"],
    "MES (Manufacturing Execution)":      ["Tech_MES (Manufacturing Execution System)"],
    "WMS (Warehouse Management)":         ["Tech_WMS (Warehouse Management System)"],
    "Big Data & Analytics":               ["Tech_Big Data et Analytics"],
    "Intelligence artificielle":          ["Tech_Intelligence artificielle", "Tech_Artificial intelligence"],
    "Cloud Computing":                    ["Tech_Cloud computing"],
    "Robots autonomes":                   ["Tech_Robots autonomes", "Tech_Autonomous robots"],
    "Simulation / jumeaux numériques":    ["Tech_Simulation"],
    "Fabrication additive (3D)":          ["Tech_Fabrication additive (Impression 3D)"],
    "Réalité augmentée":                  ["Tech_Réalité augmentée", "Tech_Augmented reality"],
    "RFID":                               ["Tech_RFID"],
    "Systèmes cyber-physiques (CPS)":     ["Tech_Systèmes cyber physiques", "Tech_Cyber ​​physical systems"],
    "IVMS":                               ["Tech_IVMS"],
}

# Pratiques à exclure totalement (bruit)
EXCLUDE_COLS = ["Tech_Je ne sais pas"]

# Étiquettes des niveaux de maturité
LEVELS = ["Initial", "Intégré", "Avancé"]

# Scénarios d'alignement
ALIGNMENT = {
    "AL": "Alignement",
    "RT": "Retard technologique",
    "RO": "Retard organisationnel",
}
