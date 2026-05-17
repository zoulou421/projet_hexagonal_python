# database/connection.py
#L'infrastructure — pas un adapter
#Ce package gère uniquement la connexion SQLite.
# Il crée la table si elle n'existe pas.
# C'est de l'infrastructure pure
# — pas encore un adapter.
import sqlite3
from config import DatabaseConfig

class Database:
    """
    Infrastructure pure — pas un adapter.
    Gère uniquement la connexion SQLite.
    Crée la table si elle n'existe pas.

    Le domaine ne connaît jamais ce package.
    Seul l'adapter outbound (SQLiteAdapter) l'utilise.
    """

    def __init__(self):
        self.db_path  = DatabaseConfig.DB_PATH
        self.timeout  = DatabaseConfig.DB_TIMEOUT  # ← manquait
        self._initialize()

    def _initialize(self):
        """Crée les tables au premier démarrage."""
        with self.get_connection() as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS employees (
                    id         INTEGER PRIMARY KEY AUTOINCREMENT,
                    first_name TEXT    NOT NULL,
                    last_name  TEXT    NOT NULL,
                    email      TEXT
                )
            """)
            conn.commit()

    def get_connection(self):
        """Retourne une connexion SQLite fraîche."""
        return sqlite3.connect(self.db_path, timeout=self.timeout)  # ← corrigé

#💡 Attention : database/ n'est PAS un adapter outbound.
# C'est un outil technique que l'adapter outbound (SQLiteAdapter) va utiliser.
# Le domaine ne connaît jamais ce package. Seul l'adapter outbound l'utilise.
#📌 Règle hexagonale : l'infrastructure technique (connexion DB) est séparée de l'adapter.
# L'adapter l'utilise — il ne l'est pas.# database/connection.py
#L'infrastructure — pas un adapter
#Ce package gère uniquement la connexion SQLite.
# Il crée la table si elle n'existe pas.
# C'est de l'infrastructure pure
# — pas encore un adapter.
import sqlite3
from config import DatabaseConfig

class Database:
    def __init__(self):
        self.db_path = DatabaseConfig.DB_PATH
        self._initialize()

    def _initialize(self):
        with self.get_connection() as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS employees (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    first_name TEXT NOT NULL,
                    last_name  TEXT NOT NULL,
                    email      TEXT
                )
            """)
            conn.commit()

    def get_connection(self):
        return sqlite3.connect(self.db_path)

#💡 Attention : database/ n'est PAS un adapter outbound.
# C'est un outil technique que l'adapter outbound (SQLiteAdapter) va utiliser.
# Le domaine ne connaît jamais ce package. Seul l'adapter outbound l'utilise.
#📌 Règle hexagonale : l'infrastructure technique (connexion DB) est séparée de l'adapter.
# L'adapter l'utilise — il ne l'est pas.