#!/usr/bin/env python3
"""
Script de configuration des clés API pour les modèles d'IA
"""

import os
import getpass
from pathlib import Path

def setup_api_keys():
    """Configure les clés API de manière sécurisée"""
    
    print("🔑 CONFIGURATION DES CLÉS API")
    print("=" * 40)
    print("Ce script vous aide à configurer les clés API pour les modèles d'IA.")
    print("Les clés seront stockées dans un fichier .env sécurisé.\n")
    
    # Vérifier si le fichier .env existe déjà
    env_file = Path(".env")
    existing_keys = {}
    
    if env_file.exists():
        print("📁 Fichier .env existant détecté")
        with open(env_file, 'r') as f:
            for line in f:
                if '=' in line:
                    key, value = line.strip().split('=', 1)
                    existing_keys[key] = value
        
        print("🔍 Clés existantes :")
        for key, value in existing_keys.items():
            if 'API_KEY' in key:
                masked_value = value[:8] + "..." + value[-4:] if len(value) > 12 else "***"
                print(f"   {key}: {masked_value}")
        
        response = input("\n❓ Voulez-vous mettre à jour les clés existantes ? (o/n) : ")
        if response.lower() != 'o':
            print("✅ Configuration annulée")
            return
    
    # Collecter les nouvelles clés
    api_keys = {}
    
    print(f"\n🤖 CONFIGURATION OPENAI")
    print("-" * 25)
    print("1. Allez sur https://platform.openai.com")
    print("2. Créez un compte ou connectez-vous")
    print("3. Cliquez sur 'API Keys' → 'Create new secret key'")
    print("4. Copiez la clé (format: sk-...)\n")
    
    openai_key = getpass.getpass("🔑 Entrez votre clé OpenAI (sk-...) : ")
    if openai_key and openai_key.startswith('sk-'):
        api_keys['OPENAI_API_KEY'] = openai_key
        print("✅ Clé OpenAI configurée")
    else:
        print("⚠️  Clé OpenAI invalide ou vide")
    
    print(f"\n🧠 CONFIGURATION ANTHROPIC")
    print("-" * 25)
    print("1. Allez sur https://console.anthropic.com")
    print("2. Créez un compte ou connectez-vous")
    print("3. Cliquez sur 'Get API Key'")
    print("4. Copiez la clé (format: sk-ant-...)\n")
    
    anthropic_key = getpass.getpass("🔑 Entrez votre clé Anthropic (sk-ant-...) : ")
    if anthropic_key and anthropic_key.startswith('sk-ant-'):
        api_keys['ANTHROPIC_API_KEY'] = anthropic_key
        print("✅ Clé Anthropic configurée")
    else:
        print("⚠️  Clé Anthropic invalide ou vide")
    
    print(f"\n🌐 CONFIGURATION GOOGLE AI")
    print("-" * 25)
    print("1. Allez sur https://makersuite.google.com")
    print("2. Connectez-vous avec votre compte Google")
    print("3. Cliquez sur 'Get API key'")
    print("4. Copiez la clé (format: AIza...)\n")
    
    google_key = getpass.getpass("🔑 Entrez votre clé Google AI (AIza...) : ")
    if google_key and google_key.startswith('AIza'):
        api_keys['GOOGLE_AI_API_KEY'] = google_key
        print("✅ Clé Google AI configurée")
    else:
        print("⚠️  Clé Google AI invalide ou vide")
    
    # Sauvegarder les clés
    if api_keys:
        save_api_keys(api_keys, existing_keys)
        print(f"\n✅ Configuration terminée !")
        print(f"📁 Clés sauvegardées dans le fichier .env")
        print(f"🔒 Le fichier .env a été ajouté à .gitignore pour la sécurité")
    else:
        print(f"\n❌ Aucune clé valide n'a été fournie")

