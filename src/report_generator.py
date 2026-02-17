"""
Générateur de rapports depuis analyses LLM
"""

import json
import os
import io
from datetime import datetime
from typing import Dict, Any, List, Tuple
from pathlib import Path
import matplotlib
matplotlib.use('Agg')  # Backend non-interactif
import matplotlib.pyplot as plt
import numpy as np


def generate_full_report(client_data: Dict, system_data: Dict, llm_analysis: Dict) -> str:
    """Générer rapport complet TXT"""
    
    report = []
    report.append(_header(system_data))
    report.append(_executive_summary(llm_analysis))
    report.append(_system_data(system_data))
    report.append(_detailed_analysis(llm_analysis))
    report.append(_recommendations(llm_analysis))
    report.append(_charts_suggestions(llm_analysis))
    report.append(_decision(llm_analysis))
    report.append(_footer(llm_analysis))
    
    return "\n\n".join(report)


def _header(system_data: Dict) -> str:
    """En-tête"""
    return f"""{'='*80}
RAPPORT D'ANALYSE DE RISQUE DE FRAUDE
{'='*80}

Client ID: {system_data.get('client_id', 'N/A')}
Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
Généré par: Système AI d'Analyse de Risque v2.0"""


def _executive_summary(llm: Dict) -> str:
    """Synthèse executive"""
    synth = llm.get('synthese_executive', {})
    
    return f"""{'─'*80}
📊 SYNTHÈSE EXECUTIVE
{'─'*80}

{synth.get('titre', 'N/A')}

{synth.get('resume_une_phrase', 'N/A')}

ÉVALUATION:
{synth.get('evaluation_risque_narrative', 'N/A')}

DÉCISION RECOMMANDÉE: {synth.get('decision_recommandee', 'N/A')}
NIVEAU D'URGENCE: {synth.get('niveau_urgence', 'N/A')}"""


def _system_data(system: Dict) -> str:
    """Données système"""
    return f"""{'─'*80}
📈 DONNÉES SYSTÈME
{'─'*80}

Score de Risque: {system.get('risk_score', 'N/A'):.2f}%
Classification: {system.get('risk_category', 'N/A')}

Alertes ({system.get('alert_count', 0)}):
{_format_list(system.get('alerts', []))}

Anomalies ({system.get('anomaly_count', 0)}):
{_format_list(system.get('anomalies', []))}

Points Forts ({len(system.get('strengths', []))}):
{_format_list(system.get('strengths', []))}

Profil Client:
{_format_dict(system.get('client_data', {}))}"""


def _detailed_analysis(llm: Dict) -> str:
    """Analyse détaillée"""
    detail = llm.get('analyse_detaillee', {})
    
    return f"""{'─'*80}
🔍 ANALYSE DÉTAILLÉE
{'─'*80}

ALERTES:
{detail.get('analyse_alertes', 'N/A')}

COMPORTEMENT:
{detail.get('analyse_comportementale', 'N/A')}

RED FLAGS FRAUDE:
{detail.get('red_flags_fraude', 'N/A')}

ÉLÉMENTS ATTÉNUANTS:
{detail.get('elements_attenuants', 'N/A')}"""


def _recommendations(llm: Dict) -> str:
    """Recommandations"""
    reco = llm.get('recommandations', {})
    
    return f"""{'─'*80}
💡 RECOMMANDATIONS
{'─'*80}

ACTIONS IMMÉDIATES:
{_format_list(reco.get('actions_immediates', []))}

ACTIONS COURT TERME:
{_format_list(reco.get('actions_court_terme', []))}

CONDITIONS DE RÉÉVALUATION:
{_format_list(reco.get('conditions_reevaluation', []))}"""


def _charts_suggestions(llm: Dict) -> str:
    """Graphiques suggérés"""
    charts = llm.get('graphiques_suggeres', [])
    
    if not charts:
        return f"""{'─'*80}
📊 VISUALISATIONS SUGGÉRÉES
{'─'*80}

Aucune"""
    
    lines = [f"""{'─'*80}
📊 VISUALISATIONS SUGGÉRÉES
{'─'*80}"""]
    
    for i, chart in enumerate(charts, 1):
        lines.append(f"""
{i}. {chart.get('type', 'N/A').upper()} - {chart.get('titre', 'N/A')}
   Description: {chart.get('description', 'N/A')}
   X: {chart.get('axe_x', 'N/A')} | Y: {chart.get('axe_y', 'N/A')}
   Utilité: {chart.get('utilite', 'N/A')}""")
    
    return "\n".join(lines)


