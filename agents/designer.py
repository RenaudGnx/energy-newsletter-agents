from .base_agent import BaseAgent, AgentRole, Task, TaskStatus
from typing import Dict, Any, List
import time

class DesignerAgent(BaseAgent):
    def __init__(self, name: str = "Designer"):
        super().__init__(AgentRole.DESIGNER, name)
        self.templates: Dict[str, Dict[str, Any]] = {
            "modern_professional": {
                "colors": {"primary": "#1a73e8", "secondary": "#34a853", "accent": "#ea4335"},
                "fonts": {"heading": "Roboto", "body": "Open Sans"},
                "layout": "responsive_grid"
            },
            "simple_clean": {
                "colors": {"primary": "#2c3e50", "secondary": "#3498db", "accent": "#e74c3c"},
                "fonts": {"heading": "Montserrat", "body": "Lato"},
                "layout": "single_column"
            }
        }
        self.color_palettes: Dict[str, List[str]] = {
            "energy_blue": ["#1a73e8", "#4285f4", "#5f9ea0", "#87ceeb"],
            "nature_green": ["#34a853", "#4caf50", "#8bc34a", "#cddc39"],
            "warm_orange": ["#ff9800", "#ff5722", "#ff7043", "#ffab91"]
        }
        
    def create_newsletter_design(self, content: Dict[str, Any], template_name: str = "modern_professional") -> Dict[str, Any]:
        """Crée le design de la newsletter"""
        self.logger.info("Début de la création du design de la newsletter")
        
        template = self.templates.get(template_name, self.templates["modern_professional"])
        
        design = {
            "template": template_name,
            "color_scheme": template["colors"],
            "typography": template["fonts"],
            "layout": template["layout"],
            "sections": [],
            "graphs": [],
            "responsive_design": True,
            "accessibility": {
                "high_contrast": True,
                "alt_text": True,
                "keyboard_navigation": True,
                "screen_reader_support": True
            }
        }
        
        # Créer le design pour chaque section
        for section in content.get("sections", []):
            section_design = self._design_section(section, template)
            design["sections"].append(section_design)
        
        # Créer les graphiques
        if "graphs" in content:
            for graph in content["graphs"]:
                graph_design = self._design_graph(graph, template)
                design["graphs"].append(graph_design)
        
        self.logger.info(f"Design créé avec {len(design['sections'])} sections et {len(design['graphs'])} graphiques")
        return design
    
    def generate_html_prompt(self, content: Dict[str, Any], design: Dict[str, Any]) -> str:
        """Génère le prompt ultra-détaillé pour le développeur HTML"""
        self.logger.info("Génération du prompt HTML ultra-détaillé")
        
        prompt = f"""
PROMPT ULTRA-DÉTAILLÉ POUR DÉVELOPPEUR HTML - NEWSLETTER ÉNERGÉTIQUE EUROPÉENNE

OBJECTIF PRINCIPAL :
Créer une newsletter HTML responsive et professionnelle pour les clients de Save (grands comptes) 
spécialisée dans l'analyse des fondamentaux du marché énergétique européen (gaz et électricité).

CONTEXTE ET AUDIENCE :
- Public cible : Clients grands comptes de Save avec connaissances de base des marchés énergétiques
- Fréquence : Newsletter hebdomadaire
- Objectif : Fournir une analyse claire et actionable des fondamentaux impactant la volatilité des prix
- Contrainte : Une seule interaction avec le manager, puis autonomie complète des agents

FONDAMENTAUX À COUVRIR :
1. Offre et demande énergétique
2. Moyens de production en activité
3. Niveaux de stockage
4. Flux entre pays européens
5. Maintenances sur les moyens de production
6. Événements géopolitiques impactant les prix

STRUCTURE HTML REQUISE :

<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{content.get('title', 'Newsletter Énergétique Européenne')}</title>
    
    <!-- POLICES GOOGLE FONTS -->
    <link href="https://fonts.googleapis.com/css2?family=Roboto:wght@300;400;500;700&family=Open+Sans:wght@300;400;600&display=swap" rel="stylesheet">
    
    <!-- CSS RESPONSIVE ET MODERNE -->
    <style>
        /* RESET ET BASE */
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        body {{ font-family: 'Open Sans', sans-serif; line-height: 1.6; color: #333; background-color: #f8f9fa; }}
        
        /* CONTAINER PRINCIPAL */
        .newsletter-container {{ max-width: 800px; margin: 0 auto; background: white; box-shadow: 0 4px 6px rgba(0,0,0,0.1); }}
        
        /* HEADER */
        .header {{ background: linear-gradient(135deg, {design['color_scheme']['primary']}, {design['color_scheme']['secondary']}); 
                 color: white; padding: 40px 30px; text-align: center; }}
        .header h1 {{ font-family: 'Roboto', sans-serif; font-size: 2.5rem; font-weight: 700; margin-bottom: 10px; }}
        .header .subtitle {{ font-size: 1.1rem; opacity: 0.9; }}
        
        /* INSIGHTS CLÉS */
        .key-insights {{ background: #f8f9fa; padding: 30px; border-left: 4px solid {design['color_scheme']['accent']}; margin: 20px 0; }}
        .key-insights h2 {{ color: {design['color_scheme']['primary']}; margin-bottom: 20px; font-family: 'Roboto', sans-serif; }}
        .key-insights ul {{ list-style: none; }}
        .key-insights li {{ padding: 8px 0; position: relative; padding-left: 25px; }}
        .key-insights li:before {{ content: "✓"; color: {design['color_scheme']['secondary']}; font-weight: bold; position: absolute; left: 0; }}
        
        /* SECTIONS DE CONTENU */
        .content-section {{ padding: 30px; border-bottom: 1px solid #eee; }}
        .content-section:last-child {{ border-bottom: none; }}
        .content-section h2 {{ color: {design['color_scheme']['primary']}; font-family: 'Roboto', sans-serif; font-size: 1.8rem; margin-bottom: 20px; }}
        .content-section p {{ margin-bottom: 15px; font-size: 1rem; }}
        
        /* MÉTRIQUES ET KPI */
        .metrics-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 20px; margin: 20px 0; }}
        .metric-card {{ background: #f8f9fa; padding: 20px; border-radius: 8px; text-align: center; border-left: 4px solid {design['color_scheme']['secondary']}; }}
        .metric-value {{ font-size: 2rem; font-weight: bold; color: {design['color_scheme']['primary']}; }}
        .metric-label {{ font-size: 0.9rem; color: #666; margin-top: 5px; }}
        
        /* GRAPHIQUES */
        .graph-container {{ margin: 30px 0; padding: 20px; background: white; border-radius: 8px; box-shadow: 0 2px 4px rgba(0,0,0,0.1); }}
        .graph-title {{ font-family: 'Roboto', sans-serif; font-size: 1.3rem; color: {design['color_scheme']['primary']}; margin-bottom: 15px; }}
        .graph-placeholder {{ background: #f0f0f0; height: 300px; display: flex; align-items: center; justify-content: center; border-radius: 4px; color: #666; }}
        
        /* CTA ET FOOTER */
        .cta-section {{ background: {design['color_scheme']['primary']}; color: white; padding: 40px 30px; text-align: center; }}
        .cta-button {{ display: inline-block; background: {design['color_scheme']['accent']}; color: white; padding: 15px 30px; text-decoration: none; border-radius: 5px; font-weight: bold; margin-top: 20px; transition: background 0.3s; }}
        .cta-button:hover {{ background: #d32f2f; }}
        
        .footer {{ background: #2c3e50; color: white; padding: 30px; text-align: center; font-size: 0.9rem; }}
        .footer .sources {{ margin-top: 15px; opacity: 0.8; }}
        
        /* RESPONSIVE DESIGN */
        @media (max-width: 768px) {{
            .header h1 {{ font-size: 2rem; }}
            .content-section {{ padding: 20px; }}
            .metrics-grid {{ grid-template-columns: 1fr; }}
            .header, .content-section, .cta-section, .footer {{ padding-left: 20px; padding-right: 20px; }}
        }}
        
        /* ACCESSIBILITÉ */
        .sr-only {{ position: absolute; width: 1px; height: 1px; padding: 0; margin: -1px; overflow: hidden; clip: rect(0,0,0,0); border: 0; }}
        [tabindex]:focus {{ outline: 2px solid {design['color_scheme']['accent']}; outline-offset: 2px; }}
    </style>
</head>
<body>
    <div class="newsletter-container">
        <!-- HEADER -->
        <header class="header">
            <h1>Newsletter Énergétique Européenne</h1>
            <p class="subtitle">Analyse des fondamentaux du marché - Semaine du {time.strftime('%d/%m/%Y')}</p>
        </header>
        
        <!-- INSIGHTS CLÉS -->
        <section class="key-insights">
            <h2>Points Clés de la Semaine</h2>
            <ul>
"""
        
        # Ajouter les insights clés
        for insight in content.get("key_insights", []):
            prompt += f"                <li>{insight}</li>\n"
        
        prompt += """            </ul>
        </section>
        
        <!-- SECTIONS DE CONTENU -->
"""
        
        # Ajouter chaque section de contenu
        for i, section in enumerate(content.get("sections", [])):
            prompt += f"""
        <section class="content-section">
            <h2>{section.get('title', 'Section')}</h2>
            <p>{section.get('content', '').strip()}</p>
"""
            
            # Ajouter les métriques si disponibles
            if "key_metrics" in section:
                prompt += '            <div class="metrics-grid">\n'
                for metric_name, metric_value in section["key_metrics"].items():
                    prompt += f'                <div class="metric-card">\n'
                    prompt += f'                    <div class="metric-value">{metric_value}</div>\n'
                    prompt += f'                    <div class="metric-label">{metric_name.replace("_", " ").title()}</div>\n'
                    prompt += f'                </div>\n'
                prompt += '            </div>\n'
            
            prompt += "        </section>\n"
        
        # Ajouter les graphiques
        if content.get("graphs"):
            prompt += """
        <!-- GRAPHIQUES -->
"""
            for graph in content["graphs"]:
                prompt += f"""
        <section class="graph-container">
            <h3 class="graph-title">{graph.get('title', 'Graphique')}</h3>
            <div class="graph-placeholder">
                [GRAPHIQUE: {graph.get('type', 'line_chart')} - {graph.get('source', 'Source')}]
                <br>Unité: {graph.get('unit', 'N/A')}
            </div>
        </section>
"""
        
        prompt += f"""
        <!-- CTA -->
        <section class="cta-section">
            <h2>Besoin d'une analyse personnalisée ?</h2>
            <p>Notre équipe d'experts est disponible pour vous accompagner dans vos décisions énergétiques.</p>
            <a href="#" class="cta-button" tabindex="0">Contactez nos experts</a>
        </section>
        
        <!-- FOOTER -->
        <footer class="footer">
            <p>Newsletter générée automatiquement par le système d'agents IA de Save</p>
            <p class="sources">Sources : {', '.join(content.get('data_sources', []))}</p>
            <p>Dernière mise à jour : {time.strftime('%d/%m/%Y à %H:%M')}</p>
        </footer>
    </div>
</body>
</html>
"""

        self.logger.info("Prompt HTML ultra-détaillé généré avec succès")
        return prompt
    
    def work_cycle(self) -> Dict[str, Any]:
        """Cycle de travail du Designer"""
        self.logger.info("Début du cycle de travail du Designer")
        
        pending_tasks = self.get_pending_tasks()
        completed_tasks = 0
        
        for task in pending_tasks:
            self.logger.info(f"Traitement de la tâche: {task.title}")
            
            if "design" in task.title.lower():
                # Créer le design
                if task.metadata and "content" in task.metadata:
                    design = self.create_newsletter_design(task.metadata["content"])
                    task.metadata["design"] = design
                    
                    # Générer le prompt HTML
                    html_prompt = self.generate_html_prompt(task.metadata["content"], design)
                    task.metadata["html_prompt"] = html_prompt
                    
                    task.status = TaskStatus.COMPLETED
                    completed_tasks += 1
                else:
                    self.logger.warning("Aucun contenu disponible pour la création du design")
                    task.status = TaskStatus.FAILED
        
        return {
            "pending_tasks": len(pending_tasks),
            "completed_tasks": completed_tasks,
            "templates_available": len(self.templates)
        }
    
    def _design_section(self, section: Dict[str, Any], template: Dict[str, Any]) -> Dict[str, Any]:
        """Conçoit le design d'une section"""
        return {
            "title": section.get("title", ""),
            "layout": "standard",
            "typography": {
                "heading": template["fonts"]["heading"],
                "body": template["fonts"]["body"]
            },
            "colors": template["colors"],
            "has_metrics": "key_metrics" in section,
            "has_graph": "graph_data" in section
        }
    
    def _design_graph(self, graph: Dict[str, Any], template: Dict[str, Any]) -> Dict[str, Any]:
        """Conçoit le design d'un graphique"""
        return {
            "type": graph.get("type", "line_chart"),
            "title": graph.get("title", ""),
            "colors": template["colors"],
            "responsive": True,
            "interactive": True,
            "export_formats": ["PNG", "SVG"]
        } 