def save_api_keys(new_keys, existing_keys):
    """Sauvegarde les clés API dans le fichier .env"""
    
    # Fusionner les clés existantes avec les nouvelles
    all_keys = {**existing_keys, **new_keys}
    
    # Créer le fichier .env
    with open(".env", "w") as f:
        f.write("# Configuration des clés API pour le système d'agents IA\n")
        f.write("# Newsletter Énergétique Européenne\n\n")
        
        for key, value in all_keys.items():
            f.write(f"{key}={value}\n")
    
    # Ajouter .env à .gitignore si pas déjà présent
    gitignore_file = Path(".gitignore")
    gitignore_content = ""
    
    if gitignore_file.exists():
        with open(gitignore_file, 'r') as f:
            gitignore_content = f.read()
    
    if ".env" not in gitignore_content:
        with open(gitignore_file, 'a') as f:
            f.write("\n# Fichier de configuration des clés API\n.env\n")

def test_api_keys():
    """Teste les clés API configurées"""
    
    print(f"\n🧪 TEST DES CLÉS API")
    print("=" * 25)
    
    # Charger les variables d'environnement
    env_file = Path(".env")
    if not env_file.exists():
        print("❌ Fichier .env non trouvé")
        return
    
    # Charger les variables depuis .env
    with open(env_file, 'r') as f:
        for line in f:
            if '=' in line and not line.startswith('#'):
                key, value = line.strip().split('=', 1)
                os.environ[key] = value
    
    # Tester chaque clé
    api_keys = {
        "OpenAI": os.getenv("OPENAI_API_KEY"),
        "Anthropic": os.getenv("ANTHROPIC_API_KEY"),
        "Google": os.getenv("GOOGLE_AI_API_KEY")
    }
    
    for provider, key in api_keys.items():
        if key:
            masked_key = key[:8] + "..." + key[-4:] if len(key) > 12 else "***"
            print(f"✅ {provider}: {masked_key}")
        else:
            print(f"❌ {provider}: Non configurée")
    
    # Test d'intégration
    print(f"\n🔗 TEST D'INTÉGRATION")
    print("-" * 20)
    
    try:
        from examples.ai_integration_example import RealAIIntegration
        ai_integration = RealAIIntegration()
        
        # Test simple
        test_prompt = "Test de connexion API"
        
        if ai_integration.openai_client:
            print("✅ Client OpenAI : Prêt")
        else:
            print("❌ Client OpenAI : Non initialisé")
            
        if ai_integration.anthropic_client:
            print("✅ Client Anthropic : Prêt")
        else:
            print("❌ Client Anthropic : Non initialisé")
            
        if ai_integration.google_client:
            print("✅ Client Google AI : Prêt")
        else:
            print("❌ Client Google AI : Non initialisé")
            
    except ImportError as e:
        print(f"⚠️  Dépendances manquantes : {e}")
        print("💡 Installez les dépendances : pip install openai anthropic google-generativeai")

def show_usage_guide():
    """Affiche le guide d'utilisation"""
    
    print(f"\n📖 GUIDE D'UTILISATION")
    print("=" * 25)
    
    print("""
🚀 APRÈS CONFIGURATION :

1. TESTER LE SYSTÈME :
   python3 examples/ai_integration_example.py

2. EXÉCUTER LE WORKFLOW COMPLET :
   python3 main.py

3. VÉRIFIER LA CONFIGURATION :
   python3 show_ai_models.py

4. AUTOMATISATION :
   python3 automation/scheduler.py --immediate

💡 CONSEILS :

- Gardez vos clés API secrètes
- Surveillez votre utilisation et vos coûts
- Utilisez les modèles de secours en cas de problème
- Testez régulièrement les connexions API

🔧 DÉPANNAGE :

- Si les clés ne fonctionnent pas, vérifiez leur format
- Si les APIs sont lentes, utilisez les modèles de secours
- Si vous avez des erreurs, vérifiez votre quota API
""")

def main():
    """Fonction principale"""
    print("🔑 CONFIGURATEUR DE CLÉS API")
    print("=" * 40)
    
    while True:
        print(f"\n📋 MENU :")
        print("1. Configurer les clés API")
        print("2. Tester les clés configurées")
        print("3. Afficher le guide d'utilisation")
        print("4. Quitter")
        
        choice = input("\n❓ Choisissez une option (1-4) : ")
        
        if choice == "1":
            setup_api_keys()
        elif choice == "2":
            test_api_keys()
        elif choice == "3":
            show_usage_guide()
        elif choice == "4":
            print("👋 Au revoir !")
            break
        else:
            print("❌ Option invalide")

if __name__ == "__main__":
    main() 