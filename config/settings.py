"""
Configuration centralisée pour le système d'agents de newsletter énergétique
"""

import os
from typing import Dict, Any, List

# Configuration des agents
AGENT_CONFIG = {
    "manager": {
        "name": "Manager",
        "log_level": "INFO"
    },
    "project_lead": {
        "name": "Project Lead",
        "log_level": "INFO",
        "quality_standards": {
            "content_accuracy": 0.95,
            "data_freshness": 24,  # heures
            "design_consistency": 0.9,
            "readability_score": 0.8
        }
    },
    "writer": {
        "name": "Writer",
        "log_level": "INFO",
        "api_keys": {
            "GIE": "f34a5e495e8962430ccf8ac04a2af984f34a5e495e8962430ccf8ac04a2af984"
        }
    },
    "designer": {
        "name": "Designer",
        "log_level": "INFO",
        "default_template": "modern_professional"
    }
}

# Configuration des sources de données
DATA_SOURCES = [
    {
        "name": "ENTSO-E",
        "type": "electricity",
        "url": "https://transparency.entsoe.eu/",
        "requires_auth": False,
        "api_key": None
    },
    {
        "name": "GIE",
        "type": "gas",
        "url": "https://www.gie.eu/",
        "requires_auth": True,
        "api_key": "f34a5e495e8962430ccf8ac04a2af984f34a5e495e8962430ccf8ac04a2af984"
    },
    {
        "name": "Eurostat",
        "type": "statistics",
        "url": "https://ec.europa.eu/eurostat/",
        "requires_auth": False,
        "api_key": None
    },
    {
        "name": "RTE",
        "type": "french_electricity",
        "url": "https://www.rte-france.com/",
        "requires_auth": False,
        "api_key": None
    },
    {
        "name": "Global Energy Monitor",
        "type": "monitoring",
        "url": "https://globalenergymonitor.org/",
        "requires_auth": False,
        "api_key": None
    },
    {
        "name": "Open Energy Platform",
        "type": "open_data",
        "url": "https://openenergy-platform.org/",
        "requires_auth": False,
        "api_key": None
    }
]

# Configuration des templates de design
DESIGN_TEMPLATES = {
    "modern_professional": {
        "colors": {
            "primary": "#1a73e8",
            "secondary": "#34a853", 
            "accent": "#ea4335"
        },
        "fonts": {
            "heading": "Roboto",
            "body": "Open Sans"
        },
        "layout": "responsive_grid"
    },
    "simple_clean": {
        "colors": {
            "primary": "#2c3e50",
            "secondary": "#3498db",
            "accent": "#e74c3c"
        },
        "fonts": {
            "heading": "Montserrat",
            "body": "Lato"
        },
        "layout": "single_column"
    }
}

# Configuration des palettes de couleurs
COLOR_PALETTES = {
    "energy_blue": ["#1a73e8", "#4285f4", "#5f9ea0", "#87ceeb"],
    "nature_green": ["#34a853", "#4caf50", "#8bc34a", "#cddc39"],
    "warm_orange": ["#ff9800", "#ff5722", "#ff7043", "#ffab91"]
}

# Configuration du workflow
WORKFLOW_CONFIG = {
    "max_retries": 3,
    "timeout": 300,  # secondes
    "output_dir": "output",
    "log_format": "%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    "log_level": "INFO"
}

# Configuration des fondamentaux à analyser
FUNDAMENTALS = [
    "offre_demande",
    "moyens_production", 
    "niveaux_stockage",
    "flux_interpays",
    "maintenances",
    "evenements_geopolitiques"
]

# Configuration de l'audience
AUDIENCE_CONFIG = {
    "target": "clients_grands_comptes_save",
    "knowledge_level": "intermediate",
    "frequency": "hebdomadaire",
    "focus": "fondamentaux_marche_energetique"
}

# Configuration Google Sheets (pour future intégration)
GOOGLE_SHEETS_CONFIG = {
    "auth_method": "oauth2",
    "scopes": [
        "https://www.googleapis.com/auth/spreadsheets",
        "https://www.googleapis.com/auth/drive"
    ],
    "credentials_file": "credentials.json",
    "token_file": "token.json"
}

# Configuration des métriques de qualité
QUALITY_METRICS = {
    "source_quality": {
        "ENTSO-E": 0.95,
        "GIE": 0.92,
        "Eurostat": 0.98,
        "RTE": 0.90,
        "Global Energy Monitor": 0.85
    },
    "data_freshness_thresholds": {
        "excellent": 24,  # heures
        "good": 48,
        "acceptable": 72,
        "poor": 168
    }
}

# Configuration des graphiques
GRAPH_CONFIG = {
    "default_type": "line_chart",
    "colors": ["#1a73e8", "#34a853", "#ea4335", "#ff9800", "#9c27b0"],
    "height": 300,
    "responsive": True,
    "export_formats": ["PNG", "SVG"]
}

# Configuration des sections de contenu
CONTENT_SECTIONS = [
    {
        "id": "market_overview",
        "title": "Vue d'ensemble du marché énergétique européen",
        "required": True,
        "has_metrics": True
    },
    {
        "id": "price_analysis", 
        "title": "Analyse des prix : Gaz et Électricité",
        "required": True,
        "has_metrics": False
    },
    {
        "id": "supply_demand",
        "title": "Équilibre Offre-Demande",
        "required": True,
        "has_metrics": True
    },
    {
        "id": "storage_levels",
        "title": "Niveaux de Stockage : Situation Confortable",
        "required": True,
        "has_metrics": True
    },
    {
        "id": "geopolitical",
        "title": "Événements Géopolitiques : Impact Modéré",
        "required": True,
        "has_metrics": False
    }
]

# Configuration des insights clés
INSIGHTS_CONFIG = {
    "max_insights": 5,
    "min_length": 10,
    "max_length": 100,
    "required_topics": [
        "prix",
        "stockage", 
        "offre_demande",
        "geopolitique",
        "renouvelables"
    ]
}

# Configuration du prompt HTML
HTML_PROMPT_CONFIG = {
    "include_responsive": True,
    "include_accessibility": True,
    "include_google_fonts": True,
    "include_metrics_grid": True,
    "include_graph_placeholders": True,
    "include_cta_section": True,
    "include_footer": True
}

# Configuration de l'environnement
ENVIRONMENT = os.getenv("ENVIRONMENT", "development")
DEBUG = os.getenv("DEBUG", "False").lower() == "true"

# Configuration des logs
LOGGING_CONFIG = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {
        "standard": {
            "format": "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
        },
    },
    "handlers": {
        "default": {
            "level": "INFO",
            "formatter": "standard",
            "class": "logging.StreamHandler",
        },
        "file": {
            "level": "INFO",
            "formatter": "standard",
            "class": "logging.FileHandler",
            "filename": "logs/newsletter_agents.log",
            "mode": "a"
        }
    },
    "loggers": {
        "": {
            "handlers": ["default", "file"],
            "level": "INFO",
            "propagate": False
        }
    }
} 