def _decision(llm: Dict) -> str:
    """Décision finale"""
    dec = llm.get('decision_finale', {})
    
    return f"""{'─'*80}
⚖️  DÉCISION FINALE
{'─'*80}

VERDICT:
{dec.get('verdict', 'N/A')}

JUSTIFICATION:
{dec.get('justification', 'N/A')}

NIVEAU DE CONFIANCE: {dec.get('niveau_confiance', 'N/A')}

PROCHAINES ÉTAPES:
{dec.get('prochaines_etapes', 'N/A')}"""


def _footer(llm: Dict) -> str:
    """Pied de page"""
    meta = llm.get('metadata', {})
    
    return f"""{'─'*80}
ℹ️  MÉTADONNÉES
{'─'*80}

Modèle: {meta.get('provider', 'N/A')} ({meta.get('model', 'N/A')})
Généré: {meta.get('generated_at', 'N/A')}
Client: {meta.get('client_id', 'N/A')}

{'='*80}
FIN DU RAPPORT
{'='*80}"""


def _format_list(items: List[str]) -> str:
    """Formater liste"""
    if not items:
        return "  • Aucun"
    return "\n".join(f"  • {item}" for item in items)


def _format_dict(data: Dict) -> str:
    """Formater dictionnaire"""
    if not data:
        return "  • Aucune donnée"
    
    lines = []
    for key, value in data.items():
        if isinstance(value, float):
            lines.append(f"  • {key}: {value:.2f}")
        else:
            lines.append(f"  • {key}: {value}")
    
    return "\n".join(lines)


def save_report(client_id: str, report_text: str, output_dir: str = "reports") -> str:
    """Sauvegarder rapport TXT"""
    Path(output_dir).mkdir(exist_ok=True)
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"rapport_{client_id}_{timestamp}.txt"
    filepath = os.path.join(output_dir, filename)
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(report_text)
    
    return filepath


def save_analysis_json(client_id: str, full_data: Dict, output_dir: str = "reports") -> str:
    """Sauvegarder JSON"""
    Path(output_dir).mkdir(exist_ok=True)
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"analyse_{client_id}_{timestamp}.json"
    filepath = os.path.join(output_dir, filename)
    
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(full_data, f, indent=2, ensure_ascii=False)
    
    return filepath


def _create_risk_gauge_chart(risk_score: float, risk_category: str) -> io.BytesIO:
    """Créer un graphique de jauge pour le score de risque"""
    fig, ax = plt.subplots(figsize=(6, 3), subplot_kw={'projection': 'polar'})
    
    # Configuration
    theta = np.linspace(0, np.pi, 100)
    
    # Zones de risque
    colors_zones = ['#27ae60', '#f39c12', '#e74c3c']
    thresholds = [0, 40, 75, 100]
    
    for i in range(len(thresholds) - 1):
        start = np.pi * (1 - thresholds[i+1]/100)
        end = np.pi * (1 - thresholds[i]/100)
        theta_zone = np.linspace(start, end, 30)
        ax.fill_between(theta_zone, 0, 1, color=colors_zones[i], alpha=0.3)
    
    # Aiguille du score
    angle = np.pi * (1 - risk_score/100)
    ax.plot([angle, angle], [0, 0.9], color='black', linewidth=3)
    ax.plot(angle, 0.9, 'o', color='black', markersize=10)
    
    # Configuration des axes
    ax.set_ylim(0, 1)
    ax.set_theta_zero_location('W')
    ax.set_theta_direction(1)
    ax.set_xticks(np.pi * np.array([1, 0.75, 0.5, 0.25, 0]))
    ax.set_xticklabels(['0%', '25%', '50%', '75%', '100%'])
    ax.set_yticks([])
    ax.spines['polar'].set_visible(False)
    ax.grid(True, alpha=0.3)
    
    # Titre
    plt.title(f'Score de Risque: {risk_score:.1f}% - {risk_category}', 
              fontsize=14, fontweight='bold', pad=20)
    
    # Sauvegarder en buffer
    buf = io.BytesIO()
    plt.tight_layout()
    plt.savefig(buf, format='png', dpi=150, bbox_inches='tight')
    plt.close()
    buf.seek(0)
    return buf


