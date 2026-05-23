# -*- coding: utf-8 -*-
"""CSS premium injecté dans Streamlit : gradients, cartes, animations."""
import streamlit as st
from .constants import COLORS

CSS = f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=Space+Grotesk:wght@500;600;700&display=swap');

/* ────────── Reset visuel ────────── */
.main > div {{ padding-top: 1.5rem; padding-bottom: 4rem; max-width: 1200px; }}
html, body, [class*="css"] {{
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif !important;
    color: {COLORS['ink']};
}}
h1, h2, h3, h4 {{ font-family: 'Space Grotesk', 'Inter', sans-serif !important;
    letter-spacing: -0.015em; font-weight: 700; }}
h1 {{ font-size: 2.4rem !important; }}
h2 {{ font-size: 1.7rem !important; margin-top: 2rem !important; }}
h3 {{ font-size: 1.25rem !important; }}

/* ────────── Sidebar ────────── */
[data-testid="stSidebar"] > div:first-child {{
    background: linear-gradient(180deg, #FFFFFF 0%, {COLORS['bg_soft']} 100%);
    border-right: 1px solid #E6ECF2;
}}
[data-testid="stSidebar"] .stRadio > label {{ font-weight: 600; color: {COLORS['primary']}; }}

/* ────────── HERO (page d'accueil) ────────── */
.hero {{
    position: relative;
    border-radius: 28px;
    padding: 70px 56px 64px;
    margin: 8px 0 36px;
    background: linear-gradient(135deg, #0E2E51 0%, {COLORS['primary']} 45%, {COLORS['primary_lt']} 100%);
    color: #FFFFFF;
    overflow: hidden;
    box-shadow: 0 30px 60px -30px rgba(31, 78, 121, 0.45);
}}
.hero::before {{
    content: ""; position: absolute; top: -120px; right: -120px;
    width: 360px; height: 360px; border-radius: 50%;
    background: radial-gradient(circle, rgba(255,255,255,0.18), transparent 70%);
    animation: float 14s ease-in-out infinite;
}}
.hero::after {{
    content: ""; position: absolute; bottom: -100px; left: -80px;
    width: 280px; height: 280px; border-radius: 50%;
    background: radial-gradient(circle, rgba(91, 175, 108, 0.22), transparent 70%);
    animation: float 18s ease-in-out infinite reverse;
}}
@keyframes float {{
    0%, 100% {{ transform: translate(0, 0) scale(1); }}
    50%      {{ transform: translate(20px, -20px) scale(1.05); }}
}}
.hero-kicker {{
    display: inline-block; padding: 6px 14px; border-radius: 999px;
    background: rgba(255, 255, 255, 0.12); backdrop-filter: blur(8px);
    font-size: 0.78rem; font-weight: 600; letter-spacing: 0.18em;
    margin-bottom: 22px; border: 1px solid rgba(255,255,255,0.18);
}}
.hero-title {{
    font-family: 'Space Grotesk', sans-serif;
    font-size: 3.4rem; font-weight: 800; line-height: 1.05;
    margin: 0 0 18px; letter-spacing: -0.03em;
}}
.hero-lead {{
    font-size: 1.18rem; line-height: 1.6; max-width: 720px;
    color: rgba(255,255,255,0.92); margin: 0 0 32px;
    font-weight: 400;
}}
.hero-cta-row {{ display: flex; gap: 14px; flex-wrap: wrap; }}
.hero-cta-primary, .hero-cta-secondary {{
    display: inline-block; padding: 14px 26px; border-radius: 12px;
    font-weight: 600; text-decoration: none !important; font-size: 1rem;
    transition: all 0.25s ease;
}}
.hero-cta-primary {{
    background: #FFFFFF; color: {COLORS['primary']} !important;
    box-shadow: 0 8px 24px rgba(0,0,0,0.18);
}}
.hero-cta-primary:hover {{ transform: translateY(-2px); box-shadow: 0 14px 32px rgba(0,0,0,0.24); }}
.hero-cta-secondary {{
    background: transparent; color: #FFFFFF !important;
    border: 1.5px solid rgba(255,255,255,0.4);
}}
.hero-cta-secondary:hover {{ background: rgba(255,255,255,0.1); border-color: rgba(255,255,255,0.7); }}

/* ────────── KPI cards ────────── */
.kpi-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(180px, 1fr)); gap: 18px; margin: 8px 0 36px; }}
.kpi {{
    background: #FFFFFF; border: 1px solid #E6ECF2; border-radius: 18px;
    padding: 24px 22px; position: relative; overflow: hidden;
    transition: all 0.25s ease;
    box-shadow: 0 4px 12px rgba(31, 78, 121, 0.05);
}}
.kpi:hover {{ transform: translateY(-4px); box-shadow: 0 14px 32px rgba(31, 78, 121, 0.12); border-color: {COLORS['primary_lt']}; }}
.kpi::before {{
    content: ""; position: absolute; top: 0; left: 0; width: 4px; height: 100%;
    background: linear-gradient(180deg, {COLORS['primary']}, {COLORS['primary_lt']});
    border-radius: 18px 0 0 18px;
}}
.kpi-value {{
    font-family: 'Space Grotesk', sans-serif;
    font-size: 2.6rem; font-weight: 700; color: {COLORS['primary']};
    line-height: 1; margin-bottom: 6px;
}}
.kpi-label {{ font-size: 0.85rem; color: {COLORS['neutral']}; font-weight: 500; text-transform: uppercase; letter-spacing: 0.05em; }}
.kpi-icon {{ font-size: 1.4rem; position: absolute; top: 20px; right: 20px; opacity: 0.35; }}

