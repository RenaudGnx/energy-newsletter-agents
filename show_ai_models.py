#!/usr/bin/env python3
"""
Script pour afficher la configuration des modèles d'IA associés à chaque agent
"""

from agents.ai_models import AIModelConfig, ai_model_manager

def show_ai_models_configuration():
    """Affiche la configuration complète des modèles d'IA"""
    
    print("🤖 CONFIGURATION DES MODÈLES D'IA PAR AGENT")
    print("=" * 60)
    
    # Afficher la configuration pour chaque agent
    for agent_name, config in AIModelConfig.MODELS.items():
        print(f"\n👤 {agent_name.upper()} AGENT")
        print("-" * 30)
        
        # Modèles associés
        primary_model = config.get("primary", "Non défini")
        fallback_model = config.get("fallback", "Non défini")
        
        print(f"🎯 Modèle principal : {primary_model}")
        print(f"🔄 Modèle de secours : {fallback_model}")
        
        # Capacités
        capabilities = config.get("capabilities", [])
        print(f"💪 Capacités ({len(capabilities)}):")
        for i, capability in enumerate(capabilities, 1):
            print(f"   {i}. {capability}")
        
        # Template de prompt (version courte)
        prompt_template = config.get("prompt_template", "")
        if prompt_template:
            lines = prompt_template.strip().split('\n')
            print(f"📝 Template de prompt ({len(lines)} lignes):")
            for i, line in enumerate(lines[:3], 1):  # Afficher les 3 premières lignes
                print(f"   {i}. {line.strip()}")
            if len(lines) > 3:
                print(f"   ... ({len(lines) - 3} lignes supplémentaires)")
    
    print(f"\n🔧 FOURNISSEURS D'IA SUPPORTÉS")
    print("-" * 40)
    
    # Afficher les fournisseurs et leurs modèles
    for provider, api_config in AIModelConfig.API_CONFIGS.items():
        print(f"\n📡 {provider.upper()}")
        models = api_config.get("models", {})
        for model_key, model_name in models.items():
            print(f"   • {model_key} → {model_name}")
    
    print(f"\n🔑 CLÉS API CONFIGURÉES")
    print("-" * 30)
    
    api_keys = ai_model_manager.api_keys
    if api_keys:
        for provider, key in api_keys.items():
            # Masquer la clé pour la sécurité
            masked_key = key[:8] + "..." + key[-4:] if len(key) > 12 else "***"
            print(f"✅ {provider.upper()}: {masked_key}")
    else:
        print("❌ Aucune clé API configurée")
        print("💡 Configurez les variables d'environnement suivantes :")
        print("   - OPENAI_API_KEY")
        print("   - ANTHROPIC_API_KEY") 
        print("   - GOOGLE_AI_API_KEY")

def show_model_recommendations():
    """Affiche les recommandations d'utilisation des modèles"""
    
    print(f"\n💡 RECOMMANDATIONS D'UTILISATION")
    print("=" * 50)
    
    recommendations = {
        "manager": {
            "best_model": "GPT-4o",
            "reason": "Excellente capacité de coordination et gestion de projets complexes",
            "use_case": "Création de projets, distribution de tâches, résolution de conflits"
        },
        "project_lead": {
            "best_model": "GPT-4o ou Claude-3-Sonnet",
            "reason": "Analyse critique et évaluation de qualité précise",
            "use_case": "Validation de contenu, révision de design, assurance qualité"
        },
        "writer": {
            "best_model": "GPT-4o",
            "reason": "Expertise en analyse de données et rédaction spécialisée",
            "use_case": "Analyse énergétique, rédaction de contenu, synthèse d'insights"
        },
        "designer": {
            "best_model": "GPT-4o",
            "reason": "Génération de code HTML/CSS et conception visuelle",
            "use_case": "Création de designs, génération de prompts HTML, responsive design"
        }
    }
    
    for agent, rec in recommendations.items():
        print(f"\n👤 {agent.upper()}")
        print(f"   🎯 Modèle recommandé : {rec['best_model']}")
        print(f"   💭 Raison : {rec['reason']}")
        print(f"   🔧 Cas d'usage : {rec['use_case']}")

def show_integration_guide():
    """Affiche le guide d'intégration des modèles d'IA"""
    
    print(f"\n🚀 GUIDE D'INTÉGRATION DES MODÈLES D'IA")
    print("=" * 55)
    
    print("""
📋 ÉTAPES POUR INTÉGRER LES MODÈLES D'IA RÉELS :

1. 🔑 CONFIGURATION DES CLÉS API
   export OPENAI_API_KEY="votre_clé_openai"
   export ANTHROPIC_API_KEY="votre_clé_anthropic"
   export GOOGLE_AI_API_KEY="votre_clé_google"

2. 📦 INSTALLATION DES DÉPENDANCES
   pip install openai anthropic google-generativeai

3. 🔧 MODIFICATION DES AGENTS
   - Remplacer les méthodes de simulation par des appels API réels
   - Intégrer la gestion d'erreurs et les fallbacks
   - Ajouter la validation des réponses

4. 🧪 TESTS ET VALIDATION
   - Tester chaque agent avec les modèles réels
   - Valider la qualité des réponses
   - Optimiser les prompts

5. 📊 MONITORING
   - Suivre l'utilisation des APIs
   - Monitorer les coûts
   - Analyser les performances
""")

def main():
    """Fonction principale"""
    print("🧠 SYSTÈME D'AGENTS IA - CONFIGURATION DES MODÈLES")
    print("=" * 60)
    
    # Afficher la configuration actuelle
    show_ai_models_configuration()
    
    # Afficher les recommandations
    show_model_recommendations()
    
    # Afficher le guide d'intégration
    show_integration_guide()
    
    print(f"\n🎯 ÉTAT ACTUEL DU SYSTÈME")
    print("-" * 30)
    print("✅ Configuration des modèles : PRÊTE")
    print("⚠️  Intégration des APIs : À IMPLÉMENTER")
    print("✅ Tests de simulation : FONCTIONNELS")
    print("✅ Workflow automatisé : OPÉRATIONNEL")
    
    print(f"\n💡 PROCHAINES ÉTAPES")
    print("-" * 20)
    print("1. Configurer les clés API")
    print("2. Installer les dépendances IA")
    print("3. Modifier les agents pour utiliser les vrais modèles")
    print("4. Tester avec les APIs réelles")
    print("5. Optimiser les prompts et performances")

if __name__ == "__main__":
    main() 