def _create_metrics_comparison_chart(client_data: Dict, system_data: Dict) -> io.BytesIO:
    """Créer un graphique de comparaison des métriques vs seuils"""
    fig, ax = plt.subplots(figsize=(8, 5))
    
    # Métriques principales avec seuils
    metrics = {
        'Retard Pmt\n(jours)': {
            'value': client_data.get('avg_delay_days', 0),
            'threshold': 30,
            'higher_is_worse': True
        },
        'Instabilité\n(0-1)': {
            'value': client_data.get('payment_instability', 0),
            'threshold': 0.5,
            'higher_is_worse': True
        },
        'Utilisation\nCrédit (%)': {
            'value': client_data.get('credit_utilization', 0),
            'threshold': 70,
            'higher_is_worse': True
        },
        'Transactions\n/mois': {
            'value': client_data.get('monthly_transaction_count', 0),
            'threshold': 10,
            'higher_is_worse': False
        }
    }
    
    labels = list(metrics.keys())
    values = [metrics[k]['value'] for k in labels]
    thresholds = [metrics[k]['threshold'] for k in labels]
    
    # Normaliser les valeurs pour l'affichage
    normalized_values = []
    normalized_thresholds = []
    colors_bars = []
    
    for label in labels:
        m = metrics[label]
        val = m['value']
        thresh = m['threshold']
        
        # Normaliser sur 100
        if 'Instabilité' in label:
            val_norm = val * 100
            thresh_norm = thresh * 100
        elif 'Transactions' in label:
            val_norm = min(val / thresh * 50, 100)  # Cap à 100
            thresh_norm = 50
        else:
            val_norm = val
            thresh_norm = thresh
        
        normalized_values.append(val_norm)
        normalized_thresholds.append(thresh_norm)
        
        # Couleur selon si c'est au-dessus/en-dessous du seuil
        if m['higher_is_worse']:
            colors_bars.append('#e74c3c' if val > thresh else '#27ae60')
        else:
            colors_bars.append('#27ae60' if val >= thresh else '#f39c12')
    
    x = np.arange(len(labels))
    width = 0.35
    
    # Barres
    bars1 = ax.bar(x - width/2, normalized_values, width, label='Valeur Client', color=colors_bars, alpha=0.8)
    bars2 = ax.bar(x + width/2, normalized_thresholds, width, label='Seuil', color='gray', alpha=0.5)
    
    # Étiquettes
    ax.set_ylabel('Valeur', fontsize=11, fontweight='bold')
    ax.set_title('Comparaison Métriques de Risque', fontsize=13, fontweight='bold', pad=15)
    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=9)
    ax.legend(loc='upper right')
    ax.grid(axis='y', alpha=0.3)
    
    # Valeurs sur les barres
    for bar in bars1:
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height,
                f'{height:.1f}',
                ha='center', va='bottom', fontsize=8)
    
    plt.tight_layout()
    
    # Sauvegarder en buffer
    buf = io.BytesIO()
    plt.savefig(buf, format='png', dpi=150, bbox_inches='tight')
    plt.close()
    buf.seek(0)
    return buf