/* ────────── Dim cards ────────── */
.dim-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 18px; margin: 22px 0; }}
.dim-card {{
    background: #FFFFFF; border-radius: 16px; padding: 22px; border: 1px solid #E6ECF2;
    transition: all 0.25s ease;
}}
.dim-card:hover {{ transform: translateY(-2px); box-shadow: 0 14px 32px rgba(31,78,121,0.08); }}
.dim-card-tag {{
    display: inline-block; width: 38px; height: 38px; border-radius: 11px;
    margin-bottom: 14px; position: relative;
}}
.dim-card-tag::after {{
    content: ""; position: absolute; inset: 7px; background: rgba(255,255,255,0.4); border-radius: 6px;
}}
.dim-card h4 {{ margin: 0 0 8px; font-size: 1.05rem; font-weight: 600; color: {COLORS['ink']}; }}
.dim-card p  {{ margin: 0; font-size: 0.88rem; color: {COLORS['neutral']}; line-height: 1.5; }}

/* ────────── Step cards (Comment ça marche) ────────── */
.step-row {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 18px; }}
.step {{
    background: #FFFFFF; border-radius: 16px; padding: 26px 22px;
    border: 1px solid #E6ECF2; position: relative; transition: all 0.25s ease;
}}
.step:hover {{ transform: translateY(-3px); box-shadow: 0 16px 36px rgba(31, 78, 121, 0.1); }}
.step-num {{
    display: inline-flex; align-items: center; justify-content: center;
    width: 42px; height: 42px; border-radius: 12px;
    background: {COLORS['primary_xlt']}; color: {COLORS['primary']};
    font-family: 'Space Grotesk', sans-serif; font-weight: 700; font-size: 1.1rem;
    margin-bottom: 14px;
}}
.step h4 {{ margin: 0 0 8px; font-size: 1.05rem; font-weight: 600; }}
.step p  {{ margin: 0; color: {COLORS['neutral']}; font-size: 0.9rem; line-height: 1.55; }}

/* ────────── Section header ────────── */
.section-header {{ margin: 40px 0 16px; }}
.section-header .label {{
    display: inline-block; padding: 4px 12px; border-radius: 6px;
    background: {COLORS['primary_xlt']}; color: {COLORS['primary']};
    font-size: 0.72rem; font-weight: 700; letter-spacing: 0.12em; margin-bottom: 10px;
}}
.section-header h2 {{ margin: 0 0 6px !important; }}
.section-header p {{ color: {COLORS['neutral']}; font-size: 1rem; margin: 0; }}

/* ────────── Stepper ────────── */
.stepper {{ display: flex; gap: 6px; margin: 18px 0 28px; }}
.stepper > div {{
    flex: 1; height: 6px; border-radius: 999px; background: #E6ECF2;
    transition: background 0.3s ease;
}}
.stepper > div.done    {{ background: {COLORS['accent']}; }}
.stepper > div.current {{ background: linear-gradient(90deg, {COLORS['primary']} 0%, {COLORS['primary_lt']} 100%); }}

