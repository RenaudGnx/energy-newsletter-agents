#!/usr/bin/env python3
"""
Test direct de la clé Gemini
"""

import os
from dotenv import load_dotenv
import google.generativeai as genai

def test_gemini_direct():
    """Test direct de Gemini avec la clé"""
    
    print("🧪 TEST DIRECT GEMINI")
    print("=" * 30)
    
    # Charger la clé depuis .env
    load_dotenv()
    api_key = os.getenv('GOOGLE_AI_API_KEY')
    
    if not api_key:
        print("❌ Clé API non trouvée dans .env")
        return False
    
    print(f"✅ Clé trouvée : {api_key[:8]}...{api_key[-4:]}")
    
    try:
        # Configurer Gemini
        genai.configure(api_key=api_key)
        
        # Lister les modèles disponibles
        print("\n📋 Modèles disponibles :")
        for m in genai.list_models():
            if 'generateContent' in m.supported_generation_methods:
                print(f"   - {m.name}")
        
        # Tester avec le bon nom de modèle
        print("\n🔍 Test avec différents modèles...")
        
        # Essayer gemini-1.5-pro
        try:
            model = genai.GenerativeModel('gemini-1.5-pro')
            response = model.generate_content("Test de connexion - Hello World")
            print("✅ gemini-1.5-pro : Connexion réussie !")
            print(f"📝 Réponse : {response.text[:100]}...")
            return True
        except Exception as e:
            print(f"❌ gemini-1.5-pro : {str(e)[:100]}...")
        
        # Essayer gemini-1.5-flash
        try:
            model = genai.GenerativeModel('gemini-1.5-flash')
            response = model.generate_content("Test de connexion - Hello World")
            print("✅ gemini-1.5-flash : Connexion réussie !")
            print(f"📝 Réponse : {response.text[:100]}...")
            return True
        except Exception as e:
            print(f"❌ gemini-1.5-flash : {str(e)[:100]}...")
        
        # Essayer gemini-pro
        try:
            model = genai.GenerativeModel('gemini-pro')
            response = model.generate_content("Test de connexion - Hello World")
            print("✅ gemini-pro : Connexion réussie !")
            print(f"📝 Réponse : {response.text[:100]}...")
            return True
        except Exception as e:
            print(f"❌ gemini-pro : {str(e)[:100]}...")
        
        print("\n❌ Aucun modèle n'a fonctionné")
        return False
        
    except Exception as e:
        print(f"❌ Erreur générale : {str(e)}")
        return False

if __name__ == "__main__":
    test_gemini_direct() 