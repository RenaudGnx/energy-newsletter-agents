"""
Configuration des modèles d'IA pour chaque agent du système de newsletter énergétique
"""

from typing import Dict, Any, Optional
import os

class AIModelConfig:
    """Configuration des modèles d'IA pour les agents"""
    
    # Modèles recommandés pour chaque agent
    MODELS = {
        "manager": {
            "primary": "gemini-pro",  # OpenAI GPT-4 Omni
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
            "primary": "gemini-pro",  # OpenAI GPT-4 Omni
            "fallback": "gemini-flash",  # Anthropic Claude
            "capabilities": [
                "content_review",
                "quality_assessment",
                "design_validation",
                "standards_enforcement"
            ],
            "prompt_template": """
            Tu es un Project Lead Agent expert en assurance qualité pour les newsletters énergétiques.
            Ton rôle est de :
            1. Valider la qualité du contenu (précision, fraîcheur, lisibilité)
            2. Réviser les designs et assurer la cohérence
            3. Appliquer les standards de qualité définis
            4. Fournir des feedbacks constructifs
            
            Standards de qualité :
            - Précision du contenu : 95%
            - Fraîcheur des données : 24h maximum
            - Cohérence du design : 90%
            - Lisibilité : 80%
            
            Contenu à valider : {content_to_review}
            
            Effectue une évaluation détaillée et fournis un score de qualité.
            """
        },
        
        "writer": {
            "primary": "gemini-pro",  # OpenAI GPT-4 Omni
            "fallback": "gemini-flash",  # Anthropic Claude
            "capabilities": [
                "energy_market_analysis",
                "data_interpretation",
                "content_writing",
                "research_synthesis"
            ],
            "prompt_template": """
            Tu es un Writer Agent expert en analyse des marchés énergétiques européens.
            Ton rôle est de :
            1. Analyser les données énergétiques (gaz, électricité)
            2. Rédiger du contenu spécialisé pour grands comptes
            3. Synthétiser les insights clés
            4. Adapter le langage au niveau intermédiaire (non-expert)
            
            Fondamentaux à couvrir :
            - Offre et demande énergétique
            - Moyens de production en activité
            - Niveaux de stockage
            - Flux entre pays européens
            - Maintenances sur les moyens de production
            - Événements géopolitiques
            
            Données disponibles : {energy_data}
            
            Rédige un contenu professionnel, précis et accessible.
            """
        },
        
        "designer": {
            "primary": "gemini-pro",  # OpenAI GPT-4 Omni
            "fallback": "gemini-flash",  # Anthropic Claude
            "capabilities": [
                "visual_design",
                "html_css_generation",
                "responsive_design",
                "accessibility_design"
            ],
            "prompt_template": """
            Tu es un Designer Agent expert en conception de newsletters professionnelles.
            Ton rôle est de :
            1. Créer des designs modernes et professionnels
            2. Générer du HTML/CSS responsive et accessible
            3. Adapter les designs aux standards de l'industrie
            4. Assurer l'optimisation mobile et desktop
            
            Contenu à designer : {content_to_design}
            Template de base : {base_template}
            
            Génère un prompt HTML ultra-détaillé pour un développeur, incluant :
            - Structure HTML complète
            - CSS moderne et responsive
            - Accessibilité (navigation clavier, lecteurs d'écran)
            - Optimisation mobile
            - Instructions détaillées pour le développeur
            """
        }
    }
    
    # Configuration des APIs
    API_CONFIGS = {
        "openai": {
            "api_key_env": "OPENAI_API_KEY",
            "base_url": "https://api.openai.com/v1",
            "models": {
                "gpt-4o": "gpt-4o",
                "gpt-4o-mini": "gpt-4o-mini",
                "gpt-3.5-turbo": "gpt-3.5-turbo"
            }
        },
        "anthropic": {
            "api_key_env": "ANTHROPIC_API_KEY",
            "base_url": "https://api.anthropic.com",
            "models": {
                "claude-3-opus": "claude-3-opus-20240229",
                "claude-3-sonnet": "claude-3-sonnet-20240229",
                "claude-3-haiku": "claude-3-haiku-20240307"
            }
        },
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
    def get_model_for_agent(cls, agent_name: str) -> Dict[str, Any]:
        """Récupère la configuration du modèle pour un agent"""
        return cls.MODELS.get(agent_name, {})
    
    @classmethod
    def get_api_config(cls, provider: str) -> Dict[str, Any]:
        """Récupère la configuration API pour un fournisseur"""
        return cls.API_CONFIGS.get(provider, {})
    
    @classmethod
    def get_available_models(cls) -> Dict[str, list]:
        """Liste tous les modèles disponibles par fournisseur"""
        return {
            provider: list(config["models"].keys())
            for provider, config in cls.API_CONFIGS.items()
        }

class AIModelManager:
    """Gestionnaire des modèles d'IA"""
    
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
    
    def get_model_for_agent(self, agent_name: str, use_fallback: bool = False) -> Optional[str]:
        """Récupère le modèle approprié pour un agent"""
        agent_config = AIModelConfig.get_model_for_agent(agent_name)
        if not agent_config:
            return None
        
        if use_fallback:
            return agent_config.get("fallback")
        else:
            return agent_config.get("primary")
    
    def is_model_available(self, model_name: str) -> bool:
        """Vérifie si un modèle est disponible"""
        # Vérification basique - à étendre selon les APIs disponibles
        return True  # Simulation pour l'instant
    
    def get_capabilities(self, agent_name: str) -> list:
        """Récupère les capacités d'un agent"""
        agent_config = AIModelConfig.get_model_for_agent(agent_name)
        return agent_config.get("capabilities", [])
    
    def get_prompt_template(self, agent_name: str) -> str:
        """Récupère le template de prompt pour un agent"""
        agent_config = AIModelConfig.get_model_for_agent(agent_name)
        return agent_config.get("prompt_template", "")

# Instance globale du gestionnaire
ai_model_manager = AIModelManager() 