def _create_risk_radar_chart(client_data: Dict, system_data: Dict) -> io.BytesIO:
    """Créer un graphique radar du profil de risque"""
    fig, ax = plt.subplots(figsize=(7, 7), subplot_kw=dict(projection='polar'))
    
    # Dimensions du risque (normalisées 0-100)
    categories = [
        'Retard\nPaiement',
        'Instabilité\nFinancière',
        'Utilisation\nCrédit',
        'Activité\nTransactions',
        'Modifications\nProfil'
    ]
    
    # Calculer les scores normalisés
    values = [
        min(client_data.get('avg_delay_days', 0) / 60 * 100, 100),  # Max 60 jours
        client_data.get('payment_instability', 0) * 100,
        client_data.get('credit_utilization', 0),
        max(0, 100 - client_data.get('monthly_transaction_count', 0) * 5),  # Moins de transactions = plus de risque
        min(client_data.get('nb_modifs_profil', 0) * 10, 100)  # Max 10 modifs
    ]
    
    # Fermer le polygone
    values += values[:1]
    
    # Angles
    angles = np.linspace(0, 2 * np.pi, len(categories), endpoint=False).tolist()
    angles += angles[:1]
    
    # Tracer
    ax.plot(angles, values, 'o-', linewidth=2, color='#e74c3c', label='Profil Client')
    ax.fill(angles, values, alpha=0.25, color='#e74c3c')
    
    # Ligne de référence (seuil moyen)
    threshold_line = [50] * len(angles)
    ax.plot(angles, threshold_line, '--', linewidth=1.5, color='gray', alpha=0.7, label='Seuil Moyen')
    
    # Configuration
    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(categories, fontsize=10)
    ax.set_ylim(0, 100)
    ax.set_yticks([25, 50, 75, 100])
    ax.set_yticklabels(['25', '50', '75', '100'], fontsize=8, color='gray')
    ax.grid(True, alpha=0.3)
    ax.legend(loc='upper right', bbox_to_anchor=(1.3, 1.1))
    
    plt.title('Profil de Risque Multi-Dimensionnel', fontsize=13, fontweight='bold', pad=20)
    
    # Sauvegarder en buffer
    buf = io.BytesIO()
    plt.tight_layout()
    plt.savefig(buf, format='png', dpi=150, bbox_inches='tight')
    plt.close()
    buf.seek(0)
    return buf


def _create_alert_distribution_chart(system_data: Dict) -> io.BytesIO:
    """Créer un graphique de distribution des alertes/anomalies"""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))
    
    # Données
    alert_count = system_data.get('alert_count', 0)
    anomaly_count = system_data.get('anomaly_count', 0)
    strength_count = len(system_data.get('strengths', []))
    
    # Graphique 1: Répartition Alertes vs Points Forts
    categories = ['Alertes', 'Anomalies', 'Points\nForts']
    counts = [alert_count, anomaly_count, strength_count]
    colors_pie = ['#e74c3c', '#f39c12', '#27ae60']
    
    if sum(counts) > 0:
        wedges, texts, autotexts = ax1.pie(
            counts, 
            labels=categories, 
            colors=colors_pie,
            autopct='%1.0f%%',
            startangle=90,
            textprops={'fontsize': 10}
        )
        for autotext in autotexts:
            autotext.set_color('white')
            autotext.set_fontweight('bold')
    else:
        ax1.text(0.5, 0.5, 'Aucune donnée', ha='center', va='center')
    
    ax1.set_title('Répartition des Signaux', fontsize=12, fontweight='bold')
    
    # Graphique 2: Score total
    risk_score = system_data.get('risk_score', 0)
    
    # Jauge horizontale
    ax2.barh(['Score de\nRisque'], [risk_score], color='#e74c3c' if risk_score >= 75 else '#f39c12' if risk_score >= 40 else '#27ae60', height=0.5)
    ax2.set_xlim(0, 100)
    ax2.set_xlabel('Score (%)', fontsize=10)
    ax2.set_title(f'Score Global: {risk_score:.1f}%', fontsize=12, fontweight='bold')
    ax2.grid(axis='x', alpha=0.3)
    
    # Zones de risque en arrière-plan
    ax2.axvspan(0, 40, alpha=0.1, color='green')
    ax2.axvspan(40, 75, alpha=0.1, color='orange')
    ax2.axvspan(75, 100, alpha=0.1, color='red')
    
    # Annotations zones
    ax2.text(20, 0.7, 'FAIBLE', ha='center', fontsize=8, alpha=0.6)
    ax2.text(57.5, 0.7, 'MOYEN', ha='center', fontsize=8, alpha=0.6)
    ax2.text(87.5, 0.7, 'CRITIQUE', ha='center', fontsize=8, alpha=0.6)
    
    plt.tight_layout()
    
    # Sauvegarder en buffer
    buf = io.BytesIO()
    plt.savefig(buf, format='png', dpi=150, bbox_inches='tight')
    plt.close()
    buf.seek(0)
    return buf


