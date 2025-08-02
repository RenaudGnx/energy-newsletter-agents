# 🔑 GUIDE DE CONFIGURATION DES CLÉS API

## 📋 PRÉREQUIS

Avant de commencer, assurez-vous d'avoir :
- Un compte email valide
- Une carte de crédit (pour certains fournisseurs)
- Python 3.7+ installé

## 🚀 MÉTHODE 1 : CONFIGURATION AUTOMATIQUE (RECOMMANDÉE)

### Étape 1 : Lancer le configurateur
```bash
python3 setup_api_keys.py
```

### Étape 2 : Suivre les instructions
Le script vous guidera étape par étape pour :
1. Obtenir les clés API
2. Les saisir de manière sécurisée
3. Les tester automatiquement

## 🔧 MÉTHODE 2 : CONFIGURATION MANUELLE

### Étape 1 : Obtenir les clés API

#### **OpenAI (GPT-4o, GPT-3.5-turbo)**
1. Allez sur [platform.openai.com](https://platform.openai.com)
2. Cliquez sur "Sign up" ou connectez-vous
3. Dans le menu de gauche, cliquez sur "API Keys"
4. Cliquez sur "Create new secret key"
5. Donnez un nom à votre clé (ex: "Newsletter Agents")
6. Copiez la clé (format : `sk-...`)
7. ⚠️ **IMPORTANT** : Sauvegardez la clé, elle ne sera plus visible

#### **Anthropic (Claude-3-Sonnet)**
1. Allez sur [console.anthropic.com](https://console.anthropic.com)
2. Cliquez sur "Sign up" ou connectez-vous
3. Cliquez sur "Get API Key"
4. Copiez la clé (format : `sk-ant-...`)
5. ⚠️ **IMPORTANT** : Sauvegardez la clé

#### **Google AI (Gemini Pro)**
1. Allez sur [makersuite.google.com](https://makersuite.google.com)
2. Connectez-vous avec votre compte Google
3. Cliquez sur "Get API key"
4. Copiez la clé (format : `AIza...`)
5. ⚠️ **IMPORTANT** : Sauvegardez la clé

### Étape 2 : Créer le fichier .env

Créez un fichier `.env` à la racine du projet :

```bash
# Configuration des clés API pour le système d'agents IA
# Newsletter Énergétique Européenne

# OpenAI
OPENAI_API_KEY=sk-votre_clé_openai_ici

# Anthropic
ANTHROPIC_API_KEY=sk-ant-votre_clé_anthropic_ici

# Google AI
GOOGLE_AI_API_KEY=AIza-votre_clé_google_ici
```

### Étape 3 : Installer les dépendances

```bash
pip install openai anthropic google-generativeai python-dotenv
```

### Étape 4 : Tester la configuration

```bash
python3 show_ai_models.py
```

## 🧪 TEST DE LA CONFIGURATION

### Test rapide
```bash
python3 setup_api_keys.py
# Choisir l'option 2 : "Tester les clés configurées"
```

### Test complet
```bash
python3 examples/ai_integration_example.py
```

### Test du workflow
```bash
python3 main.py
```

## 💰 COÛTS ET QUOTAS

### **OpenAI**
- **GPT-4o** : ~$0.005/1K tokens (entrée), ~$0.015/1K tokens (sortie)
- **GPT-3.5-turbo** : ~$0.0005/1K tokens (entrée), ~$0.0015/1K tokens (sortie)
- **Crédit gratuit** : $5 pour les nouveaux comptes

### **Anthropic**
- **Claude-3-Sonnet** : ~$0.003/1K tokens (entrée), ~$0.015/1K tokens (sortie)
- **Claude-3-Haiku** : ~$0.00025/1K tokens (entrée), ~$0.00125/1K tokens (sortie)
- **Crédit gratuit** : Variable selon la région

### **Google AI**
- **Gemini Pro** : Gratuit jusqu'à 15M tokens/mois
- **Gemini Flash** : Gratuit jusqu'à 15M tokens/mois

## 🔒 SÉCURITÉ

### Bonnes pratiques
1. **Ne jamais commiter les clés API** dans Git
2. **Utiliser des variables d'environnement** (.env)
3. **Limiter les permissions** des clés API
4. **Surveiller l'utilisation** et les coûts
5. **Régénérer les clés** périodiquement

### Fichiers sécurisés
- ✅ `.env` (ajouté à .gitignore)
- ✅ `logs/` (ajouté à .gitignore)
- ✅ `output/` (ajouté à .gitignore)

## 🚨 DÉPANNAGE

### Erreurs courantes

#### **"Invalid API key"**
- Vérifiez le format de la clé
- Assurez-vous qu'elle n'a pas d'espaces
- Vérifiez qu'elle est complète

#### **"Rate limit exceeded"**
- Attendez quelques minutes
- Vérifiez votre quota API
- Utilisez un modèle de secours

#### **"Module not found"**
```bash
pip install openai anthropic google-generativeai python-dotenv
```

#### **"Permission denied"**
- Vérifiez les permissions du fichier .env
- Assurez-vous que le fichier est lisible

### Vérification des clés

#### **Format des clés**
- **OpenAI** : `sk-` + 48 caractères
- **Anthropic** : `sk-ant-` + 48 caractères
- **Google** : `AIza` + 39 caractères

#### **Test de connexion**
```bash
python3 -c "
import os
from dotenv import load_dotenv
load_dotenv()

print('OpenAI:', '✅' if os.getenv('OPENAI_API_KEY') else '❌')
print('Anthropic:', '✅' if os.getenv('ANTHROPIC_API_KEY') else '❌')
print('Google:', '✅' if os.getenv('GOOGLE_AI_API_KEY') else '❌')
"
```

## 🎯 PROCHAINES ÉTAPES

### Après configuration réussie

1. **Tester le système complet**
   ```bash
   python3 main.py
   ```

2. **Vérifier la configuration**
   ```bash
   python3 show_ai_models.py
   ```

3. **Tester l'automatisation**
   ```bash
   python3 automation/scheduler.py --immediate
   ```

4. **Optimiser les prompts**
   - Ajuster les templates dans `agents/ai_models.py`
   - Tester différents paramètres
   - Analyser les résultats

### Monitoring

1. **Surveiller les coûts**
   - OpenAI : [platform.openai.com/usage](https://platform.openai.com/usage)
   - Anthropic : [console.anthropic.com/usage](https://console.anthropic.com/usage)
   - Google : [console.cloud.google.com](https://console.cloud.google.com)

2. **Analyser les performances**
   - Temps de réponse
   - Qualité des réponses
   - Taux d'erreur

## 📞 SUPPORT

### En cas de problème
1. Vérifiez ce guide
2. Consultez la documentation des APIs
3. Testez avec le script de diagnostic
4. Contactez le support du fournisseur

### Liens utiles
- [Documentation OpenAI](https://platform.openai.com/docs)
- [Documentation Anthropic](https://docs.anthropic.com)
- [Documentation Google AI](https://ai.google.dev/docs)

---

*Guide généré le 01/08/2025*
*Système d'Agents IA - Newsletter Énergétique Européenne* 