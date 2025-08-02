from abc import ABC, abstractmethod
from dataclasses import dataclass
from enum import Enum
from typing import List, Dict, Any, Optional
import logging
import time

class AgentRole(Enum):
    MANAGER = "manager"
    PROJECT_LEAD = "project_lead"
    WRITER = "writer"
    DESIGNER = "designer"

class TaskStatus(Enum):
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    FAILED = "failed"

@dataclass
class Task:
    id: str
    title: str
    description: str
    assigned_to: AgentRole
    status: TaskStatus
    priority: int
    dependencies: List[str] = None
    metadata: Dict[str, Any] = None

@dataclass
class Message:
    sender: AgentRole
    recipient: AgentRole
    content: str
    message_type: str
    timestamp: float
    metadata: Dict[str, Any] = None

class BaseAgent(ABC):
    def __init__(self, role: AgentRole, name: str):
        self.role = role
        self.name = name
        self.tasks: List[Task] = []
        self.messages: List[Message] = []
        self.logger = logging.getLogger(f"{self.__class__.__name__}")
        
    @abstractmethod
    def work_cycle(self) -> Dict[str, Any]:
        """Cycle de travail principal de l'agent"""
        pass
    
    def receive_task(self, task: Task):
        """Reçoit une nouvelle tâche"""
        self.tasks.append(task)
        self.logger.info(f"Tâche reçue: {task.title}")
    
    def delegate_task(self, task: Task, target_agent: AgentRole):
        """Délègue une tâche à un autre agent"""
        # Simulation de délégation
        self.logger.info(f"Délégation de la tâche '{task.title}' à {target_agent.value}")
        return True
    
    def send_message(self, recipient: AgentRole, content: str, message_type: str = "info"):
        """Envoie un message à un autre agent"""
        message = Message(
            sender=self.role,
            recipient=recipient,
            content=content,
            message_type=message_type,
            timestamp=time.time()
        )
        self.messages.append(message)
        self.logger.info(f"Message envoyé à {recipient.value}: {content[:50]}...")
    
    def get_pending_tasks(self) -> List[Task]:
        """Récupère les tâches en attente"""
        return [task for task in self.tasks if task.status == TaskStatus.PENDING]
    
    def update_task_status(self, task_id: str, status: TaskStatus):
        """Met à jour le statut d'une tâche"""
        for task in self.tasks:
            if task.id == task_id:
                task.status = status
                self.logger.info(f"Statut de la tâche {task_id} mis à jour: {status.value}")
                break 