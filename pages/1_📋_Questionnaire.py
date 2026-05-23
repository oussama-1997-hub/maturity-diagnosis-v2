# -*- coding: utf-8 -*-
"""Questionnaire d'auto-évaluation (étapes : profil → sous-dim → Lean → Tech → review)."""
import streamlit as st
from core.styles import inject as inject_css
from core.i18n   import t, lang, set_lang
from core.constants import DIMENSIONS, DIM_COLORS, LEAN_PRACTICES, TECH_PRACTICES, COLORS

st.set_page_config(page_title=t("q.title"), page_icon="📋", layout="wide")
inject_css()

# ──────── Sidebar (langue) ────────
with st.sidebar:
    st.markdown("### 🏭 Lean 4.0")
    st.markdown("---")
    options = {"fr": "🇫🇷 Français", "en": "🇬🇧 English"}
    pick = st.radio(t("lang.label"), list(options.values()),
                    index=0 if lang() == "fr" else 1)
    new_lang = "fr" if "Français" in pick else "en"
    if new_lang != lang(): set_lang(new_lang); st.rerun()

# ──────── État de session ────────
ss = st.session_state
ss.setdefault("q_step", 0)
ss.setdefault("q_profile", {"taille": "", "secteur": "", "pays": ""})
ss.setdefault("q_scores", {})
ss.setdefault("q_lean", {p: False for p in LEAN_PRACTICES})
ss.setdefault("q_tech", {p: False for p in TECH_PRACTICES})

STEPS = ["q.step.profile", "q.step.subdims", "q.step.lean", "q.step.tech", "q.step.review"]
N = len(STEPS)

# ──────── En-tête ────────
st.markdown(f"""
<div class="section-header" style="margin-top:8px;">
  <span class="label">QUESTIONNAIRE</span>
  <h2 style="margin:6px 0 4px;">{t('q.title')}</h2>
  <p>{t('q.lead')}</p>
</div>
""", unsafe_allow_html=True)

# Stepper
stepper = '<div class="stepper">'
for i in range(N):
    cls = "done" if i < ss.q_step else ("current" if i == ss.q_step else "")
    stepper += f'<div class="{cls}"></div>'
stepper += "</div>"
st.markdown(stepper, unsafe_allow_html=True)
st.caption(t("q.progress", step=ss.q_step + 1, total=N) + " — " + t(STEPS[ss.q_step]))

st.markdown("<br/>", unsafe_allow_html=True)

# ──────── ÉTAPE 0 : Profil ────────
if ss.q_step == 0:
    c1, c2, c3 = st.columns(3)
    with c1:
        ss.q_profile["taille"] = st.selectbox(
            t("q.size.label"),
            ["", "PME (< 250 salariés)", "Grande entreprise (≥ 250 salariés)",
             "SME (< 250 employees)", "Large (≥ 250 employees)"],
            index=0 if not ss.q_profile["taille"] else
                ["", "PME (< 250 salariés)", "Grande entreprise (≥ 250 salariés)",
                 "SME (< 250 employees)", "Large (≥ 250 employees)"].index(ss.q_profile["taille"]),
        )
    with c2:
        secteurs = ["Électrique/électronique", "Aéronautique", "Automobile", "Câblage",
                    "Agroalimentaire", "Mécanique/métallurgie", "Pharmaceutique",
                    "Textile/habillement", "Énergétique", "Autre"]
        ss.q_profile["secteur"] = st.selectbox(
            t("q.sector.label"), [""] + secteurs,
            index=([""] + secteurs).index(ss.q_profile["secteur"])
            if ss.q_profile["secteur"] in [""] + secteurs else 0,
        )
    with c3:
        ss.q_profile["pays"] = st.text_input(t("q.country.label"), value=ss.q_profile["pays"],
                                              placeholder="Tunisie / Tunisia")

# ──────── ÉTAPE 1 : Sous-dimensions ────────
elif ss.q_step == 1:
    st.info("💡 " + t("q.likert.help"))
    for dim, items in DIMENSIONS.items():
        with st.container():
            color = DIM_COLORS[dim]
            st.markdown(
                f"<h3 style='color:{color};border-left:5px solid {color};padding-left:12px;"
                f"margin-top:24px;margin-bottom:8px;'>{dim}</h3>",
                unsafe_allow_html=True)
            for short, full in items:
                ss.q_scores[full] = st.slider(
                    short, 1, 5, ss.q_scores.get(full, 3), 1,
                    key=f"sl_{full}", help=t("q.likert.help"),
                )

# ──────── ÉTAPE 2 : Méthodes Lean ────────
elif ss.q_step == 2:
    st.info("💡 " + t("q.lean.help"))
    cols = st.columns(3)
    for i, practice in enumerate(LEAN_PRACTICES):
        with cols[i % 3]:
            ss.q_lean[practice] = st.checkbox(
                practice, value=ss.q_lean.get(practice, False), key=f"lean_{practice}"
            )

# ──────── ÉTAPE 3 : Technologies I4.0 ────────
elif ss.q_step == 3:
    st.info("💡 " + t("q.tech.help"))
    cols = st.columns(2)
    for i, practice in enumerate(TECH_PRACTICES):
        with cols[i % 2]:
            ss.q_tech[practice] = st.checkbox(
                practice, value=ss.q_tech.get(practice, False), key=f"tech_{practice}"
            )

# ──────── ÉTAPE 4 : Validation ────────
else:
    n_scores  = sum(1 for v in ss.q_scores.values() if v)
    avg_score = sum(ss.q_scores.values()) / max(n_scores, 1)
    n_lean = sum(1 for v in ss.q_lean.values() if v)
    n_tech = sum(1 for v in ss.q_tech.values() if v)
    profile_ok = all(ss.q_profile.values())

    c1, c2, c3, c4 = st.columns(4)
    with c1: st.metric(t("q.review.profile"),  "✅" if profile_ok else "—")
    with c2: st.metric(t("q.review.scores"),   f"{avg_score:.2f}/5")
    with c3: st.metric(t("q.review.lean"),     f"{n_lean}/{len(LEAN_PRACTICES)}")
    with c4: st.metric(t("q.review.tech"),     f"{n_tech}/{len(TECH_PRACTICES)}")
    st.markdown("---")
    st.success("✨ " + ("Prêt pour le diagnostic !" if lang() == "fr" else "Ready for the diagnosis!"))

# ──────── Navigation ────────
st.markdown("<br/>", unsafe_allow_html=True)
nav1, nav2, nav3 = st.columns([1, 2, 1])
with nav1:
    if ss.q_step > 0:
        if st.button(t("q.prev"), use_container_width=True):
            ss.q_step -= 1; st.rerun()
with nav3:
    if ss.q_step < N - 1:
        if st.button(t("q.next"), type="primary", use_container_width=True):
            ss.q_step += 1; st.rerun()
    else:
        if st.button("🚀 " + t("q.submit"), type="primary", use_container_width=True):
            ss["diagnosis_ready"] = True
            st.switch_page("pages/2_📊_Diagnostic.py")
