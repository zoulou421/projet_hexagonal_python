#L'assemblage final — injection de dépendances
#app.py est le seul endroit où tout se connecte.
# On instancie chaque composant dans l'ordre,
# et on injecte les dépendances.
# C'est la seule ligne à changer si on remplace SQLite
# par PostgreSQL ou la CLI par une API REST.

from application.use_cases import EmployeeUseCase
# app.py — le seul endroit où tout se connaît
from database          import Database
from adapters.outbound import SQLiteAdapter
from adapters.inbound  import CLIAdapter

# 1. Infrastructure
db = Database()

# 2. Adapter outbound → implémente le port sortant
sqlite_adapter = SQLiteAdapter(db)

# 3. Use case → reçoit le port sortant par injection
use_case = EmployeeUseCase(repository=sqlite_adapter)

# 4. Adapter inbound → reçoit le port entrant par injection
cli = CLIAdapter(use_case=use_case)

# 5. Utilisation
cli.cmd_create("Bonevy", "BEBY", "bonevy@email.com")
cli.cmd_list()

# Demain : remplacer SQLite par PostgreSQL
# postgres_adapter = PostgreSQLAdapter(pg_conn)
# use_case = EmployeeUseCase(repository=postgres_adapter)
# UNE SEULE LIGNE change — rien d'autre