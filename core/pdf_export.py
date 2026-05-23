# -*- coding: utf-8 -*-
"""Génération d'un rapport PDF du diagnostic via reportlab."""
from __future__ import annotations
from io import BytesIO
from datetime import datetime

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether
)

from .constants import ALIGNMENT, LEVELS, COLORS as APP_COLORS

PRIMARY = colors.HexColor(APP_COLORS["primary"])
ACCENT  = colors.HexColor(APP_COLORS["accent"])
WARN    = colors.HexColor(APP_COLORS["warn"])
DANGER  = colors.HexColor(APP_COLORS["danger"])
INK     = colors.HexColor(APP_COLORS["ink"])
MUTED   = colors.HexColor(APP_COLORS["muted"])
SOFT    = colors.HexColor(APP_COLORS["bg_soft"])

ALIGN_COLOR = {"AL": ACCENT, "RT": WARN, "RO": DANGER}

def _styles():
    ss = getSampleStyleSheet()
    return {
        "h1":   ParagraphStyle("h1", parent=ss["Title"], fontSize=22, textColor=PRIMARY,
                                spaceAfter=8, fontName="Helvetica-Bold"),
        "h2":   ParagraphStyle("h2", parent=ss["Heading2"], fontSize=14, textColor=PRIMARY,
                                spaceBefore=14, spaceAfter=8, fontName="Helvetica-Bold"),
        "h3":   ParagraphStyle("h3", parent=ss["Heading3"], fontSize=11.5, textColor=PRIMARY,
                                spaceBefore=8, spaceAfter=4, fontName="Helvetica-Bold"),
        "body": ParagraphStyle("body", parent=ss["Normal"], fontSize=10, leading=14,
                                textColor=INK, alignment=TA_JUSTIFY),
        "lead": ParagraphStyle("lead", parent=ss["Normal"], fontSize=11, leading=16,
                                textColor=MUTED, alignment=TA_LEFT, spaceAfter=10),
        "score": ParagraphStyle("score", parent=ss["Normal"], fontSize=42, leading=46,
                                textColor=PRIMARY, alignment=TA_CENTER, fontName="Helvetica-Bold"),
        "kpi":  ParagraphStyle("kpi", parent=ss["Normal"], fontSize=14, leading=18,
                                textColor=PRIMARY, alignment=TA_CENTER, fontName="Helvetica-Bold"),
        "kpil": ParagraphStyle("kpil", parent=ss["Normal"], fontSize=8.5, leading=10,
                                textColor=MUTED, alignment=TA_CENTER),
        "small":ParagraphStyle("small", parent=ss["Normal"], fontSize=8, leading=11,
                                textColor=MUTED, alignment=TA_LEFT),
        "centered_b": ParagraphStyle("cb", parent=ss["Normal"], fontSize=10, leading=14,
                                textColor=colors.white, alignment=TA_CENTER, fontName="Helvetica-Bold"),
    }

