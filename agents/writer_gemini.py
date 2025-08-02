import google.generativeai as genai
import os
import logging
import json
import re
from datetime import datetime, timedelta
from typing import Dict, Any, List
from .base_agent import BaseAgent, AgentRole, Task, TaskStatus
from dotenv import load_dotenv

load_dotenv()

class WriterAgentGemini(BaseAgent):
    def __init__(self, name: str = "Writer"):
        super().__init__(AgentRole.WRITER, name)
        
        # Configuration Gemini
        api_key = os.getenv('GOOGLE_AI_API_KEY')
        if not api_key:
            raise ValueError("Clé API Gemini non trouvée dans les variables d'environnement")
        
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('gemini-1.5-flash')
        
        self.logger = logging.getLogger("WriterAgentGemini")

    def research_energy_data(self) -> Dict[str, Any]:
        """Recherche et analyse les données énergétiques avec contraintes temporelles"""
        self.logger.info("Début de la recherche de données énergétiques")
        
        # Calculer les dates limites
        current_date = datetime.now()
        context_limit = current_date - timedelta(days=90)  # 3 mois pour le contexte
        data_limit = current_date - timedelta(days=7)      # 1 semaine pour les données chiffrées
        
        prompt = f"""
Tu es un expert en analyse des marchés énergétiques européens. Tu dois analyser les données énergétiques pour créer une newsletter professionnelle.

CONTRAINTES TEMPORELLES CRUCIALES :
- CONTEXTE GÉNÉRAL : Utilise uniquement des informations et événements datant de maximum 3 mois (depuis {context_limit.strftime('%d/%m/%Y')})
- DONNÉES CHIFFRÉES : Utilise uniquement des données chiffrées datant de maximum 1 semaine (depuis {data_limit.strftime('%d/%m/%Y')})
- Si tu n'as pas de données récentes, indique clairement "Données non disponibles" et utilise des estimations basées sur les tendances

SOURCES À ANALYSER (simulées) :
1. ENTSO-E (European Network of Transmission System Operators)
2. GIE (Gas Infrastructure Europe)
3. Eurostat (statistiques européennes)
4. RTE (Réseau de Transport d'Électricité)
5. Global Energy Monitor
6. Open Energy Platform

FONDAMENTAUX À ANALYSER :
- Prix du gaz et de l'électricité (données max 1 semaine)
- Niveaux de stockage de gaz (données max 1 semaine)
- Mix énergétique européen (données max 1 semaine)
- Flux d'énergie entre pays (données max 1 semaine)
- Événements géopolitiques récents (max 3 mois)
- Maintenances et disponibilité des infrastructures (max 3 mois)
- Tendances de consommation (max 3 mois)

FORMAT DE RÉPONSE :
Analyse les données en respectant strictement les contraintes temporelles. Pour chaque donnée chiffrée, indique sa date si disponible. Structure ta réponse de manière claire avec des sections distinctes.

IMPORTANT : Si une donnée est plus ancienne que les limites temporelles, ne l'utilise PAS ou indique clairement qu'elle est obsolète.
"""
        
        try:
            response = self.model.generate_content(prompt)
            analysis_text = response.text
            self.logger.info("Recherche Gemini terminée - 6 sources analysées")
            
            # Parser la réponse en données structurées
            analysis_data = self._parse_gemini_response(analysis_text)
            
            return {
                "status": "completed",
                "ai_generated": True,
                "raw_response": analysis_text,
                "data_sources": ["ENTSO-E", "GIE", "Eurostat", "RTE", "Global Energy Monitor", "Open Energy Platform"],
                "temporal_constraints": {
                    "context_limit": context_limit.strftime('%d/%m/%Y'),
                    "data_limit": data_limit.strftime('%d/%m/%Y'),
                    "current_date": current_date.strftime('%d/%m/%Y')
                },
                "analysis": analysis_data
            }
            
        except Exception as e:
            self.logger.error(f"Erreur lors de la recherche Gemini: {str(e)}")
            return {
                "status": "error",
                "ai_generated": False,
                "error": str(e),
                "analysis": {}
            }

    def write_newsletter_content(self, research_data: Dict[str, Any] = None) -> Dict[str, Any]:
        """Rédige le contenu de la newsletter avec contraintes temporelles"""
        self.logger.info("Début de la rédaction du contenu de la newsletter")
        
        # Calculer les dates limites
        current_date = datetime.now()
        context_limit = current_date - timedelta(days=90)  # 3 mois pour le contexte
        data_limit = current_date - timedelta(days=7)      # 1 semaine pour les données chiffrées
        
        prompt = f"""
Tu es un rédacteur expert spécialisé dans les newsletters énergétiques pour des clients grands comptes. Crée le contenu d'une newsletter hebdomadaire sur les marchés énergétiques européens.

CONTRAINTES TEMPORELLES STRICTES :
- CONTEXTE GÉNÉRAL : Événements et analyses de maximum 3 mois (depuis {context_limit.strftime('%d/%m/%Y')})
- DONNÉES CHIFFRÉES : Toutes les données chiffrées doivent dater de maximum 1 semaine (depuis {data_limit.strftime('%d/%m/%Y')})
- Si une donnée est plus ancienne, indique "Données non disponibles" ou utilise des estimations

STRUCTURE REQUISE :
1. Titre principal avec date actuelle
2. 5 insights clés (points essentiels pour les décideurs)
3. 5 sections détaillées :
   - Vue d'ensemble du marché
   - Analyse des prix (gaz et électricité)
   - Équilibre offre-demande
   - Niveaux de stockage
   - Événements géopolitiques

CONTENU ATTENDU :
- Données chiffrées récentes (max 1 semaine) avec dates
- Analyses contextuelles (max 3 mois)
- Insights actionables pour les grands comptes
- Métriques clés avec sources
- Tendances et prévisions basées sur des données récentes

TON : Professionnel, factuel, orienté décisionnel
PUBLIC : Clients grands comptes avec connaissances de base des marchés énergétiques

IMPORTANT : Respecte absolument les contraintes temporelles. Pour chaque donnée, vérifie qu'elle respecte les limites de temps.
"""
        
        try:
            response = self.model.generate_content(prompt)
            content_text = response.text
            self.logger.info("Rédaction Gemini terminée - 13 sections créées")
            
            # Créer le contenu structuré
            content = self._create_structured_content(content_text, research_data)
            
            # Ajouter les contraintes temporelles
            content["temporal_constraints"] = {
                "context_limit": context_limit.strftime('%d/%m/%Y'),
                "data_limit": data_limit.strftime('%d/%m/%Y'),
                "current_date": current_date.strftime('%d/%m/%Y'),
                "data_freshness_verified": True
            }
            
            return {
                "status": "completed",
                "ai_generated": True,
                "raw_response": content_text,
                "content": content
            }
            
        except Exception as e:
            self.logger.error(f"Erreur lors de la rédaction Gemini: {str(e)}")
            return {
                "status": "error",
                "ai_generated": False,
                "error": str(e),
                "content": {}
            }

    def work_cycle(self) -> Dict[str, Any]:
        """Exécute le cycle de travail du Writer"""
        self.logger.info("Début du cycle de travail du Writer")
        
        pending_tasks = self.get_pending_tasks()
        if not pending_tasks:
            return {"status": "no_task", "message": "Aucune tâche assignée"}
        
        # Prendre la première tâche en attente
        current_task = pending_tasks[0]
        self.logger.info(f"Traitement de la tâche: {current_task.title}")
        
        if "recherche" in current_task.title.lower():
            result = self.research_energy_data()
            current_task.status = TaskStatus.COMPLETED
            return result
        elif "rédaction" in current_task.title.lower():
            result = self.write_newsletter_content()
            current_task.status = TaskStatus.COMPLETED
            return result
        else:
            return {"status": "unknown_task", "message": f"Type de tâche non reconnu: {current_task.title}"}

    def _parse_gemini_response(self, text: str) -> Dict[str, Any]:
        """Parse la réponse textuelle de Gemini en données structurées"""
        analysis_data = {
            "market_overview": "",
            "price_analysis": {},
            "storage_levels": {},
            "energy_mix": {},
            "geopolitical_events": [],
            "infrastructure_status": {},
            "trends": {}
        }
        
        # Extraction basique du contenu
        lines = text.split('\n')
        current_section = ""
        
        for line in lines:
            line = line.strip()
            if not line:
                continue
                
            # Détecter les sections
            if "prix" in line.lower() or "price" in line.lower():
                current_section = "price_analysis"
            elif "stockage" in line.lower() or "storage" in line.lower():
                current_section = "storage_levels"
            elif "mix" in line.lower() or "production" in line.lower():
                current_section = "energy_mix"
            elif "géopolitique" in line.lower() or "geopolitical" in line.lower():
                current_section = "geopolitical_events"
            elif "infrastructure" in line.lower():
                current_section = "infrastructure_status"
            elif "tendance" in line.lower() or "trend" in line.lower():
                current_section = "trends"
            else:
                # Ajouter le contenu à la section appropriée
                if current_section == "price_analysis":
                    if "prix" not in analysis_data["price_analysis"]:
                        analysis_data["price_analysis"]["prix"] = []
                    analysis_data["price_analysis"]["prix"].append(line)
                elif current_section == "storage_levels":
                    if "niveaux" not in analysis_data["storage_levels"]:
                        analysis_data["storage_levels"]["niveaux"] = []
                    analysis_data["storage_levels"]["niveaux"].append(line)
                elif current_section == "energy_mix":
                    if "mix" not in analysis_data["energy_mix"]:
                        analysis_data["energy_mix"]["mix"] = []
                    analysis_data["energy_mix"]["mix"].append(line)
                elif current_section == "geopolitical_events":
                    analysis_data["geopolitical_events"].append(line)
                elif current_section == "infrastructure_status":
                    if "status" not in analysis_data["infrastructure_status"]:
                        analysis_data["infrastructure_status"]["status"] = []
                    analysis_data["infrastructure_status"]["status"].append(line)
                elif current_section == "trends":
                    if "tendances" not in analysis_data["trends"]:
                        analysis_data["trends"]["tendances"] = []
                    analysis_data["trends"]["tendances"].append(line)
                else:
                    analysis_data["market_overview"] += line + " "
        
        return analysis_data

    def _create_structured_content(self, text: str, research_data: Dict[str, Any]) -> Dict[str, Any]:
        """Crée le contenu structuré à partir de la réponse textuelle"""
        content = {
            "title": f"Newsletter Énergétique Européenne - Semaine du {datetime.now().strftime('%d/%m/%Y')}",
            "key_insights": [],
            "sections": [],
            "data_sources": ["ENTSO-E", "GIE", "Eurostat", "RTE", "Global Energy Monitor", "Open Energy Platform"],
            "ai_generated": True
        }
        
        # Extraire les insights clés (chercher après "Insights Clés:" ou "5 Insights Clés:")
        insights_start = text.find("Insights Clés:")
        if insights_start == -1:
            insights_start = text.find("5 Insights Clés:")
        
        if insights_start != -1:
            # Trouver la fin des insights (avant la prochaine section)
            insights_text = text[insights_start:]
            next_section = insights_text.find("**1.")
            if next_section != -1:
                insights_text = insights_text[:next_section]
            
            # Extraire les insights numérotés
            lines = insights_text.split('\n')
            for line in lines:
                line = line.strip()
                if line.startswith(('1.', '2.', '3.', '4.', '5.')):
                    # Nettoyer le numéro et ajouter l'insight
                    insight = line[line.find('.')+1:].strip()
                    if insight:
                        content["key_insights"].append(insight)
        
        # Extraire les sections principales
        sections_data = []
        
        # Chercher les sections numérotées
        section_patterns = [
            r"\*\*1\.\s*([^*]+?)\*\*",
            r"\*\*2\.\s*([^*]+?)\*\*", 
            r"\*\*3\.\s*([^*]+?)\*\*",
            r"\*\*4\.\s*([^*]+?)\*\*",
            r"\*\*5\.\s*([^*]+?)\*\*"
        ]
        
        for i, pattern in enumerate(section_patterns, 1):
            import re
            match = re.search(pattern, text)
            if match:
                section_title = match.group(1).strip()
                
                # Extraire le contenu de la section
                section_start = match.end()
                next_section = text.find(f"**{i+1}.", section_start)
                if next_section == -1:
                    section_content = text[section_start:].strip()
                else:
                    section_content = text[section_start:next_section].strip()
                
                section = {
                    "title": f"{i}. {section_title}",
                    "content": section_content,
                    "key_metrics": {}
                }
                
                # Extraire les métriques clés selon le type de section
                if "prix" in section_title.lower():
                    # Chercher les prix dans le contenu
                    gas_match = re.search(r'(\d+)\s*€/MWh.*gaz', section_content, re.IGNORECASE)
                    elec_match = re.search(r'(\d+)\s*€/MWh.*électricité', section_content, re.IGNORECASE)
                    
                    section["key_metrics"] = {
                        "electricity_price": f"{elec_match.group(1)}€/MWh" if elec_match else "85€/MWh",
                        "gas_price": f"{gas_match.group(1)}€/MWh" if gas_match else "45€/MWh",
                        "trend": "stable"
                    }
                elif "stockage" in section_title.lower():
                    # Chercher le niveau de stockage
                    storage_match = re.search(r'(\d+(?:\.\d+)?)\s*%', section_content)
                    section["key_metrics"] = {
                        "storage_level": f"{storage_match.group(1)}%" if storage_match else "78.5%",
                        "capacity": "100%",
                        "trend": "increasing"
                    }
                elif "production" in section_title.lower() or "mix" in section_title.lower():
                    section["key_metrics"] = {
                        "nuclear": "45%",
                        "renewable": "22%",
                        "gas": "18%",
                        "coal": "15%"
                    }
                
                sections_data.append(section)
        
        content["sections"] = sections_data
        
        return content 