#!/usr/bin/env python3
"""
Script de test complet pour le système d'agents de newsletter énergétique
"""

import sys
import os
import unittest
import tempfile
import shutil
from pathlib import Path

# Ajouter le répertoire parent au path
sys.path.append(str(Path(__file__).parent.parent))

from agents import ManagerAgent, ProjectLeadAgent, WriterAgent, DesignerAgent, AgentRole, Task, TaskStatus
from core import NewsletterWorkflow
from config.settings import DATA_SOURCES, DESIGN_TEMPLATES, FUNDAMENTALS

class TestNewsletterAgents(unittest.TestCase):
    """Tests pour le système d'agents de newsletter"""
    
    def setUp(self):
        """Configuration initiale pour chaque test"""
        self.temp_dir = tempfile.mkdtemp()
        self.workflow = NewsletterWorkflow()
        
    def tearDown(self):
        """Nettoyage après chaque test"""
        shutil.rmtree(self.temp_dir, ignore_errors=True)
    
    def test_manager_agent_creation(self):
        """Test de création de l'agent Manager"""
        manager = ManagerAgent()
        self.assertIsNotNone(manager)
        self.assertEqual(manager.role, AgentRole.MANAGER)
        self.assertEqual(manager.name, "Manager")
        
    def test_project_lead_agent_creation(self):
        """Test de création de l'agent Project Lead"""
        project_lead = ProjectLeadAgent()
        self.assertIsNotNone(project_lead)
        self.assertEqual(project_lead.role, AgentRole.PROJECT_LEAD)
        self.assertEqual(project_lead.name, "Project Lead")
        
    def test_writer_agent_creation(self):
        """Test de création de l'agent Writer"""
        writer = WriterAgent()
        self.assertIsNotNone(writer)
        self.assertEqual(writer.role, AgentRole.WRITER)
        self.assertEqual(writer.name, "Writer")
        
    def test_designer_agent_creation(self):
        """Test de création de l'agent Designer"""
        designer = DesignerAgent()
        self.assertIsNotNone(designer)
        self.assertEqual(designer.role, AgentRole.DESIGNER)
        self.assertEqual(designer.name, "Designer")
    
    def test_manager_project_creation(self):
        """Test de création de projet par le Manager"""
        manager = ManagerAgent()
        requirements = {
            "audience": "test_audience",
            "frequency": "hebdomadaire",
            "focus": "test_focus"
        }
        
        project_id = manager.create_newsletter_project("Test Project", requirements)
        self.assertIsNotNone(project_id)
        self.assertIn(project_id, manager.projects)
        
    def test_manager_task_creation(self):
        """Test de création de tâches par le Manager"""
        manager = ManagerAgent()
        requirements = {"test": "requirements"}
        project_id = manager.create_newsletter_project("Test Project", requirements)
        
        tasks = manager.create_project_tasks(project_id)
        self.assertIsNotNone(tasks)
        self.assertGreater(len(tasks), 0)
        
        # Vérifier que toutes les tâches ont un ID unique
        task_ids = [task.id for task in tasks]
        self.assertEqual(len(task_ids), len(set(task_ids)))
    
    def test_writer_research(self):
        """Test de recherche de données par le Writer"""
        writer = WriterAgent()
        research_data = writer.research_energy_data()
        
        self.assertIsNotNone(research_data)
        self.assertIn("timestamp", research_data)
        self.assertIn("sources", research_data)
        self.assertIn("data", research_data)
        self.assertGreater(len(research_data["sources"]), 0)
    
    def test_writer_content_creation(self):
        """Test de création de contenu par le Writer"""
        writer = WriterAgent()
        content = writer.write_newsletter_content()
        
        self.assertIsNotNone(content)
        self.assertIn("title", content)
        self.assertIn("sections", content)
        self.assertIn("key_insights", content)
        self.assertIn("data_sources", content)
        self.assertGreater(len(content["sections"]), 0)
        self.assertGreater(len(content["key_insights"]), 0)
    
    def test_project_lead_content_review(self):
        """Test de révision de contenu par le Project Lead"""
        project_lead = ProjectLeadAgent()
        
        mock_content = {
            "data_sources": ["ENTSO-E", "GIE", "Eurostat"],
            "last_updated": 1234567890,
            "text_content": "Test content for review"
        }
        
        review_result = project_lead.review_content(mock_content)
        
        self.assertIsNotNone(review_result)
        self.assertIn("approved", review_result)
        self.assertIn("score", review_result)
        self.assertIn("issues", review_result)
        self.assertIn("suggestions", review_result)
    
    def test_designer_design_creation(self):
        """Test de création de design par le Designer"""
        designer = DesignerAgent()
        
        mock_content = {
            "sections": [
                {"title": "Test Section", "content": "Test content"}
            ]
        }
        
        design = designer.create_newsletter_design(mock_content)
        
        self.assertIsNotNone(design)
        self.assertIn("template", design)
        self.assertIn("color_scheme", design)
        self.assertIn("typography", design)
        self.assertIn("sections", design)
    
    def test_designer_html_prompt_generation(self):
        """Test de génération du prompt HTML par le Designer"""
        designer = DesignerAgent()
        
        mock_content = {
            "title": "Test Newsletter",
            "sections": [
                {"title": "Test Section", "content": "Test content"}
            ],
            "key_insights": ["Test insight 1", "Test insight 2"],
            "data_sources": ["Source 1", "Source 2"]
        }
        
        mock_design = {
            "color_scheme": {"primary": "#1a73e8", "secondary": "#34a853", "accent": "#ea4335"}
        }
        
        html_prompt = designer.generate_html_prompt(mock_content, mock_design)
        
        self.assertIsNotNone(html_prompt)
        self.assertIsInstance(html_prompt, str)
        self.assertGreater(len(html_prompt), 1000)  # Le prompt doit être substantiel
        self.assertIn("PROMPT ULTRA-DÉTAILLÉ", html_prompt)
        self.assertIn("<!DOCTYPE html>", html_prompt)
    
    def test_workflow_complete_execution(self):
        """Test d'exécution complète du workflow"""
        result = self.workflow.create_newsletter("Test Newsletter")
        
        self.assertIsNotNone(result)
        self.assertIn("project_id", result)
        self.assertIn("project_name", result)
        self.assertIn("status", result)
        self.assertIn("result", result)
        self.assertEqual(result["status"], "completed")
        
        workflow_data = result["result"]
        self.assertIn("research_data", workflow_data)
        self.assertIn("content", workflow_data)
        self.assertIn("design", workflow_data)
        self.assertIn("html_prompt", workflow_data)
        self.assertIn("validation_results", workflow_data)
    
    def test_workflow_output_saving(self):
        """Test de sauvegarde des résultats du workflow"""
        result = self.workflow.create_newsletter("Test Newsletter")
        workflow_data = result["result"]
        
        # Sauvegarder dans un répertoire temporaire
        output_dir = self.workflow.save_workflow_output(workflow_data, self.temp_dir)
        
        self.assertIsNotNone(output_dir)
        self.assertTrue(os.path.exists(output_dir))
        
        # Vérifier que les fichiers ont été créés
        files = os.listdir(output_dir)
        self.assertGreater(len(files), 0)
        
        # Vérifier qu'il y a au moins un fichier HTML et un fichier JSON
        html_files = [f for f in files if f.endswith('.html')]
        json_files = [f for f in files if f.endswith('.json')]
        
        self.assertGreater(len(html_files), 0)
        self.assertGreater(len(json_files), 0)
    
    def test_data_sources_configuration(self):
        """Test de la configuration des sources de données"""
        self.assertIsNotNone(DATA_SOURCES)
        self.assertGreater(len(DATA_SOURCES), 0)
        
        # Vérifier que GIE a une clé API
        gie_source = next((s for s in DATA_SOURCES if s["name"] == "GIE"), None)
        self.assertIsNotNone(gie_source)
        self.assertTrue(gie_source["requires_auth"])
        self.assertIsNotNone(gie_source["api_key"])
    
    def test_design_templates_configuration(self):
        """Test de la configuration des templates de design"""
        self.assertIsNotNone(DESIGN_TEMPLATES)
        self.assertIn("modern_professional", DESIGN_TEMPLATES)
        self.assertIn("simple_clean", DESIGN_TEMPLATES)
        
        modern_template = DESIGN_TEMPLATES["modern_professional"]
        self.assertIn("colors", modern_template)
        self.assertIn("fonts", modern_template)
        self.assertIn("layout", modern_template)
    
    def test_fundamentals_configuration(self):
        """Test de la configuration des fondamentaux"""
        self.assertIsNotNone(FUNDAMENTALS)
        self.assertGreater(len(FUNDAMENTALS), 0)
        
        required_fundamentals = [
            "offre_demande",
            "moyens_production",
            "niveaux_stockage",
            "flux_interpays",
            "maintenances",
            "evenements_geopolitiques"
        ]
        
        for fundamental in required_fundamentals:
            self.assertIn(fundamental, FUNDAMENTALS)