def build_pdf(diag, lang: str = "fr") -> bytes:
    buf = BytesIO()
    doc = SimpleDocTemplate(buf, pagesize=A4,
                            leftMargin=1.8*cm, rightMargin=1.8*cm,
                            topMargin=1.6*cm, bottomMargin=1.6*cm,
                            title="Rapport Diagnostic Lean 4.0", author="Maturity Diagnosis App")
    S = _styles()
    flow = []

    is_fr = (lang == "fr")
    def L(fr, en): return fr if is_fr else en

    # Titre
    flow.append(Paragraph(L("Rapport de diagnostic — Maturité Lean 4.0",
                            "Diagnosis Report — Lean 4.0 Maturity"), S["h1"]))
    flow.append(Paragraph(L(f"Généré le {datetime.now().strftime('%d/%m/%Y à %Hh%M')}",
                            f"Generated on {datetime.now().strftime('%Y-%m-%d at %H:%M')}"),
                          S["small"]))
    flow.append(Spacer(1, 0.3*cm))

    # Profil
    p = diag.user_profile
    profile_rows = [
        [L("Taille", "Size"),  p.get("taille", "—")],
        [L("Secteur", "Sector"), p.get("secteur", "—")],
        [L("Pays", "Country"), p.get("pays", "—")],
    ]
    t = Table(profile_rows, colWidths=[4*cm, 12*cm])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (0,-1), SOFT),
        ("FONTNAME", (0,0), (0,-1), "Helvetica-Bold"),
        ("TEXTCOLOR", (0,0), (0,-1), PRIMARY),
        ("FONTSIZE", (0,0), (-1,-1), 9.5),
        ("ROWBACKGROUNDS", (1,0), (1,-1), [colors.white, colors.white]),
        ("BOX", (0,0), (-1,-1), 0.5, colors.HexColor("#E6ECF2")),
        ("INNERGRID", (0,0), (-1,-1), 0.25, colors.HexColor("#E6ECF2")),
        ("VALIGN", (0,0), (-1,-1), "MIDDLE"),
        ("LEFTPADDING", (0,0), (-1,-1), 8),
        ("RIGHTPADDING", (0,0), (-1,-1), 8),
        ("TOPPADDING", (0,0), (-1,-1), 6),
        ("BOTTOMPADDING", (0,0), (-1,-1), 6),
    ]))
    flow.append(t)
    flow.append(Spacer(1, 0.4*cm))

    # Score principal — cartouche
    align_label = ALIGNMENT[diag.alignment]
    align_color = ALIGN_COLOR[diag.alignment]
    card_data = [[
        Paragraph(f"<b>{L('Score TOPSIS', 'TOPSIS score')}</b><br/>"
                  f"<font size=32 color='#1F4E79'><b>{diag.score:.1f}</b></font><br/>"
                  f"<font size=9 color='#8896A4'>/ 100</font>", S["body"]),
        Paragraph(f"<b>{L('Indice composite', 'Composite index')}</b><br/>"
                  f"<font size=24 color='#1F4E79'><b>{diag.composite}</b></font><br/>"
                  f"<font size=9 color='#8896A4'>{diag.alignment} = {align_label}</font>", S["body"]),
    ]]
    t = Table(card_data, colWidths=[8.5*cm, 8.5*cm])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,-1), SOFT),
        ("BOX", (0,0), (-1,-1), 1, PRIMARY),
        ("LEFTPADDING", (0,0), (-1,-1), 16),
        ("RIGHTPADDING", (0,0), (-1,-1), 16),
        ("TOPPADDING", (0,0), (-1,-1), 12),
        ("BOTTOMPADDING", (0,0), (-1,-1), 12),
    ]))
    flow.append(t)
    flow.append(Spacer(1, 0.4*cm))

    # Niveaux
    flow.append(Paragraph(L("Niveaux de maturité identifiés",
                            "Identified maturity levels"), S["h2"]))
    lev_data = [
        [L("Maturité organisationnelle (K-Means)", "Organizational maturity (K-Means)"), diag.org_level],
        [L("Maturité technologique (arbre de décision)", "Technological maturity (decision tree)"), diag.tech_level],
        [L("Scénario d'alignement", "Alignment scenario"), f"{diag.alignment} — {align_label}"],
        [L("Niveau cible recommandé", "Recommended target level"), diag.target],
    ]
    t = Table(lev_data, colWidths=[10*cm, 7*cm])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (0,-1), SOFT),
        ("FONTNAME", (0,0), (0,-1), "Helvetica-Bold"),
        ("FONTNAME", (1,0), (1,-1), "Helvetica-Bold"),
        ("TEXTCOLOR", (0,0), (0,-1), PRIMARY),
        ("TEXTCOLOR", (1,2), (1,2), align_color),
        ("FONTSIZE", (0,0), (-1,-1), 10),
        ("BOX", (0,0), (-1,-1), 0.5, colors.HexColor("#E6ECF2")),
        ("INNERGRID", (0,0), (-1,-1), 0.25, colors.HexColor("#E6ECF2")),
        ("LEFTPADDING", (0,0), (-1,-1), 10),
        ("RIGHTPADDING", (0,0), (-1,-1), 10),
        ("TOPPADDING", (0,0), (-1,-1), 8),
        ("BOTTOMPADDING", (0,0), (-1,-1), 8),
    ]))
    flow.append(t)
    flow.append(Spacer(1, 0.4*cm))

    # Interprétation
    interpretations = {
        "AL": L("Cohérence entre vos capacités organisationnelles et votre outillage technique. "
                "Continuez à approfondir progressivement, en évitant les déséquilibres.",
                "Coherence between your organizational capabilities and your technical tooling. "
                "Keep deepening gradually while avoiding imbalances."),
        "RT": L("Vos capacités organisationnelles dépassent vos technologies déployées : potentiel "
                "non exploité. Priorisez l'investissement dans les méthodes Lean et technologies I4.0.",
                "Your organizational capabilities exceed your deployed technologies: untapped potential. "
                "Prioritize investment in Lean methods and I4.0 technologies."),
        "RO": L("Vos technologies dépassent vos capacités organisationnelles : numérisation sans "
                "transformation. Renforcez d'abord l'organisation avant de nouveaux investissements technologiques.",
                "Your technologies exceed your organizational capabilities: digitization without "
                "transformation. Strengthen the organization first before further technology investment."),
    }
    flow.append(Paragraph(L("Interprétation", "Interpretation"), S["h3"]))
    flow.append(Paragraph(interpretations[diag.alignment], S["body"]))
    flow.append(Spacer(1, 0.4*cm))

    # Recommandations organisationnelles
    flow.append(Paragraph(L("Recommandations — volet organisationnel",
                            "Recommendations — organizational pillar"), S["h2"]))
    if diag.recs.org_gaps:
        hdr = [L("Dimension", "Dimension"), L("Sous-dimension", "Sub-dimension"),
               L("Vous", "You"), L("Cible", "Target"), L("Écart", "Gap")]
        rows = [hdr]
        for dim, short, u, tgt in diag.recs.org_gaps[:8]:
            rows.append([dim, short, f"{u:.2f}", f"{tgt:.2f}", f"+{tgt-u:.2f}"])
        t = Table(rows, colWidths=[3.6*cm, 6.0*cm, 1.8*cm, 1.8*cm, 1.8*cm])
        t.setStyle(TableStyle([
            ("BACKGROUND", (0,0), (-1,0), PRIMARY),
            ("TEXTCOLOR", (0,0), (-1,0), colors.white),
            ("FONTNAME", (0,0), (-1,0), "Helvetica-Bold"),
            ("FONTSIZE", (0,0), (-1,-1), 9),
            ("ALIGN", (2,0), (4,-1), "CENTER"),
            ("BOX", (0,0), (-1,-1), 0.5, colors.HexColor("#E6ECF2")),
            ("INNERGRID", (0,0), (-1,-1), 0.25, colors.HexColor("#E6ECF2")),
            ("ROWBACKGROUNDS", (0,1), (-1,-1), [colors.white, SOFT]),
            ("LEFTPADDING", (0,0), (-1,-1), 6),
            ("RIGHTPADDING", (0,0), (-1,-1), 6),
            ("TOPPADDING", (0,0), (-1,-1), 5),
            ("BOTTOMPADDING", (0,0), (-1,-1), 5),
        ]))
        flow.append(t)
    else:
        flow.append(Paragraph(L("Aucun écart significatif détecté avec le niveau cible.",
                                "No significant gap detected vs the target level."), S["body"]))
    flow.append(Spacer(1, 0.4*cm))

    # Recommandations Lean
    flow.append(Paragraph(L("Méthodes Lean à adopter en priorité",
                            "Lean methods to adopt as a priority"), S["h2"]))
    if diag.recs.lean_to_adopt:
        rows = [[L("Méthode", "Method"), L("Adoption au niveau cible", "Adoption at target level")]]
        for name, rate in diag.recs.lean_to_adopt[:8]:
            rows.append([name, f"{rate:.0%}"])
        t = Table(rows, colWidths=[12*cm, 5*cm])
        t.setStyle(TableStyle([
            ("BACKGROUND", (0,0), (-1,0), PRIMARY),
            ("TEXTCOLOR", (0,0), (-1,0), colors.white),
            ("FONTNAME", (0,0), (-1,0), "Helvetica-Bold"),
            ("FONTSIZE", (0,0), (-1,-1), 9.5),
            ("ALIGN", (1,0), (1,-1), "CENTER"),
            ("ROWBACKGROUNDS", (0,1), (-1,-1), [colors.white, SOFT]),
            ("BOX", (0,0), (-1,-1), 0.5, colors.HexColor("#E6ECF2")),
            ("INNERGRID", (0,0), (-1,-1), 0.25, colors.HexColor("#E6ECF2")),
            ("LEFTPADDING", (0,0), (-1,-1), 8),
            ("RIGHTPADDING", (0,0), (-1,-1), 8),
            ("TOPPADDING", (0,0), (-1,-1), 5),
            ("BOTTOMPADDING", (0,0), (-1,-1), 5),
        ]))
        flow.append(t)
    else:
        flow.append(Paragraph(L("Vos méthodes Lean couvrent déjà celles du niveau cible.",
                                "Your Lean methods already cover those of the target level."), S["body"]))
    flow.append(Spacer(1, 0.4*cm))

    # Recommandations Tech
    flow.append(Paragraph(L("Technologies I4.0 à adopter en priorité",
                            "I4.0 technologies to adopt as a priority"), S["h2"]))
    if diag.recs.tech_to_adopt:
        rows = [[L("Technologie", "Technology"), L("Adoption au niveau cible", "Adoption at target level")]]
        for name, rate in diag.recs.tech_to_adopt[:8]:
            rows.append([name, f"{rate:.0%}"])
        t = Table(rows, colWidths=[12*cm, 5*cm])
        t.setStyle(TableStyle([
            ("BACKGROUND", (0,0), (-1,0), PRIMARY),
            ("TEXTCOLOR", (0,0), (-1,0), colors.white),
            ("FONTNAME", (0,0), (-1,0), "Helvetica-Bold"),
            ("FONTSIZE", (0,0), (-1,-1), 9.5),
            ("ALIGN", (1,0), (1,-1), "CENTER"),
            ("ROWBACKGROUNDS", (0,1), (-1,-1), [colors.white, SOFT]),
            ("BOX", (0,0), (-1,-1), 0.5, colors.HexColor("#E6ECF2")),
            ("INNERGRID", (0,0), (-1,-1), 0.25, colors.HexColor("#E6ECF2")),
            ("LEFTPADDING", (0,0), (-1,-1), 8),
            ("RIGHTPADDING", (0,0), (-1,-1), 8),
            ("TOPPADDING", (0,0), (-1,-1), 5),
            ("BOTTOMPADDING", (0,0), (-1,-1), 5),
        ]))
        flow.append(t)
    else:
        flow.append(Paragraph(L("Vos technologies I4.0 couvrent déjà celles du niveau cible.",
                                "Your I4.0 technologies already cover those of the target level."), S["body"]))

    flow.append(Spacer(1, 0.6*cm))
    flow.append(Paragraph(L(
        "Méthodologie : K-Means (k=3) sur les 16 sous-dimensions du modèle Lean 4.0, "
        "score TOPSIS absolu (vⱼ⁺ = 5, vⱼ⁻ = 1), prédiction de la maturité technologique "
        "via arbre de décision (in-sample = {ins:.2f}, CV 5-fold = {cv:.2f} ± {std:.2f}).",
        "Methodology: K-Means (k=3) on the 16 sub-dimensions of the Lean 4.0 model, "
        "absolute TOPSIS score (vⱼ⁺ = 5, vⱼ⁻ = 1), technological maturity prediction via "
        "decision tree (in-sample = {ins:.2f}, 5-fold CV = {cv:.2f} ± {std:.2f}).").format(
            ins=diag.cv_metrics["in_sample"],
            cv=diag.cv_metrics["cv_mean"],
            std=diag.cv_metrics["cv_std"],
        ), S["small"]))
    flow.append(Paragraph(L(
        "Application développée à partir des travaux de thèse de Ben Ali (2026). "
        "Les recommandations constituent des pistes d'orientation et non des solutions figées.",
        "App built from the doctoral work of Ben Ali (2026). Recommendations are guiding "
        "suggestions, not prescriptive solutions."), S["small"]))

    doc.build(flow)
    return buf.getvalue()
