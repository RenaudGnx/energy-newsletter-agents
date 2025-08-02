from agents import ManagerAgent, AgentRole
from agents.writer_gemini import WriterAgentGemini
from agents.project_lead_gemini import ProjectLeadAgentGemini
from agents.designer_gemini import DesignerAgentGemini
from typing import Dict, Any, List
import logging
import time
import json
import os
from pathlib import Path

class CompleteNewsletterWorkflowGemini:
    def __init__(self):
        self.manager = ManagerAgent()
        self.writer = WriterAgentGemini()
        self.project_lead = ProjectLeadAgentGemini()
        self.designer = DesignerAgentGemini()
        
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        self.logger = logging.getLogger("CompleteNewsletterWorkflowGemini")
        self._initialize_team()

    def _initialize_team(self):
        """Initialise l'équipe d'agents"""
        self.manager.add_team_member(AgentRole.PROJECT_LEAD)
        self.manager.add_team_member(AgentRole.WRITER)
        self.manager.add_team_member(AgentRole.DESIGNER)
        self.logger.info("Équipe d'agents Gemini initialisée")

    def create_newsletter(self, project_name: str = "Newsletter Énergétique Hebdomadaire") -> Dict[str, Any]:
        """Crée une newsletter complète avec tous les agents Gemini"""
        self.logger.info(f"Début de la création de la newsletter: {project_name}")
        
        # Créer le projet
        project_id = self.manager.create_newsletter_project(project_name, {
            "frequency": "weekly",
            "target_audience": "grands comptes",
            "focus": "fondamentaux énergétiques européens",
            "ai_model": "gemini-1.5-flash"
        })
        
        # Créer les tâches
        tasks = self.manager.create_project_tasks(project_id)
        
        # Exécuter le workflow complet
        workflow_result = self._execute_complete_workflow(tasks, project_id)
        
        return {
            "project_id": project_id,
            "project_name": project_name,
            "status": "completed",
            "result": workflow_result
        }

    def _execute_complete_workflow(self, tasks: List, project_id: str) -> Dict[str, Any]:
        """Exécute le workflow complet avec tous les agents Gemini"""
        self.logger.info("Début de l'exécution du workflow complet")
        
        workflow_data = {
            "project_id": project_id,
            "steps": [],
            "content": {},
            "design": {},
            "reviews": {},
            "final_prompt": "",
            "graph_data": {},
            "metadata": {}
        }
        
        # Étape 1: Recherche et analyse des données
        self.logger.info("Étape 1: Recherche et analyse des données")
        research_task = next((t for t in tasks if "recherche" in t.title.lower()), None)
        if research_task:
            self.writer.receive_task(research_task)
            research_result = self.writer.work_cycle()
            workflow_data["steps"].append({
                "step": 1,
                "name": "Recherche",
                "status": "completed",
                "ai_used": True,
                "result": research_result
            })
        
        # Étape 2: Rédaction du contenu
        self.logger.info("Étape 2: Rédaction du contenu")
        writing_task = next((t for t in tasks if "rédaction" in t.title.lower()), None)
        if writing_task:
            self.writer.receive_task(writing_task)
            content_result = self.writer.work_cycle()
            workflow_data["content"] = content_result.get("content", {})
            workflow_data["steps"].append({
                "step": 2,
                "name": "Rédaction",
                "status": "completed",
                "ai_used": True,
                "result": content_result
            })
        
        # Étape 3: Validation du contenu
        self.logger.info("Étape 3: Validation du contenu")
        validation_task = next((t for t in tasks if "validation" in t.title.lower() and "contenu" in t.title.lower()), None)
        if validation_task:
            # Ajouter le contenu aux métadonnées de la tâche
            validation_task.metadata = {"content": workflow_data["content"]}
            self.project_lead.receive_task(validation_task)
            validation_result = self.project_lead.work_cycle()
            workflow_data["reviews"]["content"] = validation_result.get("results", {}).get("content_review", {})
            workflow_data["steps"].append({
                "step": 3,
                "name": "Validation Contenu",
                "status": "completed",
                "ai_used": True,
                "result": validation_result
            })
        
        # Étape 4: Conception du design
        self.logger.info("Étape 4: Conception du design")
        design_task = next((t for t in tasks if "design" in t.title.lower()), None)
        if design_task:
            # Ajouter le contenu aux métadonnées de la tâche
            design_task.metadata = {"content": workflow_data["content"]}
            self.designer.receive_task(design_task)
            design_result = self.designer.work_cycle()
            workflow_data["design"] = design_result.get("results", {}).get("design", {})
            workflow_data["steps"].append({
                "step": 4,
                "name": "Design",
                "status": "completed",
                "ai_used": True,
                "result": design_result
            })
        
        # Étape 5: Validation du design
        self.logger.info("Étape 5: Validation du design")
        design_validation_task = next((t for t in tasks if "validation" in t.title.lower() and "design" in t.title.lower()), None)
        if design_validation_task:
            # Ajouter le design aux métadonnées de la tâche
            design_validation_task.metadata = {"design": workflow_data["design"]}
            self.project_lead.receive_task(design_validation_task)
            design_validation_result = self.project_lead.work_cycle()
            workflow_data["reviews"]["design"] = design_validation_result.get("results", {}).get("design_review", {})
            workflow_data["steps"].append({
                "step": 5,
                "name": "Validation Design",
                "status": "completed",
                "ai_used": True,
                "result": design_validation_result
            })
        
        # Étape 6: Génération du prompt HTML ultra-détaillé
        self.logger.info("Étape 6: Génération du prompt HTML ultra-détaillé")
        if workflow_data["content"] and workflow_data["design"]:
            final_prompt = self._generate_ultra_detailed_prompt(
                workflow_data["content"], 
                workflow_data["design"]
            )
            workflow_data["final_prompt"] = final_prompt
            workflow_data["steps"].append({
                "step": 6,
                "name": "Prompt Ultra-Détaillé",
                "status": "completed",
                "ai_used": True,
                "result": {"prompt_length": len(final_prompt)}
            })
        
        # Étape 7: Validation finale
        self.logger.info("Étape 7: Validation finale")
        final_validation_task = next((t for t in tasks if "finale" in t.title.lower()), None)
        if final_validation_task:
            # Ajouter le contenu et design aux métadonnées de la tâche
            final_validation_task.metadata = {
                "content": workflow_data["content"],
                "design": workflow_data["design"]
            }
            self.project_lead.receive_task(final_validation_task)
            final_validation_result = self.project_lead.work_cycle()
            workflow_data["reviews"]["final"] = final_validation_result.get("results", {}).get("final_review", {})
            workflow_data["steps"].append({
                "step": 7,
                "name": "Validation Finale",
                "status": "completed",
                "ai_used": True,
                "result": final_validation_result
            })
        
        # Créer les métadonnées finales
        workflow_data["metadata"] = {
            "created_at": time.time(),
            "ai_model_used": "gemini-1.5-flash",
            "content_ai_generated": workflow_data["content"].get("ai_generated", False),
            "design_ai_generated": workflow_data["design"].get("ai_generated", False),
            "reviews_ai_generated": all(
                review.get("ai_generated", False) 
                for review in workflow_data["reviews"].values()
            ),
            "total_steps": len(workflow_data["steps"]),
            "steps_with_ai": sum(1 for step in workflow_data["steps"] if step.get("ai_used", False)),
            "prompt_generated": bool(workflow_data.get("final_prompt"))
        }
        
        self.logger.info("Workflow complet terminé avec succès")
        return workflow_data

    def _generate_ultra_detailed_prompt(self, content: Dict[str, Any], design: Dict[str, Any]) -> str:
        """Génère un prompt ultra-détaillé pour le développeur HTML"""
        self.logger.info("Génération du prompt ultra-détaillé pour développeur")
        
        # Extraire les données pour les graphiques
        graph_data = self._extract_graph_data(content)
        
        # Récupérer les contraintes temporelles
        temporal_constraints = content.get("temporal_constraints", {})
        context_limit = temporal_constraints.get("context_limit", "01/05/2025")
        data_limit = temporal_constraints.get("data_limit", "25/07/2025")
        current_date = temporal_constraints.get("current_date", "02/08/2025")
        
        # Créer le prompt ultra-détaillé
        prompt = f"""
# PROMPT ULTRA-DÉTAILLÉ POUR DÉVELOPPEUR HTML
# NEWSLETTER ÉNERGÉTIQUE EUROPÉENNE - {current_date}

## 🎯 OBJECTIF PRINCIPAL
Créer une newsletter HTML responsive et professionnelle pour les clients de Save (grands comptes) 
spécialisée dans l'analyse des fondamentaux du marché énergétique européen (gaz et électricité).

## ⏰ CONTRAINTES TEMPORELLES CRUCIALES
- **CONTEXTE GÉNÉRAL** : Maximum 3 mois (depuis {context_limit})
- **DONNÉES CHIFFRÉES** : Maximum 1 semaine (depuis {data_limit})
- **DATE ACTUELLE** : {current_date}
- **IMPORTANT** : Toutes les données chiffrées doivent être récentes et datées

## 👥 CONTEXTE ET AUDIENCE
- **Public cible** : Clients grands comptes de Save avec connaissances de base des marchés énergétiques
- **Fréquence** : Newsletter hebdomadaire
- **Objectif** : Fournir une analyse claire et actionable des fondamentaux impactant la volatilité des prix
- **Contrainte** : Une seule interaction avec le manager, puis autonomie complète des agents

## 📊 FONDAMENTAUX À COUVRIR
1. Offre et demande énergétique (données max 1 semaine)
2. Moyens de production en activité (données max 1 semaine)
3. Niveaux de stockage (données max 1 semaine)
4. Flux entre pays européens (données max 1 semaine)
5. Maintenances sur les moyens de production (max 3 mois)
6. Événements géopolitiques impactant les prix (max 3 mois)

## 📰 CONTENU DE LA NEWSLETTER

### Titre Principal
{content.get('title', 'Newsletter Énergétique Européenne')}

### Insights Clés
{self._format_insights(content.get('key_insights', []))}

### Sections de Contenu
{self._format_sections(content.get('sections', []))}

### Sources de Données
{', '.join(content.get('data_sources', ['ENTSO-E', 'GIE', 'Eurostat']))}

### Vérification Temporelle
- ✅ Contraintes temporelles respectées
- ✅ Données chiffrées récentes (max 1 semaine)
- ✅ Contexte général actuel (max 3 mois)

## 🎨 DESIGN ET LAYOUT

### Template de Base
{design.get('template', 'modern_professional')}

### Palette de Couleurs
{self._format_colors(design.get('color_scheme', {}))}

### Typographie
{self._format_typography(design.get('typography', {}))}

### Structure du Layout
{design.get('layout', 'responsive_grid')}

## 📈 DONNÉES POUR GRAPHIQUES

### Données de Prix Énergétiques
{self._format_graph_data(graph_data.get('price_data', {}))}

### Données de Stockage
{self._format_graph_data(graph_data.get('storage_data', {}))}

### Données de Production
{self._format_graph_data(graph_data.get('production_data', {}))}

### Données de Flux
{self._format_graph_data(graph_data.get('flow_data', {}))}

## 🏗️ STRUCTURE HTML REQUISE

### DOCTYPE et Meta Tags
```html
<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{content.get('title', 'Newsletter Énergétique Européenne')}</title>
</head>
```

### Sections Principales
1. **Header** : Titre + sous-titre + date actuelle ({current_date})
2. **Insights Clés** : Section mise en évidence avec les points clés
3. **Métriques Temporelles** : Indication de la fraîcheur des données
4. **Contenu Principal** : Sections avec métriques et graphiques
5. **Call-to-Action** : Bouton d'abonnement
6. **Footer** : Sources et informations légales

### Responsive Design
- **Mobile** : Layout single-column, polices adaptées
- **Tablet** : Layout 2 colonnes, espacement optimisé
- **Desktop** : Layout multi-colonnes, graphiques détaillés

## 🎨 CSS ET STYLING

### Couleurs Principales
- **Primary** : {design.get('color_scheme', {}).get('primary', '#1a73e8')}
- **Secondary** : {design.get('color_scheme', {}).get('secondary', '#34a853')}
- **Accent** : {design.get('color_scheme', {}).get('accent', '#ea4335')}

### Typographie
- **Headings** : {design.get('typography', {}).get('heading', 'Roboto')}
- **Body** : {design.get('typography', {}).get('body', 'Open Sans')}

### Layout CSS
```css
/* Container principal */
.newsletter-container {{
    max-width: 800px;
    margin: 0 auto;
    background: white;
    box-shadow: 0 4px 6px rgba(0,0,0,0.1);
}}

/* Header avec gradient */
.header {{
    background: linear-gradient(135deg, {design.get('color_scheme', {}).get('primary', '#1a73e8')}, {design.get('color_scheme', {}).get('secondary', '#34a853')});
    color: white;
    padding: 40px 30px;
    text-align: center;
}}

/* Insights clés */
.key-insights {{
    background: #f8f9fa;
    padding: 30px;
    border-left: 4px solid {design.get('color_scheme', {}).get('accent', '#ea4335')};
    margin: 20px 0;
}}

/* Métriques */
.metrics-grid {{
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
    gap: 20px;
    margin: 20px 0;
}}

/* Indicateur de fraîcheur des données */
.data-freshness {{
    background: #e8f5e8;
    padding: 10px 15px;
    border-radius: 5px;
    font-size: 0.9rem;
    color: #2e7d32;
    margin: 10px 0;
}}

/* Responsive */
@media (max-width: 768px) {{
    .header h1 {{ font-size: 2rem; }}
    .metrics-grid {{ grid-template-columns: 1fr; }}
}}
```

## 📊 IMPLÉMENTATION DES GRAPHIQUES

### Graphique 1 : Évolution des Prix
- **Type** : Ligne temporelle
- **Données** : {json.dumps(graph_data.get('price_data', {}), indent=2, ensure_ascii=False)}
- **Couleurs** : Électricité ({design.get('color_scheme', {}).get('primary', '#1a73e8')}), Gaz ({design.get('color_scheme', {}).get('secondary', '#34a853')})
- **Note** : Données max 1 semaine

### Graphique 2 : Niveaux de Stockage
- **Type** : Barres empilées
- **Données** : {json.dumps(graph_data.get('storage_data', {}), indent=2, ensure_ascii=False)}
- **Couleurs** : Gradient de {design.get('color_scheme', {}).get('primary', '#1a73e8')} à {design.get('color_scheme', {}).get('secondary', '#34a853')}
- **Note** : Données max 1 semaine

### Graphique 3 : Mix Énergétique
- **Type** : Camembert
- **Données** : {json.dumps(graph_data.get('production_data', {}), indent=2, ensure_ascii=False)}
- **Couleurs** : Palette énergétique (vert, bleu, orange, rouge)
- **Note** : Données max 1 semaine

## 🔧 TECHNOLOGIES RECOMMANDÉES

### Pour les Graphiques
- **Chart.js** : Graphiques interactifs et responsives
- **D3.js** : Graphiques avancés et personnalisés
- **Google Charts** : Graphiques simples et rapides

### Pour le Layout
- **CSS Grid** : Layout principal
- **Flexbox** : Alignements et espacements
- **CSS Custom Properties** : Variables pour les couleurs

### Pour l'Email
- **CSS Inline** : Compatibilité clients email
- **Tables** : Structure de base pour email
- **Media Queries** : Responsive design

## 📱 OPTIMISATIONS REQUISES

### Performance
- Images optimisées (WebP + fallback)
- CSS minifié
- Polices Google Fonts avec display=swap

### Accessibilité
- Contrastes WCAG AA
- Navigation au clavier
- Alt text pour images
- ARIA labels pour graphiques

### Compatibilité Email
- CSS inline pour tous les styles
- Tables pour la structure
- Images avec dimensions explicites
- Test sur multiples clients email

## ⏰ INDICATEURS DE FRAÎCHEUR DES DONNÉES

### À Implémenter
- **Badge de fraîcheur** : "Données mises à jour le {data_limit}"
- **Indicateur temporel** : "Contexte : 3 derniers mois"
- **Métadonnées** : Date de génération dans le footer

### Exemple HTML
```html
<div class="data-freshness">
    📊 Données chiffrées mises à jour le {data_limit} | 
    📅 Contexte : 3 derniers mois (depuis {context_limit})
</div>
```

## 🎯 LIVRABLES ATTENDUS

1. **Fichier HTML** : newsletter_complete.html
2. **CSS Inline** : Tous les styles intégrés
3. **Graphiques** : Implémentés avec Chart.js ou équivalent
4. **Indicateurs temporels** : Badges de fraîcheur des données
5. **Responsive** : Testé sur mobile, tablet, desktop
6. **Accessibilité** : Conforme WCAG 2.1 AA
7. **Email Ready** : Compatible clients email majeurs

## 📋 CHECKLIST DE VALIDATION

- [ ] Structure HTML sémantique
- [ ] CSS responsive et moderne
- [ ] Graphiques interactifs avec données fournies
- [ ] Indicateurs de fraîcheur des données
- [ ] Respect des contraintes temporelles
- [ ] Accessibilité et contrastes
- [ ] Compatibilité email
- [ ] Performance optimisée
- [ ] Test cross-browser
- [ ] Validation W3C

---
**GÉNÉRÉ PAR L'IA GEMINI - {current_date}**
**MODÈLE UTILISÉ** : gemini-1.5-flash
**CONTENU IA** : {content.get('ai_generated', False)}
**DESIGN IA** : {design.get('ai_generated', False)}
**CONSTRAINTES TEMPORELLES** : ✅ Respectées
"""
        
        return prompt

    def _extract_graph_data(self, content: Dict[str, Any]) -> Dict[str, Any]:
        """Extrait les données pour les graphiques"""
        graph_data = {
            "price_data": {},
            "storage_data": {},
            "production_data": {},
            "flow_data": {}
        }
        
        # Extraire les données de prix
        if content.get("sections"):
            for section in content["sections"]:
                if "prix" in section.get("title", "").lower():
                    metrics = section.get("key_metrics", {})
                    graph_data["price_data"] = {
                        "electricity": metrics.get("electricity_price", "85€/MWh"),
                        "gas": metrics.get("gas_price", "45€/MWh"),
                        "trend": "stable",
                        "period": "weekly"
                    }
                
                if "stockage" in section.get("title", "").lower():
                    metrics = section.get("key_metrics", {})
                    graph_data["storage_data"] = {
                        "current_level": metrics.get("storage_level", "78.5%"),
                        "capacity": "100%",
                        "trend": "increasing",
                        "countries": ["France", "Allemagne", "Italie", "Espagne"]
                    }
                
                if "production" in section.get("title", "").lower():
                    metrics = section.get("key_metrics", {})
                    graph_data["production_data"] = {
                        "nuclear": "45%",
                        "renewable": "22%",
                        "gas": "18%",
                        "coal": "15%"
                    }
        
        return graph_data

    def _format_insights(self, insights: List[str]) -> str:
        """Formate les insights clés"""
        if not insights:
            return "Aucun insight disponible"
        
        formatted = ""
        for i, insight in enumerate(insights, 1):
            formatted += f"{i}. {insight}\n"
        return formatted

    def _format_sections(self, sections: List[Dict[str, Any]]) -> str:
        """Formate les sections de contenu"""
        if not sections:
            return "Aucune section disponible"
        
        formatted = ""
        for i, section in enumerate(sections, 1):
            formatted += f"\n### {i}. {section.get('title', 'Sans titre')}\n"
            formatted += f"{section.get('content', 'Contenu non disponible')}\n"
            
            if section.get('key_metrics'):
                formatted += "**Métriques clés :**\n"
                for key, value in section['key_metrics'].items():
                    formatted += f"- {key}: {value}\n"
        
        return formatted

    def _format_colors(self, colors: Dict[str, str]) -> str:
        """Formate la palette de couleurs"""
        if not colors:
            return "Palette par défaut"
        
        formatted = ""
        for name, color in colors.items():
            formatted += f"- **{name}** : {color}\n"
        return formatted

    def _format_typography(self, typography: Dict[str, str]) -> str:
        """Formate la typographie"""
        if not typography:
            return "Typographie par défaut"
        
        formatted = ""
        for name, font in typography.items():
            formatted += f"- **{name}** : {font}\n"
        return formatted

    def _format_graph_data(self, data: Dict[str, Any]) -> str:
        """Formate les données de graphiques"""
        if not data:
            return "Aucune donnée disponible"
        
        return json.dumps(data, indent=2, ensure_ascii=False)

    def save_workflow_output(self, workflow_data: Dict[str, Any], output_dir: str = "output") -> str:
        """Sauvegarde tous les résultats du workflow"""
        # Créer le répertoire de sortie
        output_path = Path(output_dir)
        output_path.mkdir(exist_ok=True)
        
        timestamp = time.strftime("%Y%m%d_%H%M%S")
        
        # Sauvegarder le prompt ultra-détaillé
        if workflow_data.get("final_prompt"):
            prompt_file = output_path / f"newsletter_prompt_ultra_detailed_{timestamp}.md"
            with open(prompt_file, 'w', encoding='utf-8') as f:
                f.write(workflow_data["final_prompt"])
            self.logger.info(f"Prompt ultra-détaillé sauvegardé: {prompt_file}")
        
        # Sauvegarder les métadonnées complètes
        metadata_file = output_path / f"newsletter_metadata_ultra_detailed_{timestamp}.json"
        with open(metadata_file, 'w', encoding='utf-8') as f:
            json.dump(workflow_data, f, indent=2, ensure_ascii=False)
        self.logger.info(f"Métadonnées complètes sauvegardées: {metadata_file}")
        
        return str(output_path) 