from .base_agent import BaseAgent, AgentRole, Task, TaskStatus
from typing import Dict, Any, List
import time

class ProjectLeadAgent(BaseAgent):
    def __init__(self, name: str = "Project Lead"):
        super().__init__(AgentRole.PROJECT_LEAD, name)
        self.quality_standards: Dict[str, Any] = {
            "content_accuracy": 0.95,
            "data_freshness": 24,  # heures
            "design_consistency": 0.9,
            "readability_score": 0.8
        }
        self.review_history: List[Dict[str, Any]] = []
        
    def set_quality_standards(self, standards: Dict[str, Any]):
        """Définit les standards de qualité"""
        self.quality_standards.update(standards)
        self.logger.info("Standards de qualité mis à jour")
    
    def review_content(self, content: Dict[str, Any]) -> Dict[str, Any]:
        """Révise le contenu de la newsletter"""
        self.logger.info("Début de la révision du contenu")
        
        review_result = {
            "approved": True,
            "score": 0.0,
            "issues": [],
            "suggestions": []
        }
        
        # Vérification de la précision du contenu
        if "data_sources" in content:
            accuracy_score = self._check_data_accuracy(content["data_sources"])
            review_result["score"] += accuracy_score * 0.4
            
            if accuracy_score < self.quality_standards["content_accuracy"]:
                review_result["issues"].append("Précision des données insuffisante")
                review_result["approved"] = False
        
        # Vérification de la fraîcheur des données
        if "last_updated" in content:
            freshness_score = self._check_data_freshness(content["last_updated"])
            review_result["score"] += freshness_score * 0.3
            
            if freshness_score < 0.8:
                review_result["issues"].append("Données trop anciennes")
                review_result["suggestions"].append("Mettre à jour les données récentes")
        
        # Vérification de la lisibilité
        if "text_content" in content:
            readability_score = self._check_readability(content["text_content"])
            review_result["score"] += readability_score * 0.3
            
            if readability_score < self.quality_standards["readability_score"]:
                review_result["issues"].append("Lisibilité à améliorer")
                review_result["suggestions"].append("Simplifier le langage technique")
        
        self.review_history.append({
            "timestamp": time.time(),
            "content_type": "newsletter_content",
            "result": review_result
        })
        
        self.logger.info(f"Révision terminée - Score: {review_result['score']:.2f}, Approuvé: {review_result['approved']}")
        return review_result
    
    def review_design(self, design: Dict[str, Any]) -> Dict[str, Any]:
        """Révise le design de la newsletter"""
        self.logger.info("Début de la révision du design")
        
        review_result = {
            "approved": True,
            "score": 0.0,
            "issues": [],
            "suggestions": []
        }
        
        # Vérification de la cohérence visuelle
        if "color_scheme" in design and "brand_guidelines" in design:
            consistency_score = self._check_design_consistency(design)
            review_result["score"] += consistency_score * 0.5
            
            if consistency_score < self.quality_standards["design_consistency"]:
                review_result["issues"].append("Cohérence visuelle insuffisante")
                review_result["suggestions"].append("Harmoniser les couleurs et la typographie")
        
        # Vérification de la responsivité
        if "responsive_design" in design:
            responsive_score = self._check_responsive_design(design["responsive_design"])
            review_result["score"] += responsive_score * 0.3
            
            if responsive_score < 0.8:
                review_result["issues"].append("Design non optimisé pour mobile")
                review_result["suggestions"].append("Améliorer l'adaptation mobile")
        
        # Vérification de l'accessibilité
        accessibility_score = self._check_accessibility(design)
        review_result["score"] += accessibility_score * 0.2
        
        if accessibility_score < 0.7:
            review_result["issues"].append("Accessibilité à améliorer")
            review_result["suggestions"].append("Ajouter des contrastes et des alternatives textuelles")
        
        self.review_history.append({
            "timestamp": time.time(),
            "content_type": "newsletter_design",
            "result": review_result
        })
        
        self.logger.info(f"Révision design terminée - Score: {review_result['score']:.2f}, Approuvé: {review_result['approved']}")
        return review_result
    
    def work_cycle(self) -> Dict[str, Any]:
        """Cycle de travail du Project Lead"""
        self.logger.info("Début du cycle de travail du Project Lead")
        
        # Traiter les tâches de validation
        pending_tasks = self.get_pending_tasks()
        completed_reviews = 0
        
        for task in pending_tasks:
            if "validation" in task.title.lower():
                self.logger.info(f"Traitement de la tâche: {task.title}")
                
                # Simulation de validation
                if "contenu" in task.title.lower():
                    mock_content = {
                        "data_sources": ["ENTSO-E", "GIE", "Eurostat"],
                        "last_updated": time.time() - 3600,  # 1 heure ago
                        "text_content": "Contenu simulé de la newsletter..."
                    }
                    review_result = self.review_content(mock_content)
                elif "design" in task.title.lower():
                    mock_design = {
                        "color_scheme": {"primary": "#1a73e8", "secondary": "#34a853"},
                        "brand_guidelines": {"font": "Arial", "style": "professional"},
                        "responsive_design": True
                    }
                    review_result = self.review_design(mock_design)
                else:
                    review_result = {"approved": True, "score": 0.9, "issues": [], "suggestions": []}
                
                if review_result["approved"]:
                    task.status = TaskStatus.COMPLETED
                    completed_reviews += 1
                else:
                    task.status = TaskStatus.FAILED
                    self.logger.warning(f"Tâche {task.id} échouée: {review_result['issues']}")
        
        return {
            "pending_tasks": len(pending_tasks),
            "completed_reviews": completed_reviews,
            "total_reviews": len(self.review_history)
        }
    
    def _check_data_accuracy(self, data_sources: List[str]) -> float:
        """Vérifie la précision des données (simulation)"""
        # Simulation basée sur la qualité des sources
        source_quality = {
            "ENTSO-E": 0.95,
            "GIE": 0.92,
            "Eurostat": 0.98,
            "RTE": 0.90,
            "Global Energy Monitor": 0.85
        }
        
        if not data_sources:
            return 0.0
        
        total_score = sum(source_quality.get(source, 0.8) for source in data_sources)
        return min(total_score / len(data_sources), 1.0)
    
    def _check_data_freshness(self, last_updated: float) -> float:
        """Vérifie la fraîcheur des données"""
        hours_old = (time.time() - last_updated) / 3600
        if hours_old <= 24:
            return 1.0
        elif hours_old <= 48:
            return 0.8
        elif hours_old <= 72:
            return 0.6
        else:
            return 0.3
    
    def _check_readability(self, text_content: str) -> float:
        """Vérifie la lisibilité du contenu (simulation)"""
        # Simulation basée sur la longueur et la complexité
        words = text_content.split()
        if len(words) < 100:
            return 0.9
        elif len(words) < 500:
            return 0.85
        elif len(words) < 1000:
            return 0.8
        else:
            return 0.7
    
    def _check_design_consistency(self, design: Dict[str, Any]) -> float:
        """Vérifie la cohérence du design (simulation)"""
        # Simulation basée sur la présence d'éléments de design
        score = 0.0
        if "color_scheme" in design:
            score += 0.3
        if "brand_guidelines" in design:
            score += 0.3
        if "typography" in design:
            score += 0.2
        if "layout_structure" in design:
            score += 0.2
        return min(score, 1.0)
    
    def _check_responsive_design(self, responsive_design: bool) -> float:
        """Vérifie la responsivité du design"""
        return 1.0 if responsive_design else 0.0
    
    def _check_accessibility(self, design: Dict[str, Any]) -> float:
        """Vérifie l'accessibilité du design (simulation)"""
        # Simulation basée sur les bonnes pratiques
        score = 0.0
        if "high_contrast" in design:
            score += 0.3
        if "alt_text" in design:
            score += 0.3
        if "keyboard_navigation" in design:
            score += 0.2
        if "screen_reader_support" in design:
            score += 0.2
        return min(score, 1.0) 