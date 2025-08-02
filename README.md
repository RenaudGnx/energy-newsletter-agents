# 🤖 Newsletter Énergétique Européenne - Système d'Agents IA

Un système complet d'agents IA pour générer automatiquement des newsletters hebdomadaires sur les marchés énergétiques européens, spécialisé dans l'analyse des fondamentaux impactant la volatilité des prix (gaz et électricité).

## 🎯 Objectif

Créer une newsletter professionnelle pour les clients grands comptes de Save, fournissant une analyse claire et actionable des fondamentaux du marché énergétique européen, avec des contraintes temporelles strictes (données max 1 semaine, contexte max 3 mois).

## 🏗️ Architecture

### Agents IA
- **🤖 Manager** : Coordination et segmentation des tâches
- **📝 Writer** : Recherche de données et rédaction de contenu
- **👨‍💼 Project Lead** : Validation et contrôle qualité
- **🎨 Designer** : Conception et génération de prompts HTML

### Technologies
- **IA** : Google Gemini (gemini-1.5-flash)
- **Langage** : Python 3.8+
- **Données** : APIs publiques (ENTSO-E, GIE, Eurostat, RTE)
- **Sortie** : Prompt ultra-détaillé pour développeur HTML

## 🚀 Installation Rapide

### Prérequis
```bash
python3 --version  # Python 3.8+
pip3 --version     # pip installé
```

### Installation
```bash
# Cloner le repository
git clone https://github.com/votre-username/energy-newsletter-agents.git
cd energy-newsletter-agents

# Installer les dépendances
pip3 install -r requirements.txt

# Configurer l'API Gemini
python3 setup_gemini_only.py
```

### Configuration API
1. Obtenir une clé API Google Gemini : [makersuite.google.com](https://makersuite.google.com)
2. Exécuter le script de configuration
3. Vérifier l'installation : `python3 test_gemini_direct.py`

## 📖 Utilisation

### Génération d'une Newsletter Complète
```bash
python3 main_complete_gemini.py
```

### Résultats
- **Prompt ultra-détaillé** : `output/newsletter_prompt_ultra_detailed_*.md`
- **Métadonnées** : `output/newsletter_metadata_ultra_detailed_*.json`
- **HTML généré** : `output/newsletter_complete_*.html`

### Workflow Automatisé
```bash
# Planification hebdomadaire
python3 automation/scheduler.py
```

## 🔧 Fonctionnalités

### ✅ Contraintes Temporelles
- **Données chiffrées** : Maximum 1 semaine
- **Contexte général** : Maximum 3 mois
- **Transparence** : Indication claire des sources et dates

### ✅ Contenu Généré par IA
- **Insights clés** : 5 points essentiels pour décideurs
- **Sections détaillées** : Vue d'ensemble, prix, stockage, géopolitique
- **Métriques** : Prix TTF, électricité, niveaux de stockage
- **Graphiques** : Données pour Chart.js

### ✅ Qualité Professionnelle
- **Validation** : Contrôle qualité automatique
- **Sources** : APIs officielles et vérifiées
- **Design** : Template moderne et responsive
- **Accessibilité** : Conforme WCAG 2.1 AA

## 📊 Exemple de Sortie

### Prompt Ultra-Détaillé
Le système génère un prompt de 300+ lignes incluant :
- Instructions HTML/CSS complètes
- Données précises pour graphiques
- Palette de couleurs et typographie
- Checklist de validation

### Newsletter HTML
- Design responsive moderne
- Graphiques interactifs Chart.js
- Indicateurs de fraîcheur des données
- Compatible email clients

## 🛠️ Structure du Projet

```
energy-newsletter-agents/
├── agents/                 # Agents IA spécialisés
│   ├── base_agent.py      # Classe de base
│   ├── writer_gemini.py   # Rédacteur avec Gemini
│   ├── designer_gemini.py # Designer avec Gemini
│   └── project_lead_gemini.py # Validation avec Gemini
├── core/                  # Logique métier
│   └── workflow_complete_gemini.py # Workflow principal
├── config/               # Configuration
├── automation/           # Scripts d'automatisation
├── tests/               # Tests unitaires
├── output/              # Fichiers générés
├── main_complete_gemini.py # Point d'entrée principal
└── requirements.txt     # Dépendances Python
```

## 🔐 Sécurité

- **Clés API** : Stockées dans `.env` (non commité)
- **Données sensibles** : Exclues du repository
- **APIs publiques** : Utilisation d'APIs officielles uniquement

## 📈 Roadmap

- [ ] Intégration Google Sheets pour coordination
- [ ] APIs réelles pour données énergétiques
- [ ] Système d'envoi email automatisé
- [ ] Dashboard de monitoring
- [ ] Support multi-langues

## 🤝 Contribution

1. Fork le projet
2. Créer une branche feature (`git checkout -b feature/AmazingFeature`)
3. Commit les changements (`git commit -m 'Add AmazingFeature'`)
4. Push vers la branche (`git push origin feature/AmazingFeature`)
5. Ouvrir une Pull Request

## 📄 Licence

Ce projet est sous licence MIT. Voir le fichier `LICENSE` pour plus de détails.

## 📞 Support

- **Documentation** : `DOCUMENTATION_FINALE.md`
- **Guide Gemini** : `GUIDE_GEMINI_RAPIDE.md`
- **Configuration API** : `GUIDE_CONFIGURATION_API.md`

## 🎉 Remerciements

- Google Gemini pour l'IA
- APIs publiques européennes pour les données
- Chart.js pour les graphiques interactifs

---

**Généré avec ❤️ par l'IA Gemini | Modèle : gemini-1.5-flash** 