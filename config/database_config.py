# config/database_config.py
#Le point de départ — la configuration
#Ce package est chargé en tout premier.
#Il lit le fichier .env et expose les paramètres
#techniques (chemin de la base, timeout).
import os
from dotenv import load_dotenv
load_dotenv()

class DatabaseConfig:
    DB_PATH    = os.getenv("DB_PATH", "hexagonal.db")
    DB_TIMEOUT = int(os.getenv("DB_TIMEOUT", 30))

# config/__init__.py
#from .database_config import DatabaseConfig