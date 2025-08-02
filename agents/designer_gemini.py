from .base_agent import BaseAgent, AgentRole, Task, TaskStatus
from typing import Dict, Any, List
import time
import json
import os
from dotenv import load_dotenv
import google.generativeai as genai

class DesignerAgentGemini(BaseAgent):
    def __init__(self, name: str = "Designer"):
        super().__init__(AgentRole.DESIGNER, name)
        
        # Charger la clé Gemini
        load_dotenv()
        api_key = os.getenv('GOOGLE_AI_API_KEY')
        if api_key:
            genai.configure(api_key=api_key)
            self.model = genai.GenerativeModel('gemini-1.5-flash')
            self.logger.info("✅ Modèle Gemini configuré pour Designer")
        else:
            self.model = None
            self.logger.error("❌ Clé API Gemini non trouvée")
        
        self.templates: Dict[str, Dict[str, Any]] = {
            "modern_professional": {
                "colors": {"primary": "#1a73e8", "secondary": "#34a853", "accent": "#ea4335"},
                "fonts": {"heading": "Roboto", "body": "Open Sans"},
                "layout": "responsive_grid"
            },
            "simple_clean": {
                "colors": {"primary": "#2c3e50", "secondary": "#3498db", "accent": "#e74c3c"},
                "fonts": {"heading": "Montserrat", "body": "Lato"},
                "layout": "single_column"
            }
        }
        self.color_palettes: Dict[str, List[str]] = {
            "energy_blue": ["#1a73e8", "#4285f4", "#5f9ea0", "#87ceeb"],
            "nature_green": ["#34a853", "#4caf50", "#8bc34a", "#cddc39"],
            "warm_orange": ["#ff9800", "#ff5722", "#ff7043", "#ffab91"]
        }

    def create_newsletter_design(self, content: Dict[str, Any], template_name: str = "modern_professional") -> Dict[str, Any]:
        """Crée le design de la newsletter avec Gemini"""
        self.logger.info("Début de la création du design de la newsletter")
        
        if not self.model:
            self.logger.error("Modèle Gemini non disponible")
            return self._fallback_design(content, template_name)
        
        # Créer un prompt détaillé pour le design
        prompt = f"""
        Tu es un designer UX/UI expert spécialisé dans les newsletters professionnelles pour des clients grands comptes.
        
        Crée un design moderne et professionnel pour cette newsletter énergétique :
        
        CONTENU DE LA NEWSLETTER :
        {json.dumps(content, indent=2, ensure_ascii=False)}
        
        TEMPLATE DE BASE : {template_name}
        
        Crée un design détaillé incluant :
        1. Structure et layout (header, sections, footer)
        2. Palette de couleurs professionnelle
        3. Typographie et hiérarchie visuelle
        4. Espacement et mise en page
        5. Éléments visuels (icônes, graphiques, CTA)
        6. Responsive design
        7. Accessibilité
        
        Fournis une description ultra-détaillée du design en français, incluant tous les détails techniques nécessaires pour un développeur HTML.
        """
        
        try:
            response = self.model.generate_content(prompt)
            design_description = response.text
            
            # Créer un design structuré à partir de la description
            design = self._create_structured_design(design_description, content, template_name)
            design["ai_generated"] = True
            design["raw_description"] = design_description
            
            self.logger.info(f"Design Gemini créé avec {len(design.get('sections', []))} sections")
            return design
            
        except Exception as e:
            self.logger.warning(f"Erreur Gemini, utilisation du fallback : {str(e)}")
            return self._fallback_design(content, template_name)

    def generate_html_prompt(self, content: Dict[str, Any], design: Dict[str, Any]) -> str:
        """Génère le prompt ultra-détaillé pour le développeur HTML avec Gemini"""
        self.logger.info("Génération du prompt HTML ultra-détaillé")
        
        if not self.model:
            self.logger.error("Modèle Gemini non disponible")
            return self._fallback_html_prompt(content, design)
        
        # Créer un prompt ultra-détaillé pour le développeur HTML
        prompt = f"""
        Tu es un expert en développement HTML/CSS spécialisé dans les newsletters professionnelles.
        
        Crée un prompt ultra-détaillé pour un développeur HTML qui va implémenter cette newsletter :
        
        CONTENU DE LA NEWSLETTER :
        {json.dumps(content, indent=2, ensure_ascii=False)}
        
        DESIGN DÉTAILLÉ :
        {design.get('raw_description', json.dumps(design, indent=2, ensure_ascii=False))}
        
        Génère un prompt ultra-détaillé incluant :
        1. Structure HTML complète (DOCTYPE, head, body)
        2. CSS détaillé avec toutes les propriétés
        3. Responsive design (mobile, tablet, desktop)
        4. Accessibilité (ARIA, contrastes, navigation)
        5. Optimisation email (compatibilité clients)
        6. Intégration des graphiques et images
        7. Call-to-action et boutons
        8. Footer et informations légales
        
        Le prompt doit être si détaillé qu'un développeur puisse l'implémenter sans questions supplémentaires.
        Inclus tous les codes HTML et CSS nécessaires.
        """
        
        try:
            response = self.model.generate_content(prompt)
            html_prompt = response.text
            
            # Ajouter des métadonnées au prompt
            enhanced_prompt = f"""
PROMPT ULTRA-DÉTAILLÉ POUR DÉVELOPPEUR HTML - NEWSLETTER ÉNERGÉTIQUE EUROPÉENNE

OBJECTIF PRINCIPAL :
Créer une newsletter HTML responsive et professionnelle pour les clients de Save (grands comptes) 
spécialisée dans l'analyse des fondamentaux du marché énergétique européen (gaz et électricité).

CONTEXTE ET AUDIENCE :
- Public cible : Clients grands comptes de Save avec connaissances de base des marchés énergétiques
- Fréquence : Newsletter hebdomadaire
- Objectif : Fournir une analyse claire et actionable des fondamentaux impactant la volatilité des prix
- Contrainte : Une seule interaction avec le manager, puis autonomie complète des agents

FONDAMENTAUX À COUVRIR :
1. Offre et demande énergétique
2. Moyens de production en activité
3. Niveaux de stockage
4. Flux entre pays européens
5. Maintenances sur les moyens de production
6. Événements géopolitiques impactant les prix

{html_prompt}

GÉNÉRÉ PAR L'IA GEMINI - {time.strftime("%d/%m/%Y %H:%M:%S")}
"""
            
            self.logger.info("Prompt HTML ultra-détaillé généré avec succès")
            return enhanced_prompt
            
        except Exception as e:
            self.logger.warning(f"Erreur Gemini, utilisation du fallback : {str(e)}")
            return self._fallback_html_prompt(content, design)

    def _create_structured_design(self, description: str, content: Dict[str, Any], template_name: str) -> Dict[str, Any]:
        """Crée un design structuré à partir de la description de Gemini"""
        
        # Extraire les informations de design du texte
        design = {
            "template": template_name,
            "color_scheme": self.templates[template_name]["colors"],
            "typography": self.templates[template_name]["fonts"],
            "layout": self.templates[template_name]["layout"],
            "sections": [],
            "description": description
        }
        
        # Créer des sections basées sur le contenu
        if content.get("sections"):
            for section in content["sections"]:
                design["sections"].append({
                    "title": section.get("title", ""),
                    "layout": "standard",
                    "typography": self.templates[template_name]["fonts"],
                    "colors": self.templates[template_name]["colors"],
                    "has_metrics": bool(section.get("key_metrics")),
                    "has_graph": False  # À déterminer plus tard
                })
        
        return design

    def work_cycle(self) -> Dict[str, Any]:
        """Exécute le cycle de travail du Designer"""
        self.logger.info("Début du cycle de travail du Designer")
        
        pending_tasks = self.get_pending_tasks()
        if not pending_tasks:
            return {"status": "no_task", "message": "Aucune tâche assignée"}
        
        # Prendre la première tâche en attente
        current_task = pending_tasks[0]
        self.logger.info(f"Traitement de la tâche: {current_task.title}")
        
        if "design" in current_task.title.lower():
            # Récupérer le contenu depuis les métadonnées de la tâche
            content = current_task.metadata.get("content", {}) if current_task.metadata else {}
            
            if not content:
                self.logger.warning("Aucun contenu disponible pour la création du design")
                result = self._fallback_design({}, "modern_professional")
            else:
                result = self.create_newsletter_design(content)
            
            current_task.status = TaskStatus.COMPLETED
            return {
                "status": "completed",
                "ai_generated": result.get("ai_generated", False),
                "results": {"design": result}
            }
        else:
            return {"status": "unknown_task", "message": f"Type de tâche non reconnu: {current_task.title}"}

    def _fallback_design(self, content: Dict[str, Any], template_name: str) -> Dict[str, Any]:
        """Fallback si Gemini n'est pas disponible"""
        self.logger.info("Utilisation du mode fallback pour le design")
        
        design = {
            "template": template_name,
            "color_scheme": self.templates[template_name]["colors"],
            "typography": self.templates[template_name]["fonts"],
            "layout": self.templates[template_name]["layout"],
            "sections": [],
            "ai_generated": False
        }
        
        # Créer des sections basées sur le contenu
        if content.get("sections"):
            for section in content["sections"]:
                design["sections"].append({
                    "title": section.get("title", ""),
                    "layout": "standard",
                    "typography": self.templates[template_name]["fonts"],
                    "colors": self.templates[template_name]["colors"],
                    "has_metrics": bool(section.get("key_metrics")),
                    "has_graph": False
                })
        
        return design

    def _fallback_html_prompt(self, content: Dict[str, Any], design: Dict[str, Any]) -> str:
        """Fallback si Gemini n'est pas disponible"""
        self.logger.info("Utilisation du mode fallback pour le prompt HTML")
        
        return f"""
PROMPT ULTRA-DÉTAILLÉ POUR DÉVELOPPEUR HTML - NEWSLETTER ÉNERGÉTIQUE EUROPÉENNE

OBJECTIF PRINCIPAL :
Créer une newsletter HTML responsive et professionnelle pour les clients de Save (grands comptes).

CONTENU :
{json.dumps(content, indent=2, ensure_ascii=False)}

DESIGN :
{json.dumps(design, indent=2, ensure_ascii=False)}

STRUCTURE HTML REQUISE :
- DOCTYPE HTML5
- Meta tags pour responsive et charset
- CSS inline pour compatibilité email
- Structure header/content/footer
- Responsive design mobile-first

GÉNÉRÉ EN MODE FALLBACK - {time.strftime("%d/%m/%Y %H:%M:%S")}
""" 