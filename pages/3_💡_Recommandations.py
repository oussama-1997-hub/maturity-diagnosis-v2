# -*- coding: utf-8 -*-
"""Page Recommandations : gaps organisationnels + méthodes Lean + technologies I4.0."""
import streamlit as st
from core.styles import inject as inject_css
from core.i18n   import t, lang, set_lang
from core.constants import COLORS, DIM_COLORS

st.set_page_config(page_title="Recommandations", page_icon="💡", layout="wide")
inject_css()

with st.sidebar:
    st.markdown("### 🏭 Lean 4.0"); st.markdown("---")
    options = {"fr": "🇫🇷 Français", "en": "🇬🇧 English"}
    pick = st.radio(t("lang.label"), list(options.values()),
                    index=0 if lang() == "fr" else 1)
    nl = "fr" if "Français" in pick else "en"
    if nl != lang(): set_lang(nl); st.rerun()

ss = st.session_state
if "diag" not in ss:
    st.warning("⚠ " + t("q.empty.warning"))
    if st.button("📋 " + t("nav.questionnaire"), type="primary"):
        st.switch_page("pages/1_📋_Questionnaire.py")
    st.stop()

diag = ss["diag"]

st.markdown(f"""
<div class="section-header" style="margin-top:8px;">
  <span class="label">PLAN D'ACTION</span>
  <h2 style="margin:6px 0 4px;">{t('r.title')}</h2>
  <p>{t('r.lead')}</p>
</div>
""", unsafe_allow_html=True)

# ──────── Synthèse mini ────────
c1, c2, c3 = st.columns(3)
c1.metric(t("d.level.org"),    diag.org_level)
c2.metric(t("d.level.tech"),   diag.tech_level)
c3.metric("→ " + ("Cible" if lang() == "fr" else "Target"), diag.target)
st.markdown("---")

# ──────── Volet organisationnel ────────
st.markdown(f"<h3 style='color:{COLORS['primary']};'>🏛 {t('r.org')}</h3>", unsafe_allow_html=True)
if diag.recs.org_gaps:
    for dim, short, u, tgt in diag.recs.org_gaps[:10]:
        color = DIM_COLORS.get(dim, COLORS["primary"])
        gap = tgt - u
        st.markdown(f"""
        <div class="reco-item">
          <div>
            <div style="display:inline-block;width:8px;height:8px;border-radius:50%;background:{color};vertical-align:middle;margin-right:8px;"></div>
            <span class="name">{short}</span>
            <div class="meta">{dim} · {t('r.gap')} : {u:.1f} → {tgt:.1f} (Δ +{gap:.2f})</div>
          </div>
          <div class="badge">+{gap:.1f}</div>
        </div>
        """, unsafe_allow_html=True)
else:
    st.markdown(f"<div class='reco-item empty'>✓ {('Aucun écart majeur détecté.' if lang()=='fr' else 'No major gap detected.')}</div>",
                unsafe_allow_html=True)

# ──────── Volet Lean ────────
st.markdown(f"<h3 style='color:{COLORS['primary']};margin-top:32px;'>🛠 {t('r.lean')}</h3>",
            unsafe_allow_html=True)
if diag.recs.lean_to_adopt:
    for name, rate in diag.recs.lean_to_adopt[:10]:
        st.markdown(f"""
        <div class="reco-item">
          <div>
            <div style="display:inline-block;width:8px;height:8px;border-radius:50%;background:{COLORS['integre']};vertical-align:middle;margin-right:8px;"></div>
            <span class="name">{name}</span>
            <div class="meta">{t('r.adoption')} : {rate:.0%}</div>
          </div>
          <div class="badge">{rate:.0%}</div>
        </div>
        """, unsafe_allow_html=True)
else:
    st.markdown(f"<div class='reco-item empty'>{t('r.empty.lean')}</div>",
                unsafe_allow_html=True)

# ──────── Volet Tech ────────
st.markdown(f"<h3 style='color:{COLORS['primary']};margin-top:32px;'>⚙ {t('r.tech')}</h3>",
            unsafe_allow_html=True)
if diag.recs.tech_to_adopt:
    for name, rate in diag.recs.tech_to_adopt[:10]:
        st.markdown(f"""
        <div class="reco-item">
          <div>
            <div style="display:inline-block;width:8px;height:8px;border-radius:50%;background:{COLORS['warn']};vertical-align:middle;margin-right:8px;"></div>
            <span class="name">{name}</span>
            <div class="meta">{t('r.adoption')} : {rate:.0%}</div>
          </div>
          <div class="badge">{rate:.0%}</div>
        </div>
        """, unsafe_allow_html=True)
else:
    st.markdown(f"<div class='reco-item empty'>{t('r.empty.tech')}</div>",
                unsafe_allow_html=True)

# ──────── PDF ────────
st.markdown("<div style='height:32px;'></div>", unsafe_allow_html=True)
from core.pdf_export import build_pdf
pdf_bytes = build_pdf(diag, lang=lang())
c1, c2 = st.columns([1, 1])
with c1:
    st.download_button(t("pdf.download"), data=pdf_bytes,
                       file_name=f"Diagnostic_Lean40_{diag.composite}.pdf",
                       mime="application/pdf",
                       type="primary", use_container_width=True)
with c2:
    if st.button("📊 " + t("nav.diagnostic"), use_container_width=True):
        st.switch_page("pages/2_📊_Diagnostic.py")