def save_report_pdf(client_id: str, client_data: Dict, system_data: Dict, 
                    llm_analysis: Dict, output_dir: str = "reports") -> str:
    """Sauvegarder rapport en PDF avec mise en forme professionnelle"""
    try:
        from reportlab.lib import colors
        from reportlab.lib.pagesizes import A4, letter
        from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
        from reportlab.lib.units import inch
        from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
        from reportlab.platypus import KeepTogether, Image
        from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT, TA_JUSTIFY
        from reportlab.pdfbase import pdfmetrics
        from reportlab.pdfbase.ttfonts import TTFont
    except ImportError:
        raise ImportError("reportlab non installé. Exécutez: pip install reportlab>=4.0.0")
    
    Path(output_dir).mkdir(exist_ok=True)
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"rapport_{client_id}_{timestamp}.pdf"
    filepath = os.path.join(output_dir, filename)
    
    # Créer le document
    doc = SimpleDocTemplate(
        filepath,
        pagesize=letter,
        rightMargin=0.75*inch,
        leftMargin=0.75*inch,
        topMargin=0.75*inch,
        bottomMargin=0.75*inch
    )
    
    # Styles
    styles = getSampleStyleSheet()
    
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor=colors.HexColor('#1a1a1a'),
        spaceAfter=30,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold'
    )
    
    heading_style = ParagraphStyle(
        'CustomHeading',
        parent=styles['Heading2'],
        fontSize=14,
        textColor=colors.HexColor('#2c3e50'),
        spaceAfter=12,
        spaceBefore=12,
        fontName='Helvetica-Bold'
    )
    
    body_style = ParagraphStyle(
        'CustomBody',
        parent=styles['BodyText'],
        fontSize=10,
        textColor=colors.HexColor('#333333'),
        spaceAfter=6,
        alignment=TA_JUSTIFY,
        fontName='Helvetica'
    )
    
    # Contenu
    story = []
    
    # === EN-TÊTE ===
    story.append(Paragraph("RAPPORT D'ANALYSE DE RISQUE DE FRAUDE", title_style))
    story.append(Spacer(1, 0.2*inch))
    
    # Info client
    risk_score = system_data.get('risk_score', 0)
    risk_cat = system_data.get('risk_category', 'N/A')
    
    # Couleur selon le risque
    if risk_score >= 75:
        risk_color = colors.HexColor('#e74c3c')
    elif risk_score >= 40:
        risk_color = colors.HexColor('#f39c12')
    else:
        risk_color = colors.HexColor('#27ae60')
    
    info_data = [
        ['Client ID:', client_id],
        ['Date:', datetime.now().strftime('%Y-%m-%d %H:%M:%S')],
        ['Score de Risque:', f'{risk_score:.2f}%'],
        ['Classification:', risk_cat],
    ]
    
    info_table = Table(info_data, colWidths=[2*inch, 4*inch])
    info_table.setStyle(TableStyle([
        ('FONT', (0, 0), (0, -1), 'Helvetica-Bold', 10),
        ('FONT', (1, 0), (1, -1), 'Helvetica', 10),
        ('TEXTCOLOR', (0, 2), (0, 2), risk_color),
        ('TEXTCOLOR', (1, 2), (1, 2), risk_color),
        ('FONT', (1, 2), (1, 2), 'Helvetica-Bold', 12),
        ('TEXTCOLOR', (0, 3), (0, 3), risk_color),
        ('TEXTCOLOR', (1, 3), (1, 3), risk_color),
        ('FONT', (1, 3), (1, 3), 'Helvetica-Bold', 11),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('LEFTPADDING', (0, 0), (-1, -1), 0),
        ('RIGHTPADDING', (0, 0), (-1, -1), 0),
    ]))
    
    story.append(info_table)
    story.append(Spacer(1, 0.3*inch))
    
    # === SYNTHÈSE EXECUTIVE ===
    synth = llm_analysis.get('synthese_executive', {})
    
    story.append(Paragraph("📊 SYNTHÈSE EXECUTIVE", heading_style))
    story.append(Paragraph(f"<b>{synth.get('titre', 'N/A')}</b>", body_style))
    story.append(Paragraph(synth.get('resume_une_phrase', 'N/A'), body_style))
    story.append(Spacer(1, 0.1*inch))
    story.append(Paragraph("<b>Évaluation:</b>", body_style))
    story.append(Paragraph(synth.get('evaluation_risque_narrative', 'N/A'), body_style))
    
    decision_data = [
        ['Décision Recommandée:', synth.get('decision_recommandee', 'N/A')],
        ['Niveau d\'Urgence:', synth.get('niveau_urgence', 'N/A')],
    ]
    
    decision_table = Table(decision_data, colWidths=[2.5*inch, 3.5*inch])
    decision_table.setStyle(TableStyle([
        ('FONT', (0, 0), (0, -1), 'Helvetica-Bold', 10),
        ('FONT', (1, 0), (1, -1), 'Helvetica-Bold', 11),
        ('TEXTCOLOR', (1, 0), (1, 0), colors.HexColor('#e74c3c') if 'REJET' in synth.get('decision_recommandee', '') else colors.HexColor('#27ae60')),
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#f8f9fa')),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('LEFTPADDING', (0, 0), (-1, -1), 8),
        ('RIGHTPADDING', (0, 0), (-1, -1), 8),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
    ]))
    
    story.append(Spacer(1, 0.15*inch))
    story.append(decision_table)
    story.append(Spacer(1, 0.3*inch))
    
    # === DONNÉES SYSTÈME ===
    story.append(Paragraph("📈 DONNÉES SYSTÈME", heading_style))
    
    alerts = system_data.get('alerts', [])
    if alerts and alerts[0] != "Aucune alerte":
        story.append(Paragraph(f"<b>Alertes ({len(alerts)}):</b>", body_style))
        for alert in alerts[:5]:  # Limiter à 5
            story.append(Paragraph(f"🚨 {alert}", body_style))
    
    anomalies = system_data.get('anomalies', [])
    if anomalies:
        story.append(Spacer(1, 0.1*inch))
        story.append(Paragraph(f"<b>Anomalies ({len(anomalies)}):</b>", body_style))
        for anomaly in anomalies[:5]:
            story.append(Paragraph(f"⚠️ {anomaly}", body_style))
    
    strengths = system_data.get('strengths', [])
    if strengths:
        story.append(Spacer(1, 0.1*inch))
        story.append(Paragraph(f"<b>Points Forts ({len(strengths)}):</b>", body_style))
        for strength in strengths[:3]:
            story.append(Paragraph(f"✅ {strength}", body_style))
    
    story.append(Spacer(1, 0.3*inch))
    
    # === GRAPHIQUES VISUALISATIONS ===
    story.append(Paragraph("📊 VISUALISATIONS", heading_style))
    story.append(Spacer(1, 0.1*inch))
    
    # Générer et ajouter les graphiques
    try:
        # Graphique 1: Jauge de score
        gauge_buf = _create_risk_gauge_chart(risk_score, risk_cat)
        gauge_img = Image(gauge_buf, width=5*inch, height=2.5*inch)
        story.append(gauge_img)
        story.append(Spacer(1, 0.2*inch))
        
        # Graphique 2: Comparaison métriques
        metrics_buf = _create_metrics_comparison_chart(client_data, system_data)
        metrics_img = Image(metrics_buf, width=6*inch, height=3.5*inch)
        story.append(metrics_img)
        story.append(Spacer(1, 0.2*inch))
        
        # Nouvelle page pour les graphiques suivants
        story.append(PageBreak())
        
        # Graphique 3: Radar profil
        radar_buf = _create_risk_radar_chart(client_data, system_data)
        radar_img = Image(radar_buf, width=5.5*inch, height=5.5*inch)
        story.append(radar_img)
        story.append(Spacer(1, 0.2*inch))
        
        # Graphique 4: Distribution alertes
        dist_buf = _create_alert_distribution_chart(system_data)
        dist_img = Image(dist_buf, width=6.5*inch, height=3*inch)
        story.append(dist_img)
        
    except Exception as e:
        story.append(Paragraph(f"<i>Erreur génération graphiques: {e}</i>", body_style))
    
    story.append(Spacer(1, 0.3*inch))
    
    # === ANALYSE DÉTAILLÉE ===
    detail = llm_analysis.get('analyse_detaillee', {})
    
    story.append(Paragraph("🔍 ANALYSE DÉTAILLÉE", heading_style))
    
    if detail.get('analyse_alertes') and detail['analyse_alertes'] != "Analyse LLM non disponible":
        story.append(Paragraph("<b>Analyse des Alertes:</b>", body_style))
        story.append(Paragraph(detail.get('analyse_alertes', 'N/A'), body_style))
        story.append(Spacer(1, 0.1*inch))
        
        story.append(Paragraph("<b>Analyse Comportementale:</b>", body_style))
        story.append(Paragraph(detail.get('analyse_comportementale', 'N/A'), body_style))
        story.append(Spacer(1, 0.1*inch))
        
        story.append(Paragraph("<b>Red Flags Fraude:</b>", body_style))
        story.append(Paragraph(detail.get('red_flags_fraude', 'N/A'), body_style))
        story.append(Spacer(1, 0.1*inch))
        
        story.append(Paragraph("<b>Éléments Atténuants:</b>", body_style))
        story.append(Paragraph(detail.get('elements_attenuants', 'N/A'), body_style))
    else:
        story.append(Paragraph("<i>Analyse LLM non disponible (mode fallback)</i>", body_style))
    
    story.append(Spacer(1, 0.3*inch))
    
    # === RECOMMANDATIONS ===
    reco = llm_analysis.get('recommandations', {})
    
    story.append(Paragraph("💡 RECOMMANDATIONS", heading_style))
    
    if reco.get('actions_immediates'):
        story.append(Paragraph("<b>Actions Immédiates:</b>", body_style))
        for action in reco['actions_immediates']:
            story.append(Paragraph(f"• {action}", body_style))
        story.append(Spacer(1, 0.1*inch))
    
    if reco.get('actions_court_terme'):
        story.append(Paragraph("<b>Actions Court Terme:</b>", body_style))
        for action in reco['actions_court_terme']:
            story.append(Paragraph(f"• {action}", body_style))
        story.append(Spacer(1, 0.1*inch))
    
    if reco.get('conditions_reevaluation'):
        story.append(Paragraph("<b>Conditions de Réévaluation:</b>", body_style))
        for condition in reco['conditions_reevaluation']:
            story.append(Paragraph(f"• {condition}", body_style))
    
    story.append(Spacer(1, 0.3*inch))
    
    # === DÉCISION FINALE ===
    dec = llm_analysis.get('decision_finale', {})
    
    story.append(Paragraph("⚖️ DÉCISION FINALE", heading_style))
    story.append(Paragraph(f"<b>Verdict:</b> {dec.get('verdict', 'N/A')}", body_style))
    story.append(Paragraph(f"<b>Justification:</b> {dec.get('justification', 'N/A')}", body_style))
    story.append(Paragraph(f"<b>Niveau de Confiance:</b> {dec.get('niveau_confiance', 'N/A')}", body_style))
    story.append(Paragraph(f"<b>Prochaines Étapes:</b> {dec.get('prochaines_etapes', 'N/A')}", body_style))
    
    story.append(Spacer(1, 0.3*inch))
    
    # === MÉTADONNÉES ===
    meta = llm_analysis.get('metadata', {})
    
    footer_style = ParagraphStyle(
        'Footer',
        parent=styles['Normal'],
        fontSize=8,
        textColor=colors.HexColor('#666666'),
        alignment=TA_CENTER
    )
    
    story.append(Spacer(1, 0.5*inch))
    story.append(Paragraph("─" * 80, footer_style))
    story.append(Paragraph(
        f"Modèle: {meta.get('provider', 'N/A')} ({meta.get('model', 'N/A')}) | "
        f"Généré: {meta.get('generated_at', 'N/A')}", 
        footer_style
    ))
    story.append(Paragraph("Système AI d'Analyse de Risque v2.0", footer_style))
    
    # Générer le PDF
    doc.build(story)
    
    return filepath

