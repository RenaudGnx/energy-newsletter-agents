# 🚀 GUIDE RAPIDE - COMMENCER AVEC GEMINI (GRATUIT)

## ⚡ DÉMARRAGE EN 5 MINUTES

### 1. Obtenir votre clé Gemini (2 min)
1. Allez sur [makersuite.google.com](https://makersuite.google.com)
2. Connectez-vous avec votre compte Google
3. Cliquez sur "Get API key"
4. Copiez la clé (format : `AIza...`)

### 2. Configurer le système (1 min)
```bash
python3 setup_gemini_only.py
# Choisir l'option 1 : "Configurer Gemini"
# Coller votre clé quand demandé
```

### 3. Tester la configuration (1 min)
```bash
python3 setup_gemini_only.py
# Choisir l'option 2 : "Tester la configuration"
```

### 4. Lancer le système (1 min)
```bash
python3 main.py
```

## 🎯 AVANTAGES DE GEMINI

### ✅ **100% Gratuit**
- **15M tokens/mois** gratuitement
- **Pas de carte de crédit** requise
- **Pas de limite de temps**

### ✅ **Configuration Simple**
- **Une seule clé API** à configurer
- **Installation automatique** des dépendances
- **Test intégré** de la connexion

### ✅ **Qualité Suffisante**
- **Gemini Pro** : Très bonne qualité
- **Gemini Flash** : Rapide et efficace
- **Parfait pour les tests** et prototypes

## 📊 COMPARAISON DES COÛTS

| Fournisseur | Modèle | Coût | Limite Gratuite |
|-------------|--------|------|-----------------|
| **Google Gemini** | Gemini Pro | **$0** | **15M tokens/mois** |
| OpenAI | GPT-4o | ~$0.005/1K tokens | $5 crédit |
| Anthropic | Claude-3-Sonnet | ~$0.003/1K tokens | Variable |

## 🔧 CONFIGURATION DÉTAILLÉE

### Installation des dépendances
```bash
pip install google-generativeai python-dotenv
```

### Fichier .env créé automatiquement
```bash
# Configuration Google Gemini (Gratuit)
# Newsletter Énergétique Européenne

GOOGLE_AI_API_KEY=AIza-votre_clé_ici
```

### Test de connexion
```bash
python3 -c "
import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()
genai.configure(api_key=os.getenv('GOOGLE_AI_API_KEY'))
model = genai.GenerativeModel('gemini-pro')
response = model.generate_content('Test de connexion')
print('✅ Connexion réussie:', response.text[:50])
"
```

## 🚨 DÉPANNAGE RAPIDE

### Erreur "Module not found"
```bash
pip install google-generativeai
```

### Erreur "Invalid API key"
- Vérifiez que la clé commence par `AIza`
- Assurez-vous qu'elle n'a pas d'espaces
- Vérifiez qu'elle est complète

### Erreur "Rate limit exceeded"
- Attendez quelques minutes
- Vérifiez votre quota sur [console.cloud.google.com](https://console.cloud.google.com)

## 📈 MONITORING

### Surveiller l'utilisation
- [Console Google Cloud](https://console.cloud.google.com)
- Section "APIs & Services" > "Quotas"
- Limite : 15M tokens/mois

### Métriques importantes
- **Tokens utilisés** par mois
- **Temps de réponse** moyen
- **Taux d'erreur**

## 🔄 MIGRATION FUTURE

### Quand passer aux modèles payants ?
- **Volume élevé** (>10M tokens/mois)
- **Besoin de qualité supérieure**
- **Fonctionnalités avancées**

### Migration facile
```bash
# Plus tard, pour ajouter d'autres modèles
python3 setup_api_keys.py
```

## 🎉 RÉSULTAT ATTENDU

Après configuration réussie, vous pourrez :

1. **Générer des newsletters** automatiquement
2. **Tester le workflow complet** sans coût
3. **Valider le concept** avant investissement
4. **Développer et itérer** librement

## 📞 SUPPORT

### En cas de problème
1. Vérifiez ce guide
2. Testez avec `python3 setup_gemini_only.py`
3. Consultez [la documentation Google AI](https://ai.google.dev/docs)

### Liens utiles
- [Google AI Studio](https://makersuite.google.com)
- [Documentation Gemini](https://ai.google.dev/docs)
- [Console Google Cloud](https://console.cloud.google.com)

---

*Guide généré le 01/08/2025*
*Système d'Agents IA - Newsletter Énergétique Européenne* 