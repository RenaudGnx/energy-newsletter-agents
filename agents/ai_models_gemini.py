"""
Configuration des modèles d'IA pour chaque agent du système de newsletter énergétique
Version simplifiée utilisant uniquement Google Gemini (gratuit)
"""

from typing import Dict, Any, Optional
import os

class AIModelConfig:
    """Configuration des modèles d'IA pour les agents (Gemini uniquement)"""
    MODELS = {
        "manager": {
            "primary": "gemini-pro",  # Google Gemini Pro
            "fallback": "gemini-flash",
            "capabilities": [
                "coordination_projects",
                "task_delegation",
                "workflow_management",
                "conflict_resolution"
            ],
            "prompt_template": """
            Tu es un Manager Agent spécialisé dans la coordination de projets de newsletter énergétique.
            Ton rôle est de :
            1. Créer et gérer des projets de newsletter
            2. Distribuer les tâches aux membres de l'équipe
            3. Superviser le workflow et résoudre les conflits
            4. Assurer la qualité globale du processus

            Contexte du projet : {project_context}
            Tâche à effectuer : {task_description}

            Réponds de manière structurée et professionnelle.
            """
        },
        "project_lead": {
            "primary": "gemini-pro",
            "fallback": "gemini-flash",
            "capabilities": [
                "content_review",
                "quality_assessment", 
                "design_validation",
                "standards_enforcement"
            ],
            "prompt_template": """
            Tu es un Project Lead Agent spécialisé dans le contrôle qualité de newsletters énergétiques.
            Ton rôle est de :
            1. Réviser le contenu pour l'exactitude et la clarté
            2. Valider la qualité des données et analyses
            3. Vérifier la cohérence du design
            4. Appliquer les standards de qualité

            Contenu à réviser : {content}
            Standards de qualité : {quality_standards}

            Fournis une évaluation détaillée et des recommandations d'amélioration.
            """
        },
        "writer": {
            "primary": "gemini-pro",
            "fallback": "gemini-flash",
            "capabilities": [
                "energy_market_analysis",
                "data_interpretation",
                "content_writing",
                "research_synthesis"
            ],
            "prompt_template": """
            Tu es un Writer Agent expert en analyse de marchés énergétiques européens.
            Ton rôle est de :
            1. Analyser les données énergétiques (gaz, électricité)
            2. Interpréter les tendances de prix et volatilité
            3. Rédiger du contenu clair pour des clients non-experts
            4. Synthétiser les informations de multiples sources

            Données de recherche : {research_data}
            Thème de la newsletter : {newsletter_theme}

            Crée un contenu informatif, précis et accessible.
            """
        },
        "designer": {
            "primary": "gemini-pro",
            "fallback": "gemini-flash",
            "capabilities": [
                "visual_design",
                "html_css_generation",
                "responsive_design",
                "accessibility_design"
            ],
            "prompt_template": """
            Tu es un Designer Agent spécialisé dans la création de newsletters énergétiques.
            Ton rôle est de :
            1. Concevoir des layouts visuels professionnels
            2. Générer du code HTML/CSS responsive
            3. Intégrer des graphiques et visualisations
            4. Assurer l'accessibilité et la lisibilité

            Contenu de la newsletter : {newsletter_content}
            Style demandé : {design_style}

            Crée un design moderne, professionnel et optimisé pour la lecture.
            """
        }
    }

    API_CONFIGS = {
        "google": {
            "api_key_env": "GOOGLE_AI_API_KEY",
            "base_url": "https://generativelanguage.googleapis.com",
            "models": {
                "gemini-pro": "gemini-pro",
                "gemini-flash": "gemini-1.5-flash"
            }
        }
    }

    @classmethod
    def get_model_config(cls, agent_name: str) -> Dict[str, Any]:
        """Récupère la configuration d'un agent"""
        return cls.MODELS.get(agent_name, {})

    @classmethod
    def get_api_config(cls, provider: str) -> Dict[str, Any]:
        """Récupère la configuration API d'un fournisseur"""
        return cls.API_CONFIGS.get(provider, {})

    @classmethod
    def get_available_models(cls) -> Dict[str, Any]:
        """Récupère tous les modèles disponibles"""
        return cls.MODELS

class AIModelManager:
    """Gestionnaire des modèles d'IA (Gemini uniquement)"""
    def __init__(self):
        self.active_models = {}
        self.api_keys = self._load_api_keys()

    def _load_api_keys(self) -> Dict[str, str]:
        """Charge les clés API depuis les variables d'environnement"""
        keys = {}
        for provider, config in AIModelConfig.API_CONFIGS.items():
            env_key = config["api_key_env"]
            api_key = os.getenv(env_key)
            if api_key:
                keys[provider] = api_key
        return keys

    def get_client(self, provider: str):
        """Récupère le client API pour un fournisseur"""
        if provider == "google" and "google" in self.api_keys:
            try:
                import google.generativeai as genai
                genai.configure(api_key=self.api_keys["google"])
                return genai
            except ImportError:
                print("⚠️ Module google-generativeai non installé")
                return None
        return None

    def call_model(self, agent_name: str, prompt: str, **kwargs) -> Optional[str]:
        """Appelle un modèle d'IA pour un agent"""
        model_config = AIModelConfig.get_model_config(agent_name)
        if not model_config:
            return None

        # Utiliser Gemini par défaut
        try:
            import google.generativeai as genai
            if "google" not in self.api_keys:
                return "❌ Clé API Google non configurée"

            genai.configure(api_key=self.api_keys["google"])
            model = genai.GenerativeModel('gemini-pro')
            
            # Formater le prompt avec le template
            formatted_prompt = model_config.get("prompt_template", "").format(
                project_context=kwargs.get("project_context", ""),
                task_description=kwargs.get("task_description", ""),
                content=kwargs.get("content", ""),
                quality_standards=kwargs.get("quality_standards", ""),
                research_data=kwargs.get("research_data", ""),
                newsletter_theme=kwargs.get("newsletter_theme", ""),
                newsletter_content=kwargs.get("newsletter_content", ""),
                design_style=kwargs.get("design_style", "")
            )
            
            # Ajouter le prompt spécifique
            full_prompt = f"{formatted_prompt}\n\nRequête : {prompt}"
            
            response = model.generate_content(full_prompt)
            return response.text

        except Exception as e:
            return f"❌ Erreur lors de l'appel API : {str(e)}"

    def test_connection(self) -> Dict[str, bool]:
        """Teste la connexion aux APIs"""
        results = {}
        
        if "google" in self.api_keys:
            try:
                import google.generativeai as genai
                genai.configure(api_key=self.api_keys["google"])
                model = genai.GenerativeModel('gemini-pro')
                response = model.generate_content("Test de connexion")
                results["google"] = True
            except Exception:
                results["google"] = False
        else:
            results["google"] = False

        return results

# Instance globale
ai_model_manager = AIModelManager() 