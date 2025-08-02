#!/usr/bin/env python3
"""
Script principal pour le système d'agents de newsletter énergétique COMPLET avec Gemini
Tous les agents utilisent Gemini et génèrent un prompt ultra-détaillé pour développeur
"""
from core.workflow_complete_gemini import CompleteNewsletterWorkflowGemini
import logging
import time

def main():
    """Fonction principale avec tous les agents Gemini"""
    print("🚀 SYSTÈME D'AGENTS COMPLET AVEC GEMINI")
    print("=" * 60)
    print("🤖 Tous les agents utilisent Gemini")
    print("🎨 Designer génère des descriptions détaillées")
    print("📝 Prompt ultra-détaillé pour développeur HTML")
    print("=" * 60)
    
    workflow = CompleteNewsletterWorkflowGemini()
    
    try:
        print("📝 Création de la newsletter complète avec tous les agents Gemini...")
        result = workflow.create_newsletter("Newsletter Énergétique Européenne - Système Complet")
        
        print(f"✅ Newsletter créée avec succès!")
        workflow_data = result['result']
        
        # Afficher les informations sur l'utilisation de l'IA
        print(f"\n🤖 UTILISATION DE L'IA GEMINI:")
        print(f"   - Modèle utilisé: {workflow_data['metadata']['ai_model_used']}")
        print(f"   - Contenu généré par IA: {workflow_data['metadata']['content_ai_generated']}")
        print(f"   - Design généré par IA: {workflow_data['metadata']['design_ai_generated']}")
        print(f"   - Révisions générées par IA: {workflow_data['metadata']['reviews_ai_generated']}")
        print(f"   - Étapes avec IA: {workflow_data['metadata']['steps_with_ai']}/{workflow_data['metadata']['total_steps']}")
        print(f"   - Prompt généré: {workflow_data['metadata']['prompt_generated']}")
        
        print("\n💾 Sauvegarde des résultats...")
        output_dir = workflow.save_workflow_output(workflow_data)
        
        print("\n📊 RÉSULTATS DÉTAILLÉS:")
        print(f"   - ID du projet: {result['project_id']}")
        print(f"   - Nom: {result['project_name']}")
        print(f"   - Statut: {result['status']}")
        
        # Afficher le contenu généré
        if workflow_data.get('content'):
            content = workflow_data['content']
            print(f"\n📰 CONTENU GÉNÉRÉ PAR GEMINI:")
            print(f"   - Titre: {content.get('title', 'N/A')}")
            print(f"   - Sections: {len(content.get('sections', []))}")
            print(f"   - Insights clés: {len(content.get('key_insights', []))}")
            print(f"   - Sources: {len(content.get('data_sources', []))}")
            print(f"   - Généré par IA: {content.get('ai_generated', False)}")
            
            # Afficher les insights clés
            if content.get('key_insights'):
                print(f"\n🔑 INSIGHTS CLÉS GÉNÉRÉS PAR GEMINI:")
                for i, insight in enumerate(content['key_insights'][:3], 1):  # Afficher les 3 premiers
                    print(f"   {i}. {insight[:100]}...")
        
        # Afficher le design généré
        if workflow_data.get('design'):
            design = workflow_data['design']
            print(f"\n🎨 DESIGN GÉNÉRÉ PAR GEMINI:")
            print(f"   - Template: {design.get('template', 'N/A')}")
            print(f"   - Sections design: {len(design.get('sections', []))}")
            print(f"   - Généré par IA: {design.get('ai_generated', False)}")
        
        # Afficher les révisions
        if workflow_data.get('reviews'):
            reviews = workflow_data['reviews']
            print(f"\n🔍 RÉVISIONS GÉNÉRÉES PAR GEMINI:")
            for review_type, review in reviews.items():
                print(f"   - {review_type.title()}: Score {review.get('score', 0):.2f}, Approuvé: {review.get('approved', False)}")
        
        # Afficher les étapes du workflow
        print(f"\n🔄 ÉTAPES DU WORKFLOW COMPLET:")
        for step in workflow_data.get('steps', []):
            ai_status = "🤖 IA" if step.get('ai_used') else "💻 Local"
            print(f"   {step['step']}. {step['name']} - {ai_status}")
        
        # Afficher les données de graphiques
        if workflow_data.get('graph_data'):
            graph_data = workflow_data['graph_data']
            print(f"\n📈 DONNÉES POUR GRAPHIQUES:")
            for graph_type, data in graph_data.items():
                if data:
                    print(f"   - {graph_type}: {len(data)} données")
        
        # Afficher les fichiers générés
        print(f"\n📁 FICHIERS CRÉÉS:")
        print(f"   - Répertoire de sortie: {output_dir}")
        print(f"   - Prompt ultra-détaillé: newsletter_prompt_ultra_detailed_*.md")
        print(f"   - Métadonnées: newsletter_metadata_ultra_detailed_*.json")
        
        # Afficher les statistiques finales
        print(f"\n📈 STATISTIQUES FINALES:")
        print(f"   - Temps total: ~{len(workflow_data['steps']) * 10} secondes")
        print(f"   - Appels Gemini: {workflow_data['metadata']['steps_with_ai']}")
        print(f"   - Qualité moyenne: {sum(review.get('score', 0) for review in workflow_data.get('reviews', {}).values()) / max(len(workflow_data.get('reviews', {})), 1):.2f}")
        
        # Afficher le prompt généré
        if workflow_data.get('final_prompt'):
            prompt = workflow_data['final_prompt']
            print(f"\n📝 PROMPT ULTRA-DÉTAILLÉ GÉNÉRÉ:")
            print(f"   - Longueur: {len(prompt)} caractères")
            print(f"   - Lignes: {len(prompt.split(chr(10)))}")
            print(f"   - Sections: {prompt.count('##')}")
            print(f"   - Données graphiques: {prompt.count('Données')}")
            
            # Afficher un aperçu du prompt
            print(f"\n🔍 APERÇU DU PROMPT:")
            lines = prompt.split(chr(10))
            for i, line in enumerate(lines[:10]):  # Afficher les 10 premières lignes
                print(f"   {i+1:2d}. {line}")
            if len(lines) > 10:
                print(f"   ... ({len(lines) - 10} lignes supplémentaires)")
        
        print("\n🎉 Processus terminé avec succès!")
        print("✨ Newsletter complète générée par l'IA Gemini !")
        print("📝 Prompt ultra-détaillé créé pour le développeur !")
        
        if workflow_data.get('final_prompt'):
            print(f"\n💼 Le développeur peut maintenant utiliser le prompt ultra-détaillé")
            print(f"   pour créer la newsletter HTML avec toutes les données fournies !")
            print(f"\n📋 Le prompt contient :")
            print(f"   - Instructions complètes pour le HTML/CSS")
            print(f"   - Données précises pour tous les graphiques")
            print(f"   - Palette de couleurs et typographie")
            print(f"   - Checklist de validation complète")
        
    except Exception as e:
        print(f"❌ Erreur lors de l'exécution: {str(e)}")
        logging.error(f"Erreur dans main_complete_gemini: {str(e)}", exc_info=True)

if __name__ == "__main__":
    main() 