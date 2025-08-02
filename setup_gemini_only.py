#!/usr/bin/env python3
"""
Configuration simplifiée pour utiliser uniquement Google Gemini (gratuit)
"""

import os
import getpass
from pathlib import Path

def setup_gemini_only():
    """Configure uniquement Google Gemini"""
    
    print("🌐 CONFIGURATION GOOGLE GEMINI (GRATUIT)")
    print("=" * 50)
    print("Cette configuration utilise uniquement Google Gemini qui est gratuit.")
    print("Parfait pour tester le système sans coût.\n")
    
    print("📋 ÉTAPES POUR OBTENIR VOTRE CLÉ GEMINI :")
    print("1. Allez sur https://makersuite.google.com")
    print("2. Connectez-vous avec votre compte Google")
    print("3. Cliquez sur 'Get API key'")
    print("4. Copiez la clé (format: AIza...)\n")
    
    google_key = getpass.getpass("🔑 Entrez votre clé Google Gemini (AIza...) : ")
    
    if not google_key:
        print("❌ Aucune clé fournie")
        return False
    
    if not google_key.startswith('AIza'):
        print("❌ Format de clé invalide. Doit commencer par 'AIza'")
        return False
    
    # Sauvegarder la clé
    save_gemini_key(google_key)
    
    print("✅ Configuration Gemini terminée !")
    print("🔒 Clé sauvegardée dans le fichier .env")
    return True

def save_gemini_key(key):
    """Sauvegarde la clé Gemini"""
    
    # Créer le fichier .env
    with open(".env", "w") as f:
        f.write("# Configuration Google Gemini (Gratuit)\n")
        f.write("# Newsletter Énergétique Européenne\n\n")
        f.write(f"GOOGLE_AI_API_KEY={key}\n")
    
    # Ajouter .env à .gitignore
    gitignore_file = Path(".gitignore")
    if gitignore_file.exists():
        with open(gitignore_file, 'r') as f:
            content = f.read()
        if ".env" not in content:
            with open(gitignore_file, 'a') as f:
                f.write("\n# Fichier de configuration des clés API\n.env\n")
    else:
        with open(gitignore_file, 'w') as f:
            f.write("# Configuration des clés API\n.env\n")

def test_gemini():
    """Teste la configuration Gemini"""
    
    print("\n🧪 TEST DE LA CONFIGURATION GEMINI")
    print("=" * 35)
    
    # Charger la clé
    env_file = Path(".env")
    if not env_file.exists():
        print("❌ Fichier .env non trouvé")
        return False
    
    key = None
    with open(env_file, 'r') as f:
        for line in f:
            if line.startswith('GOOGLE_AI_API_KEY='):
                key = line.strip().split('=', 1)[1]
                break
    
    if not key:
        print("❌ Clé Gemini non trouvée dans .env")
        return False
    
    # Masquer la clé pour l'affichage
    masked_key = key[:8] + "..." + key[-4:] if len(key) > 12 else "***"
    print(f"✅ Clé Gemini : {masked_key}")
    
    # Test d'installation
    try:
        import google.generativeai as genai
        print("✅ Module google-generativeai installé")
    except ImportError:
        print("❌ Module google-generativeai non installé")
        print("💡 Installez-le avec : pip install google-generativeai")
        return False
    
    # Test de connexion
    try:
        genai.configure(api_key=key)
        model = genai.GenerativeModel('gemini-1.5-flash')
        response = model.generate_content("Test de connexion - Hello World")
        print("✅ Connexion Gemini réussie !")
        print(f"📝 Réponse de test : {response.text[:50]}...")
        return True
    except Exception as e:
        print(f"❌ Erreur de connexion : {str(e)}")
        return False

def update_ai_models_config():
    """Met à jour la configuration pour utiliser uniquement Gemini"""
    
    print("\n⚙️  MISE À JOUR DE LA CONFIGURATION")
    print("=" * 35)
    
    # Lire le fichier de configuration actuel
    config_file = Path("agents/ai_models.py")
    if not config_file.exists():
        print("❌ Fichier agents/ai_models.py non trouvé")
        return False
    
    with open(config_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Remplacer les modèles par Gemini
    new_content = content.replace(
        '"primary": "gpt-4o"',
        '"primary": "gemini-pro"'
    ).replace(
        '"fallback": "gpt-3.5-turbo"',
        '"fallback": "gemini-flash"'
    ).replace(
        '"fallback": "claude-3-sonnet"',
        '"fallback": "gemini-flash"'
    )
    
    # Sauvegarder
    with open(config_file, 'w', encoding='utf-8') as f:
        f.write(new_content)
    
    print("✅ Configuration mise à jour pour utiliser Gemini")
    return True

def show_gemini_usage():
    """Affiche le guide d'utilisation avec Gemini"""
    
    print("\n📖 GUIDE D'UTILISATION AVEC GEMINI")
    print("=" * 35)
    
    print("""
🚀 APRÈS CONFIGURATION :

1. TESTER LE SYSTÈME :
   python3 examples/ai_integration_example.py

2. EXÉCUTER LE WORKFLOW COMPLET :
   python3 main.py

3. VÉRIFIER LA CONFIGURATION :
   python3 show_ai_models.py

💡 AVANTAGES DE GEMINI :

✅ 100% gratuit (15M tokens/mois)
✅ Configuration simple
✅ Qualité suffisante pour les tests
✅ Pas de carte de crédit requise
✅ Intégration facile

🔧 DÉPANNAGE :

- Si la clé ne fonctionne pas : vérifiez le format (AIza...)
- Si le module n'est pas installé : pip install google-generativeai
- Si vous avez des erreurs : vérifiez votre quota (15M tokens/mois)

📊 MONITORING :

- Surveillez votre utilisation : https://console.cloud.google.com
- Limite : 15M tokens/mois (gratuit)
- Coût : $0 au-delà de la limite gratuite
""")

def main():
    """Fonction principale"""
    print("🌐 CONFIGURATEUR GEMINI (GRATUIT)")
    print("=" * 40)
    
    while True:
        print(f"\n📋 MENU :")
        print("1. Configurer Gemini")
        print("2. Tester la configuration")
        print("3. Mettre à jour la configuration système")
        print("4. Afficher le guide d'utilisation")
        print("5. Quitter")
        
        choice = input("\n❓ Choisissez une option (1-5) : ")
        
        if choice == "1":
            if setup_gemini_only():
                print("\n🎉 Configuration réussie !")
        elif choice == "2":
            test_gemini()
        elif choice == "3":
            update_ai_models_config()
        elif choice == "4":
            show_gemini_usage()
        elif choice == "5":
            print("👋 Au revoir !")
            break
        else:
            print("❌ Option invalide")

if __name__ == "__main__":
    main() 