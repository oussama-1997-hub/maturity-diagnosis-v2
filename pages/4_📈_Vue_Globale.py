# -*- coding: utf-8 -*-
"""Page Vue Globale : ACP des 59 entreprises + heatmaps + secteurs."""
import streamlit as st
from core.styles import inject as inject_css
from core.i18n   import t, lang, set_lang
from core.constants import COLORS, LEVELS
from core.engine import load_dataset, fit_kmeans, fit_pca, lean_cols, tech_cols
from core.viz    import pca_scatter, heatmap_practices, sector_pie

st.set_page_config(page_title="Vue Globale", page_icon="📈", layout="wide")
inject_css()

with st.sidebar:
    st.markdown("### 🏭 Lean 4.0"); st.markdown("---")
    options = {"fr": "🇫🇷 Français", "en": "🇬🇧 English"}
    pick = st.radio(t("lang.label"), list(options.values()),
                    index=0 if lang() == "fr" else 1)
    nl = "fr" if "Français" in pick else "en"
    if nl != lang(): set_lang(nl); st.rerun()

st.markdown(f"""
<div class="section-header" style="margin-top:8px;">
  <span class="label">PANEL — 59 ENTREPRISES</span>
  <h2 style="margin:6px 0 4px;">{t('g.title')}</h2>
  <p>{t('g.lead')}</p>
</div>
""", unsafe_allow_html=True)

df = load_dataset()
_, _, labels = fit_kmeans(df)
pca, coords = fit_pca(df)

# Statistiques par niveau
counts = {lv: int((labels == lv).sum()) for lv in LEVELS}
c1, c2, c3, c4 = st.columns(4)
c1.metric("Total", len(df))
c2.metric(LEVELS[0], counts[LEVELS[0]])
c3.metric(LEVELS[1], counts[LEVELS[1]])
c4.metric(LEVELS[2], counts[LEVELS[2]])

st.markdown("---")

# ──────── ACP ────────
st.markdown(f"<h3>{t('g.pca.title')}</h3>", unsafe_allow_html=True)
fig = pca_scatter(coords, labels, list(pca.explained_variance_ratio_))
st.plotly_chart(fig, use_container_width=True)

st.markdown(
    f"<small style='color:{COLORS['muted']};'>"
    f"Variance expliquée : PC1 = {pca.explained_variance_ratio_[0]*100:.1f}%, "
    f"PC2 = {pca.explained_variance_ratio_[1]*100:.1f}%, "
    f"cumul = {sum(pca.explained_variance_ratio_)*100:.1f}%."
    "</small>", unsafe_allow_html=True)

# ──────── Heatmaps ────────
st.markdown("---")
col_l, col_r = st.columns(2)
with col_l:
    st.markdown(f"<h3>{t('g.heat.lean')}</h3>", unsafe_allow_html=True)
    fig = heatmap_practices(df, labels, lean_cols(df), palette="Blues")
    st.plotly_chart(fig, use_container_width=True)
with col_r:
    st.markdown(f"<h3>{t('g.heat.tech')}</h3>", unsafe_allow_html=True)
    fig = heatmap_practices(df, labels, tech_cols(df), palette="Oranges")
    st.plotly_chart(fig, use_container_width=True)

# ──────── Secteurs ────────
st.markdown("---")
st.markdown(f"<h3>{t('g.sectors')}</h3>", unsafe_allow_html=True)
sector_col = "Secteur industriel"
if sector_col in df.columns:
    fig = sector_pie(df, sector_col)
    st.plotly_chart(fig, use_container_width=True)
