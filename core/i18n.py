# -*- coding: utf-8 -*-
"""Internationalisation FR / EN — chaîne unique : t('key')."""
import streamlit as st

TEXTS = {
    # ───── Navigation / commun ─────
    "app.title":              {"fr": "Diagnostic Maturité Lean 4.0", "en": "Lean 4.0 Maturity Diagnosis"},
    "app.subtitle":           {"fr": "Évaluation intelligente · Alignement organisationnel & technologique",
                               "en": "Intelligent assessment · Organizational & technological alignment"},
    "lang.label":             {"fr": "🌐 Langue", "en": "🌐 Language"},
    "nav.home":               {"fr": "Accueil",        "en": "Home"},
    "nav.questionnaire":      {"fr": "Questionnaire",  "en": "Questionnaire"},
    "nav.diagnostic":         {"fr": "Diagnostic",     "en": "Diagnosis"},
    "nav.reco":               {"fr": "Recommandations","en": "Recommendations"},
    "nav.global":             {"fr": "Vue globale",    "en": "Global view"},
    "nav.method":             {"fr": "Méthodologie",   "en": "Methodology"},

    # ───── Hero ─────
    "hero.kicker":            {"fr": "MODÈLE DE MATURITÉ LEAN 4.0",
                               "en": "LEAN 4.0 MATURITY MODEL"},
    "hero.title":             {"fr": "Évaluez. Comparez. Décidez.",
                               "en": "Assess. Compare. Decide."},
    "hero.lead":              {"fr": "Une approche fondée sur le Machine Learning pour évaluer la "
                                     "maturité organisationnelle et technologique de votre entreprise, "
                                     "et générer un plan d'action personnalisé.",
                               "en": "A Machine-Learning approach to assess your company's organizational "
                                     "and technological maturity, and generate a tailored action plan."},
    "hero.cta":               {"fr": "Démarrer l'évaluation →",
                               "en": "Start the assessment →"},
    "hero.demo":              {"fr": "Voir la démonstration",
                               "en": "See the demonstration"},

    # ───── KPIs ─────
    "kpi.companies":          {"fr": "entreprises", "en": "companies"},
    "kpi.subdims":            {"fr": "sous-dimensions", "en": "sub-dimensions"},
    "kpi.levels":             {"fr": "niveaux de maturité", "en": "maturity levels"},
    "kpi.practices":          {"fr": "pratiques évaluées", "en": "practices assessed"},

    # ───── Section Modèle ─────
    "model.title":            {"fr": "Notre modèle de maturité",
                               "en": "Our maturity model"},
    "model.lead":             {"fr": "5 dimensions, 16 sous-dimensions, fondées sur une revue PRISMA "
                                     "de 78 publications et validées par 8 experts (Cronbach α = 0,943).",
                               "en": "5 dimensions, 16 sub-dimensions, grounded in a PRISMA review of "
                                     "78 publications and validated by 8 experts (Cronbach α = 0.943)."},

    # ───── Étapes ─────
    "steps.title":            {"fr": "Comment ça marche",
                               "en": "How it works"},
    "steps.s1.t":             {"fr": "1. Auto-évaluation",
                               "en": "1. Self-assessment"},
    "steps.s1.d":             {"fr": "Renseignez vos pratiques Lean, vos technologies I4.0 et le profil "
                                     "de votre organisation.",
                               "en": "Enter your Lean practices, your I4.0 technologies and your "
                                     "organization profile."},
    "steps.s2.t":             {"fr": "2. Diagnostic",
                               "en": "2. Diagnosis"},
    "steps.s2.d":             {"fr": "Score TOPSIS, classification K-Means, prédiction par arbre de "
                                     "décision et identification du scénario d'alignement.",
                               "en": "TOPSIS score, K-Means classification, decision-tree prediction "
                                     "and alignment scenario identification."},
    "steps.s3.t":             {"fr": "3. Recommandations",
                               "en": "3. Recommendations"},
    "steps.s3.d":             {"fr": "Plan d'action priorisé : sous-dimensions à renforcer, méthodes "
                                     "Lean et technologies I4.0 à adopter.",
                               "en": "Prioritized action plan: sub-dimensions to strengthen, Lean "
                                     "methods and I4.0 technologies to adopt."},
    "steps.s4.t":             {"fr": "4. Export",
                               "en": "4. Export"},
    "steps.s4.d":             {"fr": "Téléchargez un rapport PDF complet, prêt à partager.",
                               "en": "Download a comprehensive PDF report, ready to share."},

    # ───── Questionnaire ─────
    "q.title":                {"fr": "Questionnaire d'évaluation", "en": "Assessment questionnaire"},
    "q.lead":                 {"fr": "Renseignez vos pratiques et niveaux de maîtrise. Vos données "
                                     "restent dans votre session — aucun enregistrement serveur.",
                               "en": "Provide your practices and proficiency levels. Your data stay "
                                     "in-session — no server storage."},
    "q.step.profile":         {"fr": "Profil",        "en": "Profile"},
    "q.step.subdims":         {"fr": "Sous-dimensions","en": "Sub-dimensions"},
    "q.step.lean":            {"fr": "Pratiques Lean","en": "Lean practices"},
    "q.step.tech":            {"fr": "Technologies I4.0","en": "I4.0 technologies"},
    "q.step.review":          {"fr": "Validation",    "en": "Review"},
    "q.size.label":           {"fr": "Taille de l'entreprise", "en": "Company size"},
    "q.sector.label":         {"fr": "Secteur d'activité",     "en": "Industry"},
    "q.country.label":        {"fr": "Pays",                   "en": "Country"},
    "q.likert.help":          {"fr": "1 = Très faible · 2 = Faible · 3 = Moyen · 4 = Élevé · 5 = Très élevé",
                               "en": "1 = Very low · 2 = Low · 3 = Medium · 4 = High · 5 = Very high"},
    "q.lean.help":            {"fr": "Cochez les méthodes Lean que vous appliquez régulièrement.",
                               "en": "Check the Lean methods you apply on a regular basis."},
    "q.tech.help":            {"fr": "Cochez les technologies I4.0 effectivement déployées.",
                               "en": "Check the I4.0 technologies effectively deployed."},
    "q.next":                 {"fr": "Suivant →", "en": "Next →"},
    "q.prev":                 {"fr": "← Précédent", "en": "← Previous"},
    "q.submit":               {"fr": "Lancer le diagnostic", "en": "Run the diagnosis"},
    "q.progress":             {"fr": "Progression : étape {step} / {total}",
                               "en": "Progress: step {step} / {total}"},
    "q.review.profile":       {"fr": "Profil renseigné", "en": "Profile filled in"},
    "q.review.scores":        {"fr": "Score moyen renseigné",
                               "en": "Average score entered"},
    "q.review.lean":          {"fr": "Méthodes Lean cochées", "en": "Lean methods checked"},
    "q.review.tech":          {"fr": "Technologies I4.0 cochées", "en": "I4.0 technologies checked"},
    "q.empty.warning":        {"fr": "Aucune donnée saisie. Remplissez d'abord le questionnaire.",
                               "en": "No data entered. Please fill in the questionnaire first."},

    # ───── Diagnostic ─────
    "d.title":                {"fr": "Diagnostic de votre maturité", "en": "Your maturity diagnosis"},
    "d.score":                {"fr": "Score TOPSIS", "en": "TOPSIS score"},
    "d.level.org":            {"fr": "Maturité organisationnelle", "en": "Organizational maturity"},
    "d.level.tech":           {"fr": "Maturité technologique", "en": "Technological maturity"},
    "d.alignment":            {"fr": "Scénario d'alignement", "en": "Alignment scenario"},
    "d.composite":            {"fr": "Indice composite", "en": "Composite index"},
    "d.radar.title":          {"fr": "Comparaison aux entreprises du niveau cible",
                               "en": "Comparison with companies of the target level"},
    "d.dims.title":           {"fr": "Score moyen par dimension", "en": "Mean score by dimension"},
    "d.your":                 {"fr": "Votre entreprise", "en": "Your company"},
    "d.target":               {"fr": "Moyenne niveau cible", "en": "Target-level average"},
    "d.al.desc":              {"fr": "Cohérence entre capacités organisationnelles et outillage technique. "
                                     "Continuez à approfondir progressivement.",
                               "en": "Coherence between organizational capabilities and technical tooling. "
                                     "Keep deepening gradually."},
    "d.rt.desc":              {"fr": "Potentiel organisationnel non exploité : vos capacités dépassent vos "
                                     "outils. Investissez dans les technologies Lean 4.0.",
                               "en": "Untapped organizational potential: your capabilities exceed your "
                                     "tools. Invest in Lean 4.0 technologies."},
    "d.ro.desc":              {"fr": "Numérisation sans transformation : vos outils dépassent vos capacités "
                                     "organisationnelles. Renforcez d'abord l'organisation.",
                               "en": "Digitization without transformation: your tools exceed your "
                                     "organizational capabilities. Strengthen the organization first."},

    # ───── Recommandations ─────
    "r.title":                {"fr": "Recommandations personnalisées",
                               "en": "Personalized recommendations"},
    "r.lead":                 {"fr": "Sous-dimensions à renforcer, méthodes Lean et technologies I4.0 "
                                     "à adopter, classées par priorité.",
                               "en": "Sub-dimensions to strengthen, Lean methods and I4.0 technologies "
                                     "to adopt, ranked by priority."},
    "r.org":                  {"fr": "Volet organisationnel", "en": "Organizational pillar"},
    "r.lean":                 {"fr": "Méthodes Lean à adopter", "en": "Lean methods to adopt"},
    "r.tech":                 {"fr": "Technologies I4.0 à adopter", "en": "I4.0 technologies to adopt"},
    "r.gap":                  {"fr": "Écart",      "en": "Gap"},
    "r.adoption":             {"fr": "Adoption au niveau cible", "en": "Adoption at target level"},
    "r.empty.lean":           {"fr": "Vos méthodes Lean couvrent déjà celles du niveau cible. 🎉",
                               "en": "Your Lean methods already cover those of the target level. 🎉"},
    "r.empty.tech":           {"fr": "Vos technologies I4.0 couvrent déjà celles du niveau cible. 🎉",
                               "en": "Your I4.0 technologies already cover those of the target level. 🎉"},

    # ───── Vue globale ─────
    "g.title":                {"fr": "Vue globale de l'échantillon", "en": "Sample-wide view"},
    "g.lead":                 {"fr": "Projection ACP des 59 entreprises, distribution sectorielle "
                                     "et heatmaps des pratiques.",
                               "en": "PCA projection of the 59 companies, sectoral distribution "
                                     "and practices heatmaps."},
    "g.pca.title":            {"fr": "Projection ACP — niveaux de maturité",
                               "en": "PCA projection — maturity levels"},
    "g.heat.lean":            {"fr": "Heatmap — taux d'adoption des méthodes Lean par niveau",
                               "en": "Heatmap — Lean methods adoption rate by level"},
    "g.heat.tech":            {"fr": "Heatmap — taux d'adoption des technologies I4.0 par niveau",
                               "en": "Heatmap — I4.0 technologies adoption rate by level"},
    "g.sectors":              {"fr": "Distribution sectorielle", "en": "Sectoral distribution"},

    # ───── PDF ─────
    "pdf.download":           {"fr": "📄 Télécharger le rapport PDF",
                               "en": "📄 Download the PDF report"},
    "pdf.title":              {"fr": "Rapport de diagnostic — Maturité Lean 4.0",
                               "en": "Diagnosis report — Lean 4.0 Maturity"},

    # ───── Méthodologie ─────
    "m.title":                {"fr": "Méthodologie", "en": "Methodology"},
    "m.lead":                 {"fr": "Cette application s'appuie sur les méthodes développées dans la thèse "
                                     "de doctorat « Évaluation de la maturité Lean 4.0 » (Ben Ali, 2026).",
                               "en": "This application is based on the methods developed in the doctoral "
                                     "thesis « Lean 4.0 Maturity Assessment » (Ben Ali, 2026)."},

    # ───── Footer ─────
    "footer":                 {"fr": "Construit avec ❤ pour la transformation Lean 4.0 — © Oussama Ben Ali, 2026",
                               "en": "Built with ❤ for Lean 4.0 transformation — © Oussama Ben Ali, 2026"},
}

def lang() -> str:
    return st.session_state.get("lang", "fr")

def set_lang(code: str):
    st.session_state["lang"] = code

def t(key: str, **kwargs) -> str:
    entry = TEXTS.get(key)
    if not entry:
        return key
    s = entry.get(lang(), entry.get("fr", key))
    return s.format(**kwargs) if kwargs else s
