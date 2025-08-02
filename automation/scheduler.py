#!/usr/bin/env python3
"""
Script d'automatisation pour la génération hebdomadaire des newsletters énergétiques
"""

import schedule
import time
import logging
import os
import sys
from datetime import datetime, timedelta
from pathlib import Path

# Ajouter le répertoire parent au path pour importer les modules
sys.path.append(str(Path(__file__).parent.parent))

from core import NewsletterWorkflow
from config.settings import WORKFLOW_CONFIG, AUDIENCE_CONFIG

# Configuration du logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('logs/scheduler.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

class NewsletterScheduler:
    def __init__(self):
        self.workflow = NewsletterWorkflow()
        self.last_run = None
        self.success_count = 0
        self.error_count = 0
        
    def generate_weekly_newsletter(self):
        """Génère la newsletter hebdomadaire"""
        try:
            logger.info("🚀 Démarrage de la génération automatique de la newsletter hebdomadaire")
            
            # Créer la newsletter
            project_name = f"Newsletter Énergétique Hebdomadaire - {datetime.now().strftime('%d/%m/%Y')}"
            result = self.workflow.create_newsletter(project_name)
            
            if result['status'] == 'completed':
                self.success_count += 1
                logger.info(f"✅ Newsletter générée avec succès - ID: {result['project_id']}")
                
                # Sauvegarder les résultats
                workflow_data = result['result']
                output_dir = self.workflow.save_workflow_output(workflow_data)
                
                logger.info(f"💾 Résultats sauvegardés dans: {output_dir}")
                
                # Log des statistiques
                if workflow_data.get('content'):
                    content = workflow_data['content']
                    logger.info(f"📊 Statistiques: {len(content.get('sections', []))} sections, "
                              f"{len(content.get('key_insights', []))} insights, "
                              f"{len(content.get('data_sources', []))} sources")
                
                self.last_run = datetime.now()
                return True
            else:
                self.error_count += 1
                logger.error(f"❌ Échec de la génération de la newsletter")
                return False
                
        except Exception as e:
            self.error_count += 1
            logger.error(f"❌ Erreur lors de la génération: {str(e)}", exc_info=True)
            return False
    
    def run_on_schedule(self, day_of_week: str = "monday", time_of_day: str = "09:00"):
        """Configure et exécute le planning"""
        logger.info(f"📅 Configuration du planning: {day_of_week} à {time_of_day}")
        
        # Planifier la génération hebdomadaire
        if day_of_week.lower() == "monday":
            schedule.every().monday.at(time_of_day).do(self.generate_weekly_newsletter)
        elif day_of_week.lower() == "tuesday":
            schedule.every().tuesday.at(time_of_day).do(self.generate_weekly_newsletter)
        elif day_of_week.lower() == "wednesday":
            schedule.every().wednesday.at(time_of_day).do(self.generate_weekly_newsletter)
        elif day_of_week.lower() == "thursday":
            schedule.every().thursday.at(time_of_day).do(self.generate_weekly_newsletter)
        elif day_of_week.lower() == "friday":
            schedule.every().friday.at(time_of_day).do(self.generate_weekly_newsletter)
        elif day_of_week.lower() == "saturday":
            schedule.every().saturday.at(time_of_day).do(self.generate_weekly_newsletter)
        elif day_of_week.lower() == "sunday":
            schedule.every().sunday.at(time_of_day).do(self.generate_weekly_newsletter)
        
        logger.info("🔄 Démarrage de la boucle de planning...")
        logger.info("⏰ Le système attendra la prochaine exécution programmée")
        
        while True:
            try:
                schedule.run_pending()
                time.sleep(60)  # Vérifier toutes les minutes
                
                # Log de statut toutes les heures
                if datetime.now().minute == 0:
                    logger.info(f"📈 Statut: {self.success_count} succès, {self.error_count} erreurs")
                    
            except KeyboardInterrupt:
                logger.info("🛑 Arrêt du scheduler demandé par l'utilisateur")
                break
            except Exception as e:
                logger.error(f"❌ Erreur dans la boucle de planning: {str(e)}")
                time.sleep(60)  # Attendre avant de réessayer
    
    def run_immediately(self):
        """Exécute immédiatement une génération de newsletter"""
        logger.info("⚡ Exécution immédiate de la génération de newsletter")
        return self.generate_weekly_newsletter()
    
    def get_status(self):
        """Retourne le statut du scheduler"""
        return {
            "last_run": self.last_run,
            "success_count": self.success_count,
            "error_count": self.error_count,
            "next_run": schedule.next_run(),
            "pending_jobs": len(schedule.get_jobs())
        }

def main():
    """Fonction principale"""
    import argparse
    
    parser = argparse.ArgumentParser(description="Scheduler pour les newsletters énergétiques")
    parser.add_argument("--day", default="monday", help="Jour de la semaine (default: monday)")
    parser.add_argument("--time", default="09:00", help="Heure d'exécution (default: 09:00)")
    parser.add_argument("--immediate", action="store_true", help="Exécuter immédiatement")
    parser.add_argument("--status", action="store_true", help="Afficher le statut")
    
    args = parser.parse_args()
    
    scheduler = NewsletterScheduler()
    
    if args.status:
        status = scheduler.get_status()
        print("📊 Statut du Scheduler:")
        print(f"   - Dernière exécution: {status['last_run']}")
        print(f"   - Succès: {status['success_count']}")
        print(f"   - Erreurs: {status['error_count']}")
        print(f"   - Prochaine exécution: {status['next_run']}")
        print(f"   - Tâches en attente: {status['pending_jobs']}")
        return
    
    if args.immediate:
        success = scheduler.run_immediately()
        if success:
            print("✅ Newsletter générée avec succès")
        else:
            print("❌ Échec de la génération")
        return
    
    # Mode planning
    print(f"🚀 Démarrage du scheduler de newsletters énergétiques")
    print(f"📅 Planning: {args.day} à {args.time}")
    print("=" * 60)
    
    scheduler.run_on_schedule(args.day, args.time)

if __name__ == "__main__":
    main() 