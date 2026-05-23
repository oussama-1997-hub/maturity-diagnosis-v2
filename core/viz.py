# -*- coding: utf-8 -*-
"""Visualisations Plotly (radars, barres, heatmaps, ACP)."""
from __future__ import annotations
from typing import Dict, List
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px

from .constants import (
    DIMENSIONS, ALL_SUBDIMS, COLORS, DIM_COLORS, LEVEL_COLORS, LEVELS
)

LAYOUT_BASE = dict(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(family="Inter, sans-serif", color=COLORS["ink"], size=13),
    margin=dict(l=20, r=20, t=50, b=20),
)

# ─────────────────────────────────────────────────────────────────────────────
def radar_subdims(user_scores: Dict[str, float],
                  target_means: Dict[str, float],
                  user_label: str = "Votre entreprise",
                  target_label: str = "Moyenne niveau cible") -> go.Figure:
    labels = [short for _, short, _ in ALL_SUBDIMS]
    fulls  = [full  for _, _, full  in ALL_SUBDIMS]
    user_vals   = [user_scores.get(f, 0)   for f in fulls]
    target_vals = [target_means.get(f, 0)  for f in fulls]
    fig = go.Figure()
    fig.add_trace(go.Scatterpolar(
        r=target_vals + [target_vals[0]],
        theta=labels + [labels[0]],
        fill="toself", name=target_label,
        line=dict(color=COLORS["primary_lt"], width=2),
        fillcolor="rgba(46,116,181,0.18)",
    ))
    fig.add_trace(go.Scatterpolar(
        r=user_vals + [user_vals[0]],
        theta=labels + [labels[0]],
        fill="toself", name=user_label,
        line=dict(color=COLORS["warn"], width=2.5),
        fillcolor="rgba(198,92,0,0.22)",
    ))
    fig.update_layout(
        **LAYOUT_BASE,
        polar=dict(
            radialaxis=dict(range=[0, 5], showline=False, gridcolor="#E6ECF2",
                           tickfont=dict(size=10, color=COLORS["muted"])),
            angularaxis=dict(tickfont=dict(size=11, color=COLORS["ink"])),
            bgcolor="rgba(0,0,0,0)",
        ),
        showlegend=True, height=520,
        legend=dict(orientation="h", yanchor="bottom", y=-0.12, xanchor="center", x=0.5),
    )
    return fig

# ─────────────────────────────────────────────────────────────────────────────
def bar_dims(user_scores: Dict[str, float],
             target_means: Dict[str, float],
             user_label: str = "Vous",
             target_label: str = "Niveau cible") -> go.Figure:
    rows = []
    for dim, items in DIMENSIONS.items():
        u = np.mean([user_scores.get(full, 0)  for _, full in items])
        t = np.mean([target_means.get(full, 0) for _, full in items])
        rows.append((dim, user_label, u))
        rows.append((dim, target_label, t))
    df = pd.DataFrame(rows, columns=["Dimension", "Série", "Score"])
    fig = px.bar(df, x="Dimension", y="Score", color="Série", barmode="group",
                 color_discrete_map={user_label: COLORS["warn"], target_label: COLORS["primary_lt"]})
    fig.update_layout(**LAYOUT_BASE, height=400, yaxis=dict(range=[0, 5], title=""),
                      xaxis=dict(title=""),
                      legend=dict(orientation="h", yanchor="bottom", y=-0.25, xanchor="center", x=0.5))
    fig.update_traces(marker=dict(line=dict(width=0)), hovertemplate="<b>%{x}</b><br>%{y:.2f}/5<extra></extra>")
    return fig