/* ────────── Big score (Diagnostic) ────────── */
.score-card {{
    background: linear-gradient(135deg, {COLORS['primary']} 0%, {COLORS['primary_lt']} 100%);
    color: #FFFFFF; border-radius: 22px; padding: 36px;
    box-shadow: 0 20px 50px -20px rgba(31, 78, 121, 0.45);
    position: relative; overflow: hidden;
}}
.score-card .score-label {{
    font-size: 0.78rem; font-weight: 600; letter-spacing: 0.18em;
    text-transform: uppercase; opacity: 0.85;
}}
.score-card .score-value {{
    font-family: 'Space Grotesk', sans-serif;
    font-size: 5.2rem; font-weight: 800; line-height: 1; margin: 8px 0 4px;
}}
.score-card .score-sub {{ font-size: 1rem; opacity: 0.9; }}
.score-card .score-composite {{
    margin-top: 18px; display: inline-block; padding: 8px 16px; border-radius: 10px;
    background: rgba(255,255,255,0.15); backdrop-filter: blur(8px);
    font-family: 'Space Grotesk', sans-serif; font-weight: 700; font-size: 1.4rem;
    letter-spacing: 0.02em;
}}

/* ────────── Result chips ────────── */
.chip {{
    display: inline-flex; align-items: center; gap: 8px;
    padding: 8px 16px; border-radius: 999px;
    font-weight: 600; font-size: 0.95rem;
    border: 1.5px solid; background: #FFFFFF;
}}
.chip-initial   {{ color: #B85A2E; border-color: #B85A2E; background: #FFF1E8; }}
.chip-integre   {{ color: #8C7400; border-color: #C9AE2E; background: #FFF8DD; }}
.chip-avance    {{ color: #2E6A3C; border-color: #5BAF6C; background: #E0EFD6; }}

/* ────────── Alignment cards ────────── */
.align-card {{
    border-radius: 18px; padding: 22px 24px; border: 1.5px solid;
    margin: 8px 0;
}}
.align-AL {{ border-color: {COLORS['accent']};  background: {COLORS['accent_lt']}; }}
.align-RT {{ border-color: {COLORS['warn']};    background: {COLORS['warn_lt']}; }}
.align-RO {{ border-color: {COLORS['danger']};  background: {COLORS['danger_lt']}; }}
.align-card .title {{ font-weight: 700; font-size: 1.15rem; margin: 0 0 6px; }}
.align-card .AL    {{ color: {COLORS['accent']}; }}
.align-card .RT    {{ color: {COLORS['warn']}; }}
.align-card .RO    {{ color: {COLORS['danger']}; }}

/* ────────── Reco list ────────── */
.reco-item {{
    display: grid; grid-template-columns: 1fr auto; gap: 14px; align-items: center;
    padding: 14px 18px; border-radius: 12px; background: #FFFFFF;
    border: 1px solid #E6ECF2; margin-bottom: 10px;
    transition: all 0.2s ease;
}}
.reco-item:hover {{ border-color: {COLORS['primary_lt']}; transform: translateX(4px); }}
.reco-item .name {{ font-weight: 600; color: {COLORS['ink']}; }}
.reco-item .meta {{ font-size: 0.82rem; color: {COLORS['neutral']}; margin-top: 2px; }}
.reco-item .badge {{
    background: {COLORS['primary_xlt']}; color: {COLORS['primary']};
    padding: 4px 12px; border-radius: 999px; font-weight: 700; font-size: 0.85rem;
}}
.reco-item.empty {{
    border-color: {COLORS['accent_lt']}; background: #F1F8EC;
    color: {COLORS['accent']}; text-align: center; font-weight: 500;
}}

/* ────────── Footer ────────── */
.app-footer {{
    margin-top: 60px; padding-top: 24px; border-top: 1px solid #E6ECF2;
    text-align: center; color: {COLORS['muted']}; font-size: 0.85rem;
}}

/* ────────── Hide Streamlit chrome ────────── */
#MainMenu, footer {{ visibility: hidden; }}
[data-testid="stHeader"] {{ background: transparent; }}
.stApp > header {{ background: transparent; }}

/* ────────── Buttons ────────── */
.stButton > button {{
    border-radius: 11px; padding: 10px 22px; font-weight: 600;
    transition: all 0.2s ease;
}}
.stButton > button[kind="primary"] {{
    background: linear-gradient(135deg, {COLORS['primary']}, {COLORS['primary_lt']});
    border: none; color: white; box-shadow: 0 6px 16px rgba(31, 78, 121, 0.25);
}}
.stButton > button[kind="primary"]:hover {{
    transform: translateY(-2px); box-shadow: 0 10px 24px rgba(31, 78, 121, 0.35);
}}

/* ────────── Inputs ────────── */
.stSelectbox > div > div, .stMultiSelect > div > div {{ border-radius: 10px; }}
.stSlider > div > div > div {{ background: linear-gradient(90deg, {COLORS['primary']}, {COLORS['primary_lt']}); }}

/* ────────── Metric override ────────── */
[data-testid="stMetricValue"] {{ font-family: 'Space Grotesk', sans-serif; }}
</style>
"""

def inject():
    st.markdown(CSS, unsafe_allow_html=True)
