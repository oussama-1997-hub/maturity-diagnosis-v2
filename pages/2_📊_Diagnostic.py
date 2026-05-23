# -*- coding: utf-8 -*-
"""Page Diagnostic : score TOPSIS, niveaux, alignement, radar comparatif."""
import streamlit as st
from core.styles import inject as inject_css
from core.i18n   import t, lang, set_lang
from core.constants import COLORS, ALIGNMENT, LEVELS, ALIGNMENT_COLORS
from core.engine import run_full_diagnosis
from core.viz    import radar_subdims, bar_dims, gauge_score
from core.pdf_export import build_pdf

st.set_page_config(page_title="Diagnostic", page_icon="📊", layout="wide")
inject_css()

# ──────── Sidebar (langue) ────────
with st.sidebar:
    st.markdown("### 🏭 Lean 4.0"); st.markdown("---")
    options = {"fr": "🇫🇷 Français", "en": "🇬🇧 English"}
    pick = st.radio(t("lang.label"), list(options.values()),
                    index=0 if lang() == "fr" else 1)
    nl = "fr" if "Français" in pick else "en"
    if nl != lang(): set_lang(nl); st.rerun()

ss = st.session_state

# ──────── Garde ────────
if not ss.get("q_scores"):
    st.warning("⚠ " + t("q.empty.warning"))
    if st.button("📋 " + t("nav.questionnaire"), type="primary"):
        st.switch_page("pages/1_📋_Questionnaire.py")
    st.stop()

# ──────── Calcul du diagnostic (memoized par session) ────────
@st.cache_data(show_spinner="Calcul du diagnostic…")
def _compute(scores, lean, tech, profile):
    return run_full_diagnosis(scores, lean, tech, profile)

diag = _compute(
    dict(ss.q_scores), dict(ss.q_lean), dict(ss.q_tech),
    dict(ss.q_profile),
)
ss["diag"] = diag

# ──────── En-tête ────────
st.markdown(f"""
<div class="section-header" style="margin-top:8px;">
  <span class="label">RÉSULTATS</span>
  <h2 style="margin:6px 0 4px;">{t('d.title')}</h2>
</div>
""", unsafe_allow_html=True)

# ──────── Carte score (hero) ────────
sc_label = {"AL": "✅", "RT": "⚠️", "RO": "🔴"}[diag.alignment]
sc_color = ALIGNMENT_COLORS[diag.alignment]
align_name_fr = {"AL": "Alignement", "RT": "Retard technologique", "RO": "Retard organisationnel"}[diag.alignment]
align_name_en = {"AL": "Alignment",  "RT": "Technological lag",   "RO": "Organizational lag"}[diag.alignment]
align_name = align_name_fr if lang() == "fr" else align_name_en

st.markdown(f"""
<div class="score-card">
  <div class="score-label">{t('d.score')}</div>
  <div class="score-value">{diag.score:.1f}</div>
  <div class="score-sub">/ 100</div>
  <div class="score-composite">{sc_label} {diag.composite}</div>
</div>
""", unsafe_allow_html=True)

# ──────── Trio de KPI : Orga / Techno / Cible ────────
st.markdown("<div style='height:24px;'></div>", unsafe_allow_html=True)

k1, k2, k3 = st.columns(3)
def level_chip(level, label):
    cls = {"Initial": "chip-initial", "Intégré": "chip-integre", "Avancé": "chip-avance"}[level]
    return f"<div style='font-size:0.85rem;color:{COLORS['muted']};margin-bottom:8px;'>{label}</div>" \
           f"<span class='chip {cls}'>● {level}</span>"

with k1: st.markdown(level_chip(diag.org_level,  t("d.level.org")),  unsafe_allow_html=True)
with k2: st.markdown(level_chip(diag.tech_level, t("d.level.tech")), unsafe_allow_html=True)
with k3:
    target_label = "Niveau cible recommandé" if lang() == "fr" else "Recommended target level"
    st.markdown(level_chip(diag.target, target_label), unsafe_allow_html=True)

# ──────── Carte d'alignement ────────
st.markdown("<div style='height:24px;'></div>", unsafe_allow_html=True)
desc_key = {"AL": "d.al.desc", "RT": "d.rt.desc", "RO": "d.ro.desc"}[diag.alignment]
st.markdown(f"""
<div class="align-card align-{diag.alignment}">
  <div class="title {diag.alignment}">{sc_label} {align_name}</div>
  <div style="color:{COLORS['ink']};line-height:1.6;">{t(desc_key)}</div>
</div>
""", unsafe_allow_html=True)

# ──────── Visualisations ────────
st.markdown("<br/>", unsafe_allow_html=True)
left, right = st.columns([3, 2])
with left:
    st.markdown(f"<h3>{t('d.radar.title')}</h3>", unsafe_allow_html=True)
    fig = radar_subdims(diag.user_scores, diag.target_means,
                        user_label=t("d.your"), target_label=t("d.target"))
    st.plotly_chart(fig, use_container_width=True)
with right:
    st.markdown(f"<h3>{t('d.dims.title')}</h3>", unsafe_allow_html=True)
    fig = bar_dims(diag.user_scores, diag.target_means,
                   user_label=t("d.your"), target_label=t("d.target"))
    st.plotly_chart(fig, use_container_width=True)

# ──────── Boutons d'action ────────
st.markdown("<div style='height:24px;'></div>", unsafe_allow_html=True)
b1, b2, b3 = st.columns([1, 1, 1])
with b1:
    if st.button("💡 " + t("nav.reco"), type="primary", use_container_width=True):
        st.switch_page("pages/3_💡_Recommandations.py")
with b2:
    pdf_bytes = build_pdf(diag, lang=lang())
    st.download_button(t("pdf.download"), data=pdf_bytes,
                       file_name=f"Diagnostic_Lean40_{diag.composite}.pdf",
                       mime="application/pdf",
                       use_container_width=True)
with b3:
    if st.button("🔄 " + ("Modifier les réponses" if lang() == "fr" else "Edit answers"),
                  use_container_width=True):
        ss["q_step"] = 0
        st.switch_page("pages/1_📋_Questionnaire.py")

# ──────── Performance du modèle (transparence méthodologique) ────────
with st.expander("📈 Performance du modèle ML — détails méthodologiques", expanded=False):
    cv = diag.cv_metrics
    c1, c2, c3 = st.columns(3)
    c1.metric("Accuracy in-sample", f"{cv['in_sample']:.2f}")
    c2.metric("Accuracy CV (5-fold)", f"{cv['cv_mean']:.2f} ± {cv['cv_std']:.2f}")
    c3.metric("Nb. classes", "3")
    st.caption("Modèle : Arbre de décision (criterion=gini, min_samples_leaf=3). "
               "L'écart in-sample / CV reflète la variance d'échantillonnage liée à la taille du panel (n=59).")
