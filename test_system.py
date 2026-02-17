"""
Test Rapide Sans API - Vérifie que tout est installé correctement
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / 'src'))


def test_imports():
    """Tester les imports"""
    print("\n🧪 Test 1: Imports des modules...")
    
    try:
        from src.llm_analyzer import LLMRiskAnalyzer, create_fallback_analysis
        from src.report_generator import generate_full_report
        from src.config import LLM_PROVIDER
        print("   ✓ Tous les modules importés")
        print(f"   → Provider configuré: {LLM_PROVIDER}")
        return True
    except Exception as e:
        print(f"   ✗ Erreur: {e}")
        return False


def test_fallback():
    """Tester l'analyse fallback"""
    print("\n🧪 Test 2: Analyse fallback (sans API)...")
    
    try:
        from src.llm_analyzer import create_fallback_analysis
        
        analysis = create_fallback_analysis(risk_score=92.0, alerts=["Test alerte"])
        
        assert 'synthese_executive' in analysis
        assert 'analyse_detaillee' in analysis
        assert 'recommandations' in analysis
        assert 'decision_finale' in analysis
        
        print("   ✓ Analyse fallback fonctionne")
        print(f"   → Décision: {analysis['synthese_executive']['decision_recommandee']}")
        return True
    except Exception as e:
        print(f"   ✗ Erreur: {e}")
        return False


def test_report_generation():
    """Tester génération rapport"""
    print("\n🧪 Test 3: Génération de rapport...")
    
    try:
        from src.llm_analyzer import create_fallback_analysis
        from src.report_generator import generate_full_report
        
        client_data = {
            'client_id': 'TEST_001',
            'avg_delay_days': 32.5,
            'credit_utilization': 0.94,
            'monthly_transaction_count': 58,
            'taux_utilisation_credit': 94
        }
        
        analysis = create_fallback_analysis(92.0, ["Alerte test"])
        
        system_data = {
            'client_id': 'TEST_001',
            'risk_score': 92.0,
            'risk_category': 'CRITIQUE',
            'alert_count': 1,
            'alerts': ["Alerte test"],
            'anomaly_count': 1,
            'anomalies': ["Anomalie test"],
            'strengths': [],
            'client_data': client_data
        }
        
        report = generate_full_report(client_data, system_data, analysis)
        
        assert 'RAPPORT D\'ANALYSE' in report
        assert 'TEST_001' in report
        assert 'SYNTHÈSE' in report
        
        print("   ✓ Rapport généré correctement")
        print(f"   → Longueur: {len(report)} caractères")
        return True
    except Exception as e:
        print(f"   ✗ Erreur: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_api_config():
    """Tester configuration API"""
    print("\n🧪 Test 4: Configuration API...")
    
    try:
        from src.config import LLM_PROVIDER, OPENAI_API_KEY, HUGGINGFACE_API_KEY
        
        print(f"   → Provider: {LLM_PROVIDER}")
        
        if LLM_PROVIDER == "openai":
            if OPENAI_API_KEY:
                print("   ✓ Clé OpenAI configurée")
            else:
                print("   ⚠️ Clé OpenAI manquante (créez .env)")
        elif LLM_PROVIDER == "huggingface":
            if HUGGINGFACE_API_KEY:
                print("   ✓ Clé HuggingFace configurée")
            else:
                print("   ⚠️ Clé HuggingFace manquante (créez .env)")
        
        return True
    except Exception as e:
        print(f"   ✗ Erreur: {e}")
        return False


def main():
    print("\n" + "="*80)
    print(" "*20 + "TEST SYSTÈME LLM D'ANALYSE DE RISQUE")
    print("="*80)
    
    results = [
        ("Imports", test_imports()),
        ("Fallback Analysis", test_fallback()),
        ("Report Generation", test_report_generation()),
        ("API Configuration", test_api_config())
    ]
    
    print("\n" + "="*80)
    print("RÉSULTATS")
    print("="*80 + "\n")
    
    for name, success in results:
        status = "✓ PASS" if success else "✗ FAIL"
        print(f"{status:10} | {name}")
    
    total_pass = sum(1 for _, s in results if s)
    
    print("\n" + "-"*80)
    print(f"Total: {total_pass}/{len(results)} tests réussis")
    print("-"*80)
    
    if total_pass == len(results):
        print("\n🎉 Système prêt!")
        print("\nProchaines étapes:")
        print("1. Configurez votre clé API dans .env")
        print("2. Lancez: python main.py high")
        print("3. Consultez le rapport dans reports/")
    else:
        print("\n⚠️ Certains tests ont échoué")
        print("→ Installez les dépendances: pip install -r requirements.txt")
    
    print("\n" + "="*80 + "\n")


if __name__ == "__main__":
    main()
