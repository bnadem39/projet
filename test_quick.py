"""
Test rapide - Génération d'un rapport sans API (mode fallback)
"""

from src.llm_analyzer import create_fallback_analysis
from src.report_generator import generate_full_report, save_report, save_analysis_json, save_report_pdf

# Données client à HAUT risque
client_data = {
    'client_id': 'CLI_TEST_001',
    'avg_delay_days': 42.5,
    'payment_instability': 0.78,
    'credit_utilization': 92.3,
    'monthly_transaction_count': 5,
    'nb_modifs_profil': 8,
    'ratio_rejets': 0.28,
    'montant_moyen_transaction': 18500
}

risk_score = 83.7

alerts = [
    "Retards de paiement importants (42.5 jours en moyenne)",
    "Instabilité financière élevée (0.78)",
    "Utilisation du crédit excessive (92.3%)",
    "Modifications du profil suspectes (8 modifications en 3 mois)",
    "Taux de rejet élevé (28%)"
]

anomalies = [
    "Augmentation brutale des montants de transaction après modification du profil",
    "Transactions provenant de zones géographiques inhabituelles",
    "Activité nocturne suspecte"
]

strengths = [
    "Client depuis 10 mois",
    "Quelques paiements effectués à temps"
]

print("\n" + "="*80)
print("GÉNÉRATION DE RAPPORT DE TEST - MODE FALLBACK")
print("="*80)

# Analyse fallback (sans LLM)
print("\n🔄 Génération de l'analyse (mode fallback)...")
analysis = create_fallback_analysis(risk_score, alerts)

# Données système
system_data = {
    'client_id': client_data['client_id'],
    'risk_score': risk_score,
    'risk_category': 'CRITIQUE',
    'alert_count': len(alerts),
    'alerts': alerts,
    'anomaly_count': len(anomalies),
    'anomalies': anomalies,
    'strengths': strengths,
    'client_data': client_data
}

# Génération du rapport
print("📝 Génération du rapport complet...")
report_text = generate_full_report(client_data, system_data, analysis)

# Sauvegarde
txt_path = save_report(client_data['client_id'], report_text)
json_path = save_analysis_json(client_data['client_id'], {
    'system_data': system_data,
    'llm_analysis': analysis
})

print(f"\n✅ Rapport TXT sauvegardé: {txt_path}")
print(f"✅ Analyse JSON sauvegardée: {json_path}")

# Génération PDF
print("📄 Génération du PDF...")
try:
    pdf_path = save_report_pdf(client_data['client_id'], client_data, system_data, analysis)
    print(f"✅ Rapport PDF sauvegardé: {pdf_path}")
except Exception as e:
    print(f"⚠️ Erreur génération PDF: {e}")
    pdf_path = None

# Affichage du rapport
print("\n" + "="*80)
print("RAPPORT COMPLET")
print("="*80 + "\n")
print(report_text)

print("\n" + "="*80)
print("✅ GÉNÉRATION TERMINÉE!")
print("="*80)
print("\nNote: Ce rapport a été généré en MODE FALLBACK (sans LLM).")
print("Pour une analyse complète avec IA, configurez votre clé API dans .env\n")
