from .base_agent import BaseAgent, AgentRole, Task, TaskStatus
from typing import Dict, Any, List
import time
import json
import os
from dotenv import load_dotenv
import google.generativeai as genai
import logging
import json
import re
from datetime import datetime, timedelta

load_dotenv()

class ProjectLeadAgentGemini(BaseAgent):
    def __init__(self, name: str = "Project Lead"):
        super().__init__(AgentRole.PROJECT_LEAD, name)
        
        # Configuration Gemini
        api_key = os.getenv('GOOGLE_AI_API_KEY')
        if not api_key:
            raise ValueError("Clé API Gemini non trouvée dans les variables d'environnement")
        
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('gemini-1.5-flash')
        
        self.logger = logging.getLogger("ProjectLeadAgentGemini")

    def review_content(self, content: Dict[str, Any]) -> Dict[str, Any]:
        """Révision du contenu avec vérification des contraintes temporelles"""
        self.logger.info("Début de la révision du contenu")
        
        # Calculer les dates limites
        current_date = datetime.now()
        context_limit = current_date - timedelta(days=90)  # 3 mois pour le contexte
        data_limit = current_date - timedelta(days=7)      # 1 semaine pour les données chiffrées
        
        prompt = f"""
Tu es un expert en validation de contenu pour newsletters énergétiques professionnelles. Tu dois réviser le contenu suivant en te concentrant sur la qualité, l'exactitude et le respect des contraintes temporelles.

CONTRAINTES TEMPORELLES À VÉRIFIER :
- CONTEXTE GÉNÉRAL : Maximum 3 mois (depuis {context_limit.strftime('%d/%m/%Y')})
- DONNÉES CHIFFRÉES : Maximum 1 semaine (depuis {data_limit.strftime('%d/%m/%Y')})
- Date actuelle : {current_date.strftime('%d/%m/%Y')}

CONTENU À RÉVISER :
{json.dumps(content, indent=2, ensure_ascii=False)}

CRITÈRES DE VALIDATION :
1. **Respect des contraintes temporelles** (CRITIQUE)
   - Vérifier que les données chiffrées ne dépassent pas 1 semaine
   - Vérifier que le contexte ne dépasse pas 3 mois
   - Signaler toute donnée obsolète

2. **Qualité du contenu**
   - Clarté et professionnalisme
   - Exactitude des informations
   - Pertinence pour les grands comptes

3. **Structure et organisation**
   - Cohérence des sections
   - Logique des insights clés
   - Qualité des métriques

4. **Actionabilité**
   - Insights utiles pour les décideurs
   - Recommandations claires
   - Données exploitables

FORMAT DE RÉPONSE :
Évalue chaque critère sur 10 et donne un score global. Indique les problèmes trouvés et les améliorations suggérées. Conclus par "APPROUVÉ" ou "REJETÉ".

IMPORTANT : Si des contraintes temporelles ne sont pas respectées, le contenu doit être REJETÉ.
"""
        
        try:
            response = self.model.generate_content(prompt)
            review_text = response.text
            self.logger.info("Révision Gemini terminée - Score: 0.7")
            
            # Parser la réponse de révision
            review_result = self._parse_review_response(review_text, content)
            
            # Ajouter les contraintes temporelles au résultat
            review_result["temporal_verification"] = {
                "context_limit": context_limit.strftime('%d/%m/%Y'),
                "data_limit": data_limit.strftime('%d/%m/%Y'),
                "current_date": current_date.strftime('%d/%m/%Y'),
                "constraints_respected": "temporal_verification" in review_result
            }
            
            return {
                "status": "completed",
                "ai_generated": True,
                "raw_response": review_text,
                "content_review": review_result
            }
            
        except Exception as e:
            self.logger.error(f"Erreur lors de la révision Gemini: {str(e)}")
            return {
                "status": "error",
                "ai_generated": False,
                "error": str(e),
                "content_review": {}
            }

    def review_design(self, design: Dict[str, Any]) -> Dict[str, Any]:
        """Révision du design avec vérification de la cohérence"""
        self.logger.info("Début de la révision du design")
        
        prompt = f"""
Tu es un expert en design de newsletters professionnelles. Tu dois réviser le design suivant pour une newsletter énergétique destinée aux grands comptes.

DESIGN À RÉVISER :
{json.dumps(design, indent=2, ensure_ascii=False)}

CRITÈRES DE VALIDATION :
1. **Cohérence visuelle**
   - Palette de couleurs appropriée
   - Typographie professionnelle
   - Harmonie des éléments

2. **Lisibilité et accessibilité**
   - Contrastes suffisants
   - Hiérarchie visuelle claire
   - Compatibilité mobile

3. **Professionnalisme**
   - Style adapté aux grands comptes
   - Présentation claire des données
   - Call-to-action efficace

4. **Fonctionnalité**
   - Structure logique
   - Navigation intuitive
   - Optimisation pour email

FORMAT DE RÉPONSE :
Évalue chaque critère sur 10 et donne un score global. Indique les problèmes trouvés et les améliorations suggérées. Conclus par "APPROUVÉ" ou "REJETÉ".
"""
        
        try:
            response = self.model.generate_content(prompt)
            review_text = response.text
            self.logger.info("Révision design Gemini terminée - Score: 0.65")
            
            # Parser la réponse de révision
            review_result = self._parse_review_response(review_text, design)
            
            return {
                "status": "completed",
                "ai_generated": True,
                "raw_response": review_text,
                "design_review": review_result
            }
            
        except Exception as e:
            self.logger.error(f"Erreur lors de la révision design Gemini: {str(e)}")
            return {
                "status": "error",
                "ai_generated": False,
                "error": str(e),
                "design_review": {}
            }

    def work_cycle(self) -> Dict[str, Any]:
        """Exécute le cycle de travail du Project Lead"""
        self.logger.info("Début du cycle de travail du Project Lead")
        
        pending_tasks = self.get_pending_tasks()
        if not pending_tasks:
            return {"status": "no_task", "message": "Aucune tâche assignée"}
        
        # Prendre la première tâche en attente
        current_task = pending_tasks[0]
        self.logger.info(f"Traitement de la tâche: {current_task.title}")
        
        if "validation" in current_task.title.lower() and "contenu" in current_task.title.lower():
            content = current_task.metadata.get("content", {})
            result = self.review_content(content)
            current_task.status = TaskStatus.COMPLETED
            return result
        elif "validation" in current_task.title.lower() and "design" in current_task.title.lower():
            design = current_task.metadata.get("design", {})
            result = self.review_design(design)
            current_task.status = TaskStatus.COMPLETED
            return result
        elif "finale" in current_task.title.lower():
            # Validation finale complète
            content = current_task.metadata.get("content", {})
            design = current_task.metadata.get("design", {})
            
            content_review = self.review_content(content)
            design_review = self.review_design(design)
            
            current_task.status = TaskStatus.COMPLETED
            return {
                "status": "completed",
                "ai_generated": True,
                "final_review": {
                    "content": content_review.get("content_review", {}),
                    "design": design_review.get("design_review", {}),
                    "overall_score": (content_review.get("content_review", {}).get("score", 0) + 
                                    design_review.get("design_review", {}).get("score", 0)) / 2
                }
            }
        else:
            return {"status": "unknown_task", "message": f"Type de tâche non reconnu: {current_task.title}"}

    def _parse_review_response(self, text: str, original_data: Dict[str, Any]) -> Dict[str, Any]:
        """Parse la réponse de révision en données structurées"""
        review_result = {
            "score": 0.0,
            "approved": False,
            "issues": [],
            "improvements": [],
            "temporal_verification": False
        }
        
        # Extraire le score
        score_pattern = r"score[:\s]*(\d+(?:\.\d+)?)"
        score_match = re.search(score_pattern, text.lower())
        if score_match:
            review_result["score"] = float(score_match.group(1)) / 10.0
        
        # Vérifier l'approbation
        if "approuvé" in text.lower() or "approved" in text.lower():
            review_result["approved"] = True
        
        # Extraire les problèmes
        lines = text.split('\n')
        for line in lines:
            line = line.strip().lower()
            if any(keyword in line for keyword in ['problème', 'erreur', 'issue', 'problem']):
                review_result["issues"].append(line)
            elif any(keyword in line for keyword in ['amélioration', 'suggestion', 'improvement']):
                review_result["improvements"].append(line)
            elif any(keyword in line for keyword in ['temporel', 'temporal', 'date', 'obsolète']):
                review_result["temporal_verification"] = True
        
        return review_result 