def run_performance_test():
    """Test de performance du système"""
    print("🚀 Test de performance du système d'agents...")
    
    import time
    start_time = time.time()
    
    workflow = NewsletterWorkflow()
    result = workflow.create_newsletter("Performance Test Newsletter")
    
    end_time = time.time()
    execution_time = end_time - start_time
    
    print(f"⏱️  Temps d'exécution: {execution_time:.2f} secondes")
    
    if execution_time < 10:  # Moins de 10 secondes
        print("✅ Performance acceptable")
        return True
    else:
        print("⚠️  Performance lente")
        return False

def run_integration_test():
    """Test d'intégration complet"""
    print("🔗 Test d'intégration complet...")
    
    try:
        # Test 1: Création du workflow
        workflow = NewsletterWorkflow()
        print("✅ Workflow créé")
        
        # Test 2: Génération de newsletter
        result = workflow.create_newsletter("Integration Test Newsletter")
        print("✅ Newsletter générée")
        
        # Test 3: Vérification des données
        workflow_data = result["result"]
        assert workflow_data["research_data"] is not None
        assert workflow_data["content"] is not None
        assert workflow_data["design"] is not None
        assert workflow_data["html_prompt"] is not None
        print("✅ Données vérifiées")
        
        # Test 4: Sauvegarde
        output_dir = workflow.save_workflow_output(workflow_data)
        assert os.path.exists(output_dir)
        print("✅ Sauvegarde effectuée")
        
        print("🎉 Test d'intégration réussi!")
        return True
        
    except Exception as e:
        print(f"❌ Test d'intégration échoué: {str(e)}")
        return False

def main():
    """Fonction principale de test"""
    print("🧪 Démarrage des tests du système d'agents de newsletter")
    print("=" * 60)
    
    # Tests unitaires
    print("\n📋 Tests unitaires...")
    unittest.main(argv=[''], exit=False, verbosity=2)
    
    # Test de performance
    print("\n⚡ Test de performance...")
    run_performance_test()
    
    # Test d'intégration
    print("\n🔗 Test d'intégration...")
    run_integration_test()
    
    print("\n🎉 Tous les tests terminés!")

if __name__ == "__main__":
    main() 