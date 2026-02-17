"""
LLM Risk Analyzer - Support pour OpenAI et HuggingFace APIs gratuites
"""

import json
import time
import logging
from typing import Dict, List, Any, Optional
from datetime import datetime

from src.config import (
    LLM_PROVIDER, OPENAI_API_KEY, OPENAI_MODEL, OPENAI_MAX_TOKENS, OPENAI_TEMPERATURE,
    HUGGINGFACE_API_KEY, HUGGINGFACE_MODEL, HUGGINGFACE_MAX_TOKENS, HUGGINGFACE_TEMPERATURE,
    API_MAX_RETRIES, API_RETRY_DELAY, SYSTEM_PROMPT
)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class LLMRiskAnalyzer:
    """Analyseur de risque utilisant LLM gratuits"""
    
    def __init__(self, provider: Optional[str] = None, api_key: Optional[str] = None):
        self.provider = provider or LLM_PROVIDER
        
        if self.provider == "openai":
            self.api_key = api_key or OPENAI_API_KEY
            self.model = OPENAI_MODEL
            self.max_tokens = OPENAI_MAX_TOKENS
            self.temperature = OPENAI_TEMPERATURE
            self._init_openai()
        elif self.provider == "huggingface":
            self.api_key = api_key or HUGGINGFACE_API_KEY
            self.model = HUGGINGFACE_MODEL
            self.max_tokens = HUGGINGFACE_MAX_TOKENS
            self.temperature = HUGGINGFACE_TEMPERATURE
            self._init_huggingface()
        else:
            raise ValueError(f"Provider inconnu: {self.provider}")
        
        self.max_retries = API_MAX_RETRIES
        self.retry_delay = API_RETRY_DELAY
        
        logger.info(f"✓ LLM init: {self.provider} ({self.model})")
    
    def _init_openai(self):
        """Initialiser OpenAI"""
        try:
            from openai import OpenAI
            if not self.api_key:
                raise ValueError("OPENAI_API_KEY manquante dans .env")
            self.client = OpenAI(api_key=self.api_key)
        except ImportError:
            raise ImportError("pip install openai")
    
    def _init_huggingface(self):
        """Initialiser HuggingFace"""
        import requests
        if not self.api_key:
            raise ValueError("HUGGINGFACE_API_KEY manquante dans .env")
        self.hf_api_url = f"https://api-inference.huggingface.co/models/{self.model}"
        self.hf_headers = {"Authorization": f"Bearer {self.api_key}"}
    
    def analyze(self, client_data: Dict, risk_score: float, alerts: List[str], 
                anomalies: List[str], strengths: List[str]) -> Dict[str, Any]:
        """Analyser le profil avec LLM"""
        
        logger.info(f"Analyse: {client_data.get('client_id', 'UNKNOWN')}")
        
        prompt = self._create_prompt(client_data, risk_score, alerts, anomalies, strengths)
        response_text = self._call_llm(prompt)
        analysis = self._parse_response(response_text)
        
        analysis['metadata'] = {
            'generated_at': datetime.now().isoformat(),
            'provider': self.provider,
            'model': self.model,
            'client_id': client_data.get('client_id', 'UNKNOWN'),
            'risk_score': risk_score
        }
        
        logger.info("✓ Analyse terminée")
        return analysis
    
    def _create_prompt(self, client_data: Dict, risk_score: float, alerts: List, 
                      anomalies: List, strengths: List) -> str:
        """Créer le prompt"""
        
        risk_cat = "CRITIQUE" if risk_score >= 75 else "MOYEN" if risk_score >= 40 else "FAIBLE"
        
        prompt = f"""# ANALYSE DE RISQUE CLIENT

**Client:** {client_data.get('client_id', 'N/A')}
**Score:** {risk_score:.2f}% - {risk_cat}

### Profil
- Délai paiement: {client_data.get('avg_delay_days', 'N/A')} jours
- Instabilité: {client_data.get('payment_instability', 'N/A')}
- Utilisation crédit: {client_data.get('credit_utilization', client_data.get('taux_utilisation_credit', 'N/A'))}%
- Transactions/mois: {client_data.get('monthly_transaction_count', client_data.get('nb_transactions_mois', 'N/A'))}
- Modifications profil: {client_data.get('nb_modifs_profil', 0)}

### Alertes ({len(alerts)})
"""
        for i, alert in enumerate(alerts, 1):
            prompt += f"\n{i}. 🚨 {alert}"
        if not alerts:
            prompt += "\nAucune"
        
        prompt += f"\n\n### Anomalies ({len(anomalies)})"
        for i, anomaly in enumerate(anomalies, 1):
            prompt += f"\n{i}. ⚠️ {anomaly}"
        if not anomalies:
            prompt += "\nAucune"
        
        prompt += f"\n\n### Points Forts ({len(strengths)})"
        for i, strength in enumerate(strengths, 1):
            prompt += f"\n{i}. ✅ {strength}"
        if not strengths:
            prompt += "\nAucun"
        
        prompt += """

## INSTRUCTIONS

Analysez et générz JSON structuré.

**Règles:**
- Connectez les signaux (patterns, pas listes)
- Écriture narrative fluide
- Quantifiez avec les chiffres
- Ton professionnel

## RÉPONSE (JSON uniquement):

```json
{
  "synthese_executive": {
    "titre": "Titre percutant (max 80 car)",
    "resume_une_phrase": "Résumé 1 phrase",
    "evaluation_risque_narrative": "Paragraphe 4-6 phrases expliquant profil",
    "decision_recommandee": "APPROUVER | REJET | SURVEILLANCE_RENFORCEE | INVESTIGATION_APPROFONDIE",
    "niveau_urgence": "IMMEDIATE | HAUTE | MOYENNE | BASSE"
  },
  "analyse_detaillee": {
    "analyse_alertes": "Paragraphe 3-5 phrases",
    "analyse_comportementale": "Paragraphe 3-5 phrases",
    "red_flags_fraude": "Paragraphe 2-4 phrases",
    "elements_attenuants": "Paragraphe 2-3 phrases"
  },
  "recommandations": {
    "actions_immediates": ["Action 1", "Action 2"],
    "actions_court_terme": ["Action 1"],
    "conditions_reevaluation": ["Condition 1"]
  },
  "decision_finale": {
    "verdict": "Décision (1-2 phrases)",
    "justification": "Paragraphe 3-4 phrases",
    "niveau_confiance": "ELEVE | MOYEN | FAIBLE",
    "prochaines_etapes": "1 phrase"
  },
  "graphiques_suggeres": [
    {
      "type": "line_chart",
      "titre": "Titre",
      "description": "Description",
      "axe_x": "X",
      "axe_y": "Y",
      "utilite": "Pourquoi pertinent"
    }
  ]
}
```

RÉPONDEZ:
"""
        return prompt
    
    def _call_llm(self, prompt: str) -> str:
        """Appeler LLM avec retry"""
        
        for attempt in range(1, self.max_retries + 1):
            try:
                logger.info(f"Appel {self.provider} (#{attempt})")
                
                if self.provider == "openai":
                    response_text = self._call_openai(prompt)
                else:
                    response_text = self._call_huggingface(prompt)
                
                logger.info(f"✓ Réponse ({len(response_text)} car)")
                return response_text
            except Exception as e:
                logger.error(f"Erreur #{attempt}: {e}")
                if attempt < self.max_retries:
                    time.sleep(self.retry_delay * attempt)
                else:
                    raise  Exception(f"Échec après {self.max_retries} tentatives")
    
    def _call_openai(self, prompt: str) -> str:
        """OpenAI API"""
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": prompt}
            ],
            max_tokens=self.max_tokens,
            temperature=self.temperature
        )
        return response.choices[0].message.content
    
    def _call_huggingface(self, prompt: str) -> str:
        """HuggingFace API"""
        import requests
        
        full_prompt = f"{SYSTEM_PROMPT}\n\n{prompt}"
        
        payload = {
            "inputs": full_prompt,
            "parameters": {
                "max_new_tokens": self.max_tokens,
                "temperature": self.temperature,
                "return_full_text": False
            }
        }
        
        response = requests.post(self.hf_api_url, headers=self.hf_headers, json=payload, timeout=60)
        
        if response.status_code != 200:
            raise Exception(f"HF API error {response.status_code}:  {response.text}")
        
        result = response.json()
        
        if isinstance(result, list) and len(result) > 0:
            return result[0].get('generated_text', '')
        elif isinstance(result, dict):
            return result.get('generated_text', '')
        
        raise Exception(f"Format inattendu: {result}")
    
    def _parse_response(self, response_text: str) -> Dict[str, Any]:
        """Parser JSON"""
        try:
            cleaned = response_text.strip()
            
            if "```json" in cleaned:
                cleaned = cleaned.split("```json")[1].split("```")[0]
            elif "```" in cleaned:
                cleaned = cleaned.split("```")[1].split("```")[0]
            
            cleaned = cleaned.strip()
            analysis = json.loads(cleaned)
            
            required = ['synthese_executive', 'analyse_detaillee', 'recommandations', 'decision_finale']
            missing = [k for k in required if k not in analysis]
            
            if missing:
                raise ValueError(f"Clés manquantes: {missing}")
            
            logger.info("✓ JSON validé")
            return analysis
        except json.JSONDecodeError as e:
            logger.error(f"JSON invalide: {e}")
            logger.error(f"Réponse: {response_text[:500]}")
            raise ValueError(f"JSON invalide: {e}")
        except Exception as e:
            logger.error(f"Validation échouée: {e}")
            raise ValueError(f"Validation échouée: {e}")


