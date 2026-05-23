# -*- coding: utf-8 -*-
"""Page d'accueil — Maturity Diagnosis App v2."""
import streamlit as st
from core.styles import inject as inject_css
from core.i18n   import t, lang, set_lang
from core.constants import COLORS, DIMENSIONS, DIM_COLORS

st.set_page_config(
    page_title="Lean 4.0 Maturity Diagnosis",
    page_icon="🏭",
    layout="wide",
    initial_sidebar_state="expanded",
)
inject_css()

# ────────── Sidebar ──────────
with st.sidebar:
    st.markdown(f"### 🏭 Lean 4.0")
    st.markdown(f"<div style='color:{COLORS['muted']};font-size:0.85rem;margin-bottom:1.5rem;'>"
                f"Maturity Diagnosis</div>", unsafe_allow_html=True)
    st.markdown("---")
    current = lang()
    options = {"fr": "🇫🇷 Français", "en": "🇬🇧 English"}
    pick = st.radio(t("lang.label"), list(options.values()),
                    index=0 if current == "fr" else 1, label_visibility="visible")
    new_lang = "fr" if "Français" in pick else "en"
    if new_lang != current:
        set_lang(new_lang); st.rerun()
    st.markdown("---")
    st.markdown(f"<div style='color:{COLORS['muted']};font-size:0.78rem;line-height:1.5;'>"
                f"Application développée d'après les travaux de thèse de doctorat<br/>"
                f"<b>Oussama Ben Ali</b><br/>ENI Carthage — 2026</div>",
                unsafe_allow_html=True)

# ────────── HERO ──────────
st.markdown(f"""
<div class="hero">
  <div class="hero-kicker">{t('hero.kicker')}</div>
  <h1 class="hero-title">{t('hero.title')}</h1>
  <p class="hero-lead">{t('hero.lead')}</p>
  <div class="hero-cta-row">
    <a href="/Questionnaire" target="_self" class="hero-cta-primary">{t('hero.cta')}</a>
    <a href="/Vue_Globale" target="_self" class="hero-cta-secondary">{t('hero.demo')}</a>
  </div>
</div>
""", unsafe_allow_html=True)

# ────────── KPIs ──────────
st.markdown(f"""
<div class="kpi-grid">
  <div class="kpi">
    <div class="kpi-icon">🏢</div>
    <div class="kpi-value">59</div>
    <div class="kpi-label">{t('kpi.companies')}</div>
  </div>
  <div class="kpi">
    <div class="kpi-icon">📐</div>
    <div class="kpi-value">16</div>
    <div class="kpi-label">{t('kpi.subdims')}</div>
  </div>
  <div class="kpi">
    <div class="kpi-icon">📊</div>
    <div class="kpi-value">3</div>
    <div class="kpi-label">{t('kpi.levels')}</div>
  </div>
  <div class="kpi">
    <div class="kpi-icon">⚙️</div>
    <div class="kpi-value">29</div>
    <div class="kpi-label">{t('kpi.practices')}</div>
  </div>
</div>
""", unsafe_allow_html=True)

# ────────── Section : Modèle ──────────
st.markdown(f"""
<div class="section-header">
  <span class="label">MODÈLE</span>
  <h2>{t('model.title')}</h2>
  <p>{t('model.lead')}</p>
</div>
""", unsafe_allow_html=True)

dim_descriptions = {
    "fr": {
        "Leadership":              "Engagement de la direction, stratégie et communication.",
        "Supply Chain":            "Collaboration, traçabilité et impact sur les employés.",
        "Opérations":              "Standardisation, JIT et gestion des résistances.",
        "Technologies":            "Connectivité, automatisation et pilotage du changement.",
        "Organisation apprenante": "Formation, partage des connaissances et flexibilité.",
    },
    "en": {
        "Leadership":              "Management commitment, strategy and communication.",
        "Supply Chain":            "Collaboration, traceability and impact on employees.",
        "Opérations":              "Standardization, JIT and resistance management.",
        "Technologies":            "Connectivity, automation and change management.",
        "Organisation apprenante": "Training, knowledge sharing and flexibility.",
    },
}
desc = dim_descriptions[lang()]
cards_html = '<div class="dim-grid">'
for dim, items in DIMENSIONS.items():
    color = DIM_COLORS[dim]
    cards_html += f"""
      <div class="dim-card">
        <div class="dim-card-tag" style="background:{color};"></div>
        <h4>{dim}</h4>
        <p>{desc[dim]} <br/><small style="color:{COLORS['muted']};">{len(items)} sous-dim.</small></p>
      </div>"""
cards_html += "</div>"
st.markdown(cards_html, unsafe_allow_html=True)

# ────────── Section : Comment ça marche ──────────
st.markdown(f"""
<div class="section-header">
  <span class="label">PROCESSUS</span>
  <h2>{t('steps.title')}</h2>
</div>
<div class="step-row">
  <div class="step">
    <div class="step-num">1</div>
    <h4>{t('steps.s1.t')}</h4>
    <p>{t('steps.s1.d')}</p>
  </div>
  <div class="step">
    <div class="step-num">2</div>
    <h4>{t('steps.s2.t')}</h4>
    <p>{t('steps.s2.d')}</p>
  </div>
  <div class="step">
    <div class="step-num">3</div>
    <h4>{t('steps.s3.t')}</h4>
    <p>{t('steps.s3.d')}</p>
  </div>
  <div class="step">
    <div class="step-num">4</div>
    <h4>{t('steps.s4.t')}</h4>
    <p>{t('steps.s4.d')}</p>
  </div>
</div>
""", unsafe_allow_html=True)

# ────────── CTA final ──────────
st.markdown("<div style='height:40px;'></div>", unsafe_allow_html=True)
c1, c2, c3 = st.columns([1, 2, 1])
with c2:
    if st.button(t("hero.cta"), type="primary", use_container_width=True, key="cta_final"):
        st.switch_page("pages/1_📋_Questionnaire.py")

# ────────── Footer ──────────
st.markdown(f"<div class='app-footer'>{t('footer')}</div>", unsafe_allow_html=True)
