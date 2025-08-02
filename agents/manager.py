from .base_agent import BaseAgent, AgentRole, Task, TaskStatus
from typing import Dict, Any, List
import uuid
import time

class ManagerAgent(BaseAgent):
    def __init__(self, name: str = "Manager"):
        super().__init__(AgentRole.MANAGER, name)
        self.team_members: List[AgentRole] = []
        self.projects: Dict[str, Dict[str, Any]] = {}
        
    def add_team_member(self, agent_role: AgentRole):
        """Ajoute un membre à l'équipe"""
        if agent_role not in self.team_members:
            self.team_members.append(agent_role)
            self.logger.info(f"Membre ajouté à l'équipe: {agent_role.value}")
    
    def create_newsletter_project(self, project_name: str, requirements: Dict[str, Any]) -> str:
        """Crée un nouveau projet de newsletter"""
        project_id = str(uuid.uuid4())
        self.projects[project_id] = {
            "name": project_name,
            "requirements": requirements,
            "status": "created",
            "tasks": [],
            "created_at": time.time()
        }
        self.logger.info(f"Nouveau projet créé: {project_name} (ID: {project_id})")
        return project_id
    
    def create_project_tasks(self, project_id: str) -> List[Task]:
        """Crée les tâches initiales pour un projet"""
        if project_id not in self.projects:
            raise ValueError(f"Projet {project_id} non trouvé")
        
        tasks = []
        
        # Tâche de recherche et analyse
        research_task = Task(
            id=str(uuid.uuid4()),
            title="Recherche et analyse des données énergétiques",
            description="Collecter et analyser les données sur les fondamentaux du marché énergétique européen",
            assigned_to=AgentRole.WRITER,
            status=TaskStatus.PENDING,
            priority=1
        )
        tasks.append(research_task)
        
        # Tâche de rédaction
        writing_task = Task(
            id=str(uuid.uuid4()),
            title="Rédaction du contenu de la newsletter",
            description="Rédiger le contenu principal de la newsletter avec analyse des données",
            assigned_to=AgentRole.WRITER,
            status=TaskStatus.PENDING,
            priority=2,
            dependencies=[research_task.id]
        )
        tasks.append(writing_task)
        
        # Tâche de validation
        validation_task = Task(
            id=str(uuid.uuid4()),
            title="Validation du contenu",
            description="Valider la qualité et la pertinence du contenu rédigé",
            assigned_to=AgentRole.PROJECT_LEAD,
            status=TaskStatus.PENDING,
            priority=3,
            dependencies=[writing_task.id]
        )
        tasks.append(validation_task)
        
        # Tâche de design
        design_task = Task(
            id=str(uuid.uuid4()),
            title="Conception du design de la newsletter",
            description="Créer le design et la mise en page de la newsletter",
            assigned_to=AgentRole.DESIGNER,
            status=TaskStatus.PENDING,
            priority=4,
            dependencies=[validation_task.id]
        )
        tasks.append(design_task)
        
        # Tâche de validation finale
        final_validation_task = Task(
            id=str(uuid.uuid4()),
            title="Validation finale et assemblage",
            description="Validation finale et assemblage de la newsletter complète",
            assigned_to=AgentRole.PROJECT_LEAD,
            status=TaskStatus.PENDING,
            priority=5,
            dependencies=[design_task.id]
        )
        tasks.append(final_validation_task)
        
        self.projects[project_id]["tasks"] = tasks
        self.logger.info(f"Tâches créées pour le projet {project_id}: {len(tasks)} tâches")
        return tasks
    
    def work_cycle(self) -> Dict[str, Any]:
        """Cycle de travail du manager"""
        self.logger.info("Début du cycle de travail du Manager")
        
        # Vérifier les projets en cours
        active_projects = [pid for pid, project in self.projects.items() 
                          if project["status"] in ["created", "in_progress"]]
        
        for project_id in active_projects:
            project = self.projects[project_id]
            tasks = project["tasks"]
            
            # Distribuer les tâches disponibles
            for task in tasks:
                if task.status == TaskStatus.PENDING and not task.dependencies:
                    self.delegate_task(task, task.assigned_to)
                    task.status = TaskStatus.IN_PROGRESS
                elif task.status == TaskStatus.PENDING and task.dependencies:
                    # Vérifier si les dépendances sont satisfaites
                    dependencies_completed = all(
                        any(t.id == dep_id and t.status == TaskStatus.COMPLETED 
                            for t in tasks)
                        for dep_id in task.dependencies
                    )
                    if dependencies_completed:
                        self.delegate_task(task, task.assigned_to)
                        task.status = TaskStatus.IN_PROGRESS
        
        # Vérifier si tous les projets sont terminés
        for project_id in active_projects:
            project = self.projects[project_id]
            tasks = project["tasks"]
            if all(task.status == TaskStatus.COMPLETED for task in tasks):
                project["status"] = "completed"
                self.logger.info(f"Projet {project_id} terminé avec succès")
        
        return {
            "active_projects": len(active_projects),
            "total_projects": len(self.projects),
            "completed_projects": len([p for p in self.projects.values() if p["status"] == "completed"])
        } 