def create_fallback_analysis(risk_score: float, alerts: List[str]) -> Dict[str, Any]:
    """Analyse basique si LLM indisponible"""
    
    if risk_score >= 75:
        cat, dec = "CRITIQUE", "REJET"
    elif risk_score >= 40:
        cat, dec = "MOYEN", "INVESTIGATION_APPROFONDIE"
    else:
        cat, dec = "FAIBLE", "APPROUVER"
    
    return {
        "synthese_executive": {
            "titre": f"Analyse Automatique - Risque {cat}",
            "resume_une_phrase": f"Score {risk_score:.1f}% avec {len(alerts)} alerte(s)",
            "evaluation_risque_narrative": f"Profil {cat.lower()} avec score {risk_score:.1f}%.",
            "decision_recommandee": dec,
            "niveau_urgence": "HAUTE" if risk_score >= 75 else "MOYENNE"
        },
        "analyse_detaillee": {
            "analyse_alertes": "Analyse LLM non disponible",
            "analyse_comportementale": "Analyse LLM non disponible",
            "red_flags_fraude": "Analyse LLM non disponible",
            "elements_attenuants": "Analyse LLM non disponible"
        },
        "recommandations": {
            "actions_immediates": ["Revue manuelle requise"],
            "actions_court_terme": ["Surveillance standard"],
            "conditions_reevaluation": ["Changement score significatif"]
        },
        "decision_finale": {
            "verdict": f"Décision auto: {dec}",
            "justification": "Basé sur score uniquement",
            "niveau_confiance": "FAIBLE",
            "prochaines_etapes": "Transférer à analyste"
        },
        "graphiques_suggeres": [],
        "metadata": {
            'generated_at': datetime.now().isoformat(),
            'provider': 'FALLBACK',
            'is_llm_analysis': False
        }
    }
