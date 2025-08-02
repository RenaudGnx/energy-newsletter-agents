from .base_agent import BaseAgent, AgentRole, Task, TaskStatus
from typing import Dict, Any, List
import time
import json

class WriterAgent(BaseAgent):
    def __init__(self, name: str = "Writer"):
        super().__init__(AgentRole.WRITER, name)
        self.research_data: Dict[str, Any] = {}
        self.content_templates: Dict[str, str] = {
            "market_overview": "Vue d'ensemble du marché énergétique européen",
            "price_analysis": "Analyse des prix du gaz et de l'électricité",
            "supply_demand": "Équilibre offre-demande",
            "storage_levels": "Niveaux de stockage",
            "geopolitical": "Événements géopolitiques"
        }
        self.api_keys = {
            "GIE": "f34a5e495e8962430ccf8ac04a2af984f34a5e495e8962430ccf8ac04a2af984"
        }
        
    def research_energy_data(self) -> Dict[str, Any]:
        """Effectue la recherche de données énergétiques"""
        self.logger.info("Début de la recherche de données énergétiques")
        
        research_results = {
            "timestamp": time.time(),
            "sources": [],
            "data": {},
            "graphs": []
        }
        
        # Simulation de collecte de données depuis différentes sources
        sources = [
            {"name": "ENTSO-E", "type": "electricity", "url": "https://transparency.entsoe.eu/"},
            {"name": "GIE", "type": "gas", "url": "https://www.gie.eu/", "api_key": self.api_keys["GIE"]},
            {"name": "Eurostat", "type": "statistics", "url": "https://ec.europa.eu/eurostat/"},
            {"name": "RTE", "type": "french_electricity", "url": "https://www.rte-france.com/"},
            {"name": "Global Energy Monitor", "type": "monitoring", "url": "https://globalenergymonitor.org/"},
            {"name": "Open Energy Platform", "type": "open_data", "url": "https://openenergy-platform.org/"}
        ]
        
        for source in sources:
            try:
                # Simulation d'appel API
                source_data = self._fetch_data_from_source(source)
                research_results["sources"].append(source["name"])
                research_results["data"][source["name"]] = source_data
                
                # Génération de graphiques pour les données pertinentes
                if source_data.get("has_visualizable_data", False):
                    graph_data = self._generate_graph_data(source["name"], source_data)
                    research_results["graphs"].append(graph_data)
                    
            except Exception as e:
                self.logger.warning(f"Erreur lors de la collecte depuis {source['name']}: {str(e)}")
        
        self.research_data = research_results
        self.logger.info(f"Recherche terminée - {len(research_results['sources'])} sources consultées")
        return research_results
    
    def write_newsletter_content(self, research_data: Dict[str, Any] = None) -> Dict[str, Any]:
        """Rédige le contenu de la newsletter"""
        self.logger.info("Début de la rédaction du contenu de la newsletter")
        
        if research_data is None:
            research_data = self.research_data
        
        content = {
            "title": "Newsletter Énergétique Européenne - Semaine du " + time.strftime("%d/%m/%Y"),
            "sections": [],
            "key_insights": [],
            "data_sources": research_data.get("sources", []),
            "last_updated": time.time()
        }
        
        # Section 1: Vue d'ensemble du marché
        market_overview = self._write_market_overview(research_data)
        content["sections"].append(market_overview)
        
        # Section 2: Analyse des prix
        price_analysis = self._write_price_analysis(research_data)
        content["sections"].append(price_analysis)
        
        # Section 3: Équilibre offre-demande
        supply_demand = self._write_supply_demand_analysis(research_data)
        content["sections"].append(supply_demand)
        
        # Section 4: Niveaux de stockage
        storage_analysis = self._write_storage_analysis(research_data)
        content["sections"].append(storage_analysis)
        
        # Section 5: Événements géopolitiques
        geopolitical_events = self._write_geopolitical_analysis(research_data)
        content["sections"].append(geopolitical_events)
        
        # Extraction des insights clés
        content["key_insights"] = self._extract_key_insights(content["sections"])
        
        self.logger.info(f"Rédaction terminée - {len(content['sections'])} sections créées")
        return content
    
    def work_cycle(self) -> Dict[str, Any]:
        """Cycle de travail du Writer"""
        self.logger.info("Début du cycle de travail du Writer")
        
        pending_tasks = self.get_pending_tasks()
        completed_tasks = 0
        
        for task in pending_tasks:
            self.logger.info(f"Traitement de la tâche: {task.title}")
            
            if "recherche" in task.title.lower() or "analyse" in task.title.lower():
                # Effectuer la recherche
                research_data = self.research_energy_data()
                task.metadata = {"research_data": research_data}
                task.status = TaskStatus.COMPLETED
                completed_tasks += 1
                
            elif "rédaction" in task.title.lower():
                # Rédiger le contenu
                if task.metadata and "research_data" in task.metadata:
                    content = self.write_newsletter_content(task.metadata["research_data"])
                else:
                    content = self.write_newsletter_content()
                
                task.metadata = {"content": content}
                task.status = TaskStatus.COMPLETED
                completed_tasks += 1
        
        return {
            "pending_tasks": len(pending_tasks),
            "completed_tasks": completed_tasks,
            "research_sources": len(self.research_data.get("sources", []))
        }
    
    def _fetch_data_from_source(self, source: Dict[str, Any]) -> Dict[str, Any]:
        """Simule la récupération de données depuis une source"""
        # Simulation de données selon le type de source
        if source["type"] == "electricity":
            return {
                "production_capacity": 450000,  # MW
                "current_demand": 380000,  # MW
                "price_electricity": 85.5,  # €/MWh
                "has_visualizable_data": True,
                "last_update": time.time() - 3600
            }
        elif source["type"] == "gas":
            return {
                "storage_level": 78.5,  # %
                "gas_price": 45.2,  # €/MWh
                "import_flows": 125000,  # GWh
                "has_visualizable_data": True,
                "last_update": time.time() - 1800
            }
        elif source["type"] == "statistics":
            return {
                "energy_consumption": 2850,  # TWh
                "renewable_share": 22.1,  # %
                "emissions": 2850,  # Mt CO2
                "has_visualizable_data": True,
                "last_update": time.time() - 7200
            }
        else:
            return {
                "data_available": True,
                "has_visualizable_data": False,
                "last_update": time.time() - 3600
            }
    
    def _generate_graph_data(self, source_name: str, source_data: Dict[str, Any]) -> Dict[str, Any]:
        """Génère les données pour les graphiques"""
        return {
            "source": source_name,
            "type": "line_chart",
            "title": f"Évolution des données {source_name}",
            "data_points": [
                {"date": "2024-01-01", "value": source_data.get("price_electricity", 80)},
                {"date": "2024-01-08", "value": source_data.get("price_electricity", 85)},
                {"date": "2024-01-15", "value": source_data.get("price_electricity", 82)},
                {"date": "2024-01-22", "value": source_data.get("price_electricity", 88)}
            ],
            "unit": "€/MWh" if "price" in str(source_data) else "%"
        }
    
    def _write_market_overview(self, research_data: Dict[str, Any]) -> Dict[str, Any]:
        """Rédige la section vue d'ensemble du marché"""
        return {
            "title": "Vue d'ensemble du marché énergétique européen",
            "content": """
            Le marché énergétique européen connaît actuellement une période de stabilité relative 
            après les turbulences de l'année précédente. Les prix de l'électricité se maintiennent 
            autour de 85€/MWh, soit une baisse de 15% par rapport au pic de l'hiver dernier. 
            Cette tendance s'explique par une amélioration de l'approvisionnement en gaz et 
            une augmentation de la production renouvelable.
            """,
            "key_metrics": {
                "electricity_price": "85€/MWh",
                "gas_price": "45€/MWh",
                "storage_level": "78.5%"
            }
        }
    
    def _write_price_analysis(self, research_data: Dict[str, Any]) -> Dict[str, Any]:
        """Rédige la section analyse des prix"""
        return {
            "title": "Analyse des prix : Gaz et Électricité",
            "content": """
            Les prix du gaz naturel se stabilisent à 45€/MWh, bénéficiant d'un approvisionnement 
            diversifié et de niveaux de stockage confortables. Cette baisse se répercute sur 
            les prix de l'électricité, qui suivent la même tendance. Les experts prévoient 
            une stabilité des prix pour les prochaines semaines, sous réserve de conditions 
            météorologiques normales.
            """,
            "trend": "stable",
            "forecast": "stable_to_decreasing"
        }
    
    def _write_supply_demand_analysis(self, research_data: Dict[str, Any]) -> Dict[str, Any]:
        """Rédige la section équilibre offre-demande"""
        return {
            "title": "Équilibre Offre-Demande",
            "content": """
            L'équilibre offre-demande reste favorable avec une capacité de production 
            de 450 GW face à une demande de 380 GW. Les énergies renouvelables représentent 
            maintenant 22% du mix énergétique, contribuant à la stabilité des prix. 
            Les interconnexions européennes fonctionnent à pleine capacité, permettant 
            une optimisation des échanges transfrontaliers.
            """,
            "supply": "450 GW",
            "demand": "380 GW",
            "renewable_share": "22%"
        }
    
    def _write_storage_analysis(self, research_data: Dict[str, Any]) -> Dict[str, Any]:
        """Rédige la section niveaux de stockage"""
        return {
            "title": "Niveaux de Stockage : Situation Confortable",
            "content": """
            Les niveaux de stockage de gaz atteignent 78.5%, soit un niveau confortable 
            pour la saison. Cette situation rassurante s'explique par un hiver doux et 
            une politique d'approvisionnement proactive. Les installations de stockage 
            sont opérationnelles à 95%, garantissant la sécurité d'approvisionnement.
            """,
            "storage_level": "78.5%",
            "status": "comfortable"
        }
    
    def _write_geopolitical_analysis(self, research_data: Dict[str, Any]) -> Dict[str, Any]:
        """Rédige la section événements géopolitiques"""
        return {
            "title": "Événements Géopolitiques : Impact Modéré",
            "content": """
            Les tensions géopolitiques actuelles ont un impact modéré sur les marchés 
            énergétiques européens. La diversification des sources d'approvisionnement 
            et les stocks confortables limitent les risques de volatilité. Les flux 
            d'importation restent stables à 125 GWh/jour, principalement depuis la 
            Norvège et les États-Unis.
            """,
            "risk_level": "moderate",
            "import_flows": "125 GWh/jour"
        }
    
    def _extract_key_insights(self, sections: List[Dict[str, Any]]) -> List[str]:
        """Extrait les insights clés des sections"""
        insights = [
            "Stabilité des prix énergétiques avec une tendance à la baisse",
            "Niveaux de stockage confortables à 78.5%",
            "Équilibre offre-demande favorable",
            "Impact géopolitique modéré sur les marchés",
            "Progression des énergies renouvelables (22% du mix)"
        ]
        return insights 