from agents import ManagerAgent, ProjectLeadAgent, WriterAgent, DesignerAgent, AgentRole
from typing import Dict, Any, List
import logging
import time
import json

class NewsletterWorkflow:
    def __init__(self):
        self.manager = ManagerAgent()
        self.project_lead = ProjectLeadAgent()
        self.writer = WriterAgent()
        self.designer = DesignerAgent()
        
        # Configuration du logging
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        self.logger = logging.getLogger("NewsletterWorkflow")
        
        # Initialiser l'équipe
        self._initialize_team()
        
    def _initialize_team(self):
        """Initialise l'équipe d'agents"""
        self.manager.add_team_member(AgentRole.PROJECT_LEAD)
        self.manager.add_team_member(AgentRole.WRITER)
        self.manager.add_team_member(AgentRole.DESIGNER)
        
        self.logger.info("Équipe d'agents initialisée")
    
    def create_newsletter(self, project_name: str = "Newsletter Énergétique Hebdomadaire") -> Dict[str, Any]:
        """Crée une newsletter complète"""
        self.logger.info(f"Début de la création de la newsletter: {project_name}")
        
        # Étape 1: Créer le projet
        requirements = {
            "audience": "clients_grands_comptes_save",
            "frequency": "hebdomadaire",
            "focus": "fondamentaux_marche_energetique",
            "fundamentals": [
                "offre_demande",
                "moyens_production",
                "niveaux_stockage", 
                "flux_interpays",
                "maintenances",
                "evenements_geopolitiques"
            ]
        }
        
        project_id = self.manager.create_newsletter_project(project_name, requirements)
        
        # Étape 2: Créer les tâches
        tasks = self.manager.create_project_tasks(project_id)
        
        # Étape 3: Exécuter le workflow
        workflow_result = self._execute_workflow(tasks, project_id)
        
        return {
            "project_id": project_id,
            "project_name": project_name,
            "status": "completed",
            "result": workflow_result,
            "timestamp": time.time()
        }
    
    def _execute_workflow(self, tasks: List, project_id: str) -> Dict[str, Any]:
        """Exécute le workflow complet"""
        self.logger.info("Début de l'exécution du workflow")
        
        workflow_data = {
            "research_data": None,
            "content": None,
            "design": None,
            "html_prompt": None,
            "validation_results": []
        }
        
        # Étape 1: Recherche et analyse (Writer)
        self.logger.info("Étape 1: Recherche et analyse des données")
        research_task = next(task for task in tasks if "recherche" in task.title.lower())
        self.writer.receive_task(research_task)
        research_result = self.writer.work_cycle()
        workflow_data["research_data"] = research_task.metadata.get("research_data")
        
        # Étape 2: Rédaction du contenu (Writer)
        self.logger.info("Étape 2: Rédaction du contenu")
        writing_task = next(task for task in tasks if "rédaction" in task.title.lower())
        self.writer.receive_task(writing_task)
        writing_result = self.writer.work_cycle()
        workflow_data["content"] = writing_task.metadata.get("content")
        
        # Étape 3: Validation du contenu (Project Lead)
        self.logger.info("Étape 3: Validation du contenu")
        validation_task = next(task for task in tasks if "validation" in task.title.lower() and "contenu" in task.title.lower())
        self.project_lead.receive_task(validation_task)
        validation_result = self.project_lead.work_cycle()
        workflow_data["validation_results"].append(validation_result)
        
        # Étape 4: Conception du design (Designer)
        self.logger.info("Étape 4: Conception du design")
        design_task = next(task for task in tasks if "design" in task.title.lower())
        design_task.metadata = {"content": workflow_data["content"]}
        self.designer.receive_task(design_task)
        design_result = self.designer.work_cycle()
        workflow_data["design"] = design_task.metadata.get("design")
        workflow_data["html_prompt"] = design_task.metadata.get("html_prompt")
        
        # Étape 5: Validation finale (Project Lead)
        self.logger.info("Étape 5: Validation finale")
        final_validation_task = next(task for task in tasks if "finale" in task.title.lower())
        self.project_lead.receive_task(final_validation_task)
        final_validation_result = self.project_lead.work_cycle()
        workflow_data["validation_results"].append(final_validation_result)
        
        self.logger.info("Workflow terminé avec succès")
        return workflow_data
    
    def get_workflow_status(self, project_id: str) -> Dict[str, Any]:
        """Récupère le statut du workflow"""
        if project_id in self.manager.projects:
            project = self.manager.projects[project_id]
            tasks = project.get("tasks", [])
            
            completed_tasks = sum(1 for task in tasks if task.status.value == "completed")
            total_tasks = len(tasks)
            
            return {
                "project_id": project_id,
                "status": project["status"],
                "progress": f"{completed_tasks}/{total_tasks}",
                "completion_percentage": (completed_tasks / total_tasks * 100) if total_tasks > 0 else 0
            }
        else:
            return {"error": "Projet non trouvé"}
    
    def save_workflow_output(self, workflow_data: Dict[str, Any], output_dir: str = "output") -> str:
        """Sauvegarde les résultats du workflow"""
        import os
        
        # Créer le répertoire de sortie s'il n'existe pas
        os.makedirs(output_dir, exist_ok=True)
        
        timestamp = time.strftime("%Y%m%d_%H%M%S")
        
        # Sauvegarder le prompt HTML
        if workflow_data.get("html_prompt"):
            html_file = os.path.join(output_dir, f"newsletter_prompt_{timestamp}.html")
            with open(html_file, 'w', encoding='utf-8') as f:
                f.write(workflow_data["html_prompt"])
            self.logger.info(f"Prompt HTML sauvegardé: {html_file}")
        
        # Sauvegarder les métadonnées
        metadata_file = os.path.join(output_dir, f"newsletter_metadata_{timestamp}.json")
        metadata = {
            "content": workflow_data.get("content"),
            "design": workflow_data.get("design"),
            "validation_results": workflow_data.get("validation_results"),
            "timestamp": timestamp
        }
        
        with open(metadata_file, 'w', encoding='utf-8') as f:
            json.dump(metadata, f, indent=2, ensure_ascii=False)
        self.logger.info(f"Métadonnées sauvegardées: {metadata_file}")
        
        return output_dir 