# ─────────────────────────────────────────────────────────────────────────────
def pca_scatter(coords: np.ndarray, labels: np.ndarray,
                explained: List[float], highlight_idx: int = None) -> go.Figure:
    df = pd.DataFrame({
        "PC1": coords[:, 0], "PC2": coords[:, 1], "Niveau": labels,
    })
    fig = px.scatter(df, x="PC1", y="PC2", color="Niveau",
                     color_discrete_map=LEVEL_COLORS, opacity=0.85,
                     category_orders={"Niveau": LEVELS},
                     hover_data={"PC1": ":.2f", "PC2": ":.2f"})
    fig.update_traces(marker=dict(size=12, line=dict(width=1.5, color="white")))
    if highlight_idx is not None and 0 <= highlight_idx < len(coords):
        fig.add_trace(go.Scatter(
            x=[coords[highlight_idx, 0]], y=[coords[highlight_idx, 1]],
            mode="markers+text", text=[f"Ent. #{highlight_idx}"],
            textposition="top center",
            marker=dict(size=22, symbol="star", color=COLORS["primary"],
                       line=dict(width=2, color="white")),
            name="Cas étudié", showlegend=False,
        ))
    fig.update_layout(**LAYOUT_BASE, height=560,
                      xaxis=dict(title=f"PC1 ({explained[0]*100:.1f} %)", gridcolor="#E6ECF2", zerolinecolor="#D6DEE7"),
                      yaxis=dict(title=f"PC2 ({explained[1]*100:.1f} %)", gridcolor="#E6ECF2", zerolinecolor="#D6DEE7"),
                      legend=dict(orientation="h", yanchor="bottom", y=-0.18, xanchor="center", x=0.5))
    return fig

# ─────────────────────────────────────────────────────────────────────────────
def heatmap_practices(df: pd.DataFrame, labels: np.ndarray, cols: List[str],
                       palette: str = "Blues") -> go.Figure:
    rates = pd.DataFrame(index=[c.split("::", 1)[1] for c in cols], columns=LEVELS)
    for lvl in LEVELS:
        mask = labels == lvl
        rates[lvl] = df.loc[mask, cols].mean().values
    rates = rates.astype(float).sort_values("Avancé", ascending=True)
    fig = go.Figure(data=go.Heatmap(
        z=rates.values, x=rates.columns, y=rates.index,
        colorscale=palette, zmin=0, zmax=1,
        text=[[f"{v:.0%}" for v in row] for row in rates.values],
        texttemplate="%{text}",
        textfont=dict(size=11, color=COLORS["ink"]),
        colorbar=dict(title="Taux", thickness=12, tickformat=".0%"),
        hovertemplate="<b>%{y}</b><br>Niveau %{x}: %{z:.0%}<extra></extra>",
    ))
    fig.update_layout(**LAYOUT_BASE, height=max(360, 24 * len(rates) + 100),
                      xaxis=dict(side="top"), yaxis=dict(autorange="reversed"))
    return fig

# ─────────────────────────────────────────────────────────────────────────────
def gauge_score(score: float) -> go.Figure:
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=score,
        number={"suffix": " / 100", "font": {"size": 36, "color": COLORS["primary"],
                                             "family": "Space Grotesk"}},
        gauge={
            "axis": {"range": [0, 100], "tickwidth": 1, "tickcolor": COLORS["muted"]},
            "bar": {"color": COLORS["primary"], "thickness": 0.7},
            "bgcolor": "#F4F7FB",
            "borderwidth": 0,
            "steps": [
                {"range": [0,  45],  "color": COLORS["initial"] + "33"},
                {"range": [45, 66],  "color": COLORS["integre"] + "33"},
                {"range": [66, 100], "color": COLORS["avance"]  + "33"},
            ],
            "threshold": {"line": {"color": COLORS["ink"], "width": 3}, "thickness": 0.8, "value": score},
        },
    ))
    fig.update_layout(**LAYOUT_BASE, height=300)
    return fig

# ─────────────────────────────────────────────────────────────────────────────
def sector_pie(df: pd.DataFrame, sector_col: str = "Secteur industriel") -> go.Figure:
    s = df[sector_col].fillna("Non renseigné").value_counts()
    fig = px.pie(values=s.values, names=s.index, hole=0.55,
                 color_discrete_sequence=px.colors.sequential.Blues_r)
    fig.update_traces(textposition="outside", textinfo="label+percent",
                      marker=dict(line=dict(color="white", width=2)))
    fig.update_layout(**LAYOUT_BASE, height=440, showlegend=False)
    return fig
