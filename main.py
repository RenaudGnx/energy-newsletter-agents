#!/usr/bin/env python3
"""
Script principal pour tester le système d'agents de newsletter énergétique
"""

from core import NewsletterWorkflow
import logging
import time

def main():
    """Fonction principale"""
    print("🚀 Démarrage du système d'agents de newsletter énergétique")
    print("=" * 60)
    
    # Initialiser le workflow
    workflow = NewsletterWorkflow()
    
    try:
        # Créer une newsletter
        print("📝 Création de la newsletter...")
        result = workflow.create_newsletter("Newsletter Énergétique Européenne - Test")
        
        print(f"✅ Newsletter créée avec succès!")
        print(f"   - ID du projet: {result['project_id']}")
        print(f"   - Nom: {result['project_name']}")
        print(f"   - Statut: {result['status']}")
        
        # Afficher les résultats
        workflow_data = result['result']
        
        print("\n📊 Résultats du workflow:")
        print(f"   - Données de recherche: {'✅' if workflow_data['research_data'] else '❌'}")
        print(f"   - Contenu généré: {'✅' if workflow_data['content'] else '❌'}")
        print(f"   - Design créé: {'✅' if workflow_data['design'] else '❌'}")
        print(f"   - Prompt HTML: {'✅' if workflow_data['html_prompt'] else '❌'}")
        print(f"   - Validations: {len(workflow_data['validation_results'])} effectuées")
        
        # Sauvegarder les résultats
        print("\n💾 Sauvegarde des résultats...")
        output_dir = workflow.save_workflow_output(workflow_data)
        print(f"   - Répertoire de sortie: {output_dir}")
        
        # Afficher un aperçu du contenu
        if workflow_data['content']:
            content = workflow_data['content']
            print(f"\n📰 Aperçu du contenu:")
            print(f"   - Titre: {content.get('title', 'N/A')}")
            print(f"   - Sections: {len(content.get('sections', []))}")
            print(f"   - Insights clés: {len(content.get('key_insights', []))}")
            print(f"   - Sources: {', '.join(content.get('data_sources', []))}")
            
            # Afficher les insights clés
            print(f"\n🔑 Insights clés:")
            for i, insight in enumerate(content.get('key_insights', []), 1):
                print(f"   {i}. {insight}")
        
        # Afficher un aperçu du prompt HTML
        if workflow_data['html_prompt']:
            prompt = workflow_data['html_prompt']
            print(f"\n🎨 Aperçu du prompt HTML:")
            print(f"   - Longueur: {len(prompt)} caractères")
            print(f"   - Lignes: {prompt.count(chr(10))}")
            
            # Extraire les premières lignes du prompt
            lines = prompt.split('\n')
            print(f"   - Début du prompt:")
            for i, line in enumerate(lines[:5]):
                print(f"     {i+1}: {line[:80]}{'...' if len(line) > 80 else ''}")
        
        print("\n🎉 Processus terminé avec succès!")
        
    except Exception as e:
        print(f"❌ Erreur lors de l'exécution: {str(e)}")
        logging.error(f"Erreur dans main: {str(e)}", exc_info=True)

if __name__ == "__main__":
    main() 