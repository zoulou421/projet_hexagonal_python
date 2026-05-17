#L'adaptateur outbound — SQLite
#SQLiteAdapter implémente IEmployeeRepository (le port sortant).
# Il traduit les demandes du domaine en SQL.
# C'est le seul endroit du projet où on écrit des requêtes SQL.
# Le mapper convertit les rows SQLite en entités Employee.
# adapters/outbound/sqlite_adapter.py
from domain.entities               import Employee
from domain.ports.outbound         import IEmployeeRepository
from adapters.outbound.mappers     import EmployeeMapper      # ← ajouté
from exceptions                    import EmployeeNotFoundException  # ← ajouté


class SQLiteAdapter(IEmployeeRepository):
    """
    Adapter outbound — SQLite.
    Seul endroit du projet qui écrit du SQL.
    Implémente IEmployeeRepository (port sortant).
    """

    def __init__(self, db):
        self._db = db

    # ------------------------------------------------------------------ #
    #  CREATE                                                              #
    # ------------------------------------------------------------------ #
    def save(self, employee: Employee) -> Employee:
        with self._db.get_connection() as conn:
            cursor = conn.execute(
                """
                INSERT INTO employees (first_name, last_name, email)
                VALUES (:first_name, :last_name, :email)
                """,
                {
                    "first_name": employee.first_name,
                    "last_name":  employee.last_name,
                    "email":      employee.email,
                }
            )
            conn.commit()
            employee.id = cursor.lastrowid
            return employee

    # ------------------------------------------------------------------ #
    #  READ                                                                #
    # ------------------------------------------------------------------ #
    def find_by_id(self, id: int) -> Employee:
        with self._db.get_connection() as conn:
            cursor = conn.execute(
                "SELECT * FROM employees WHERE id = :id",
                {"id": id}
            )
            row = cursor.fetchone()
            if not row:
                raise EmployeeNotFoundException(id)  # ← import ajouté
            return EmployeeMapper.from_row(row)       # ← import ajouté

    def find_all(self) -> list[Employee]:             # ← méthode ajoutée
        with self._db.get_connection() as conn:
            cursor = conn.execute("SELECT * FROM employees")
            return EmployeeMapper.from_rows(cursor.fetchall())

    # ------------------------------------------------------------------ #
    #  UPDATE                                                              #
    # ------------------------------------------------------------------ #
    def update(self, employee: Employee) -> Employee:  # ← méthode ajoutée
        with self._db.get_connection() as conn:
            conn.execute(
                """
                UPDATE employees
                SET first_name = :first_name,
                    last_name  = :last_name,
                    email      = :email
                WHERE id = :id
                """,
                {
                    "first_name": employee.first_name,
                    "last_name":  employee.last_name,
                    "email":      employee.email,
                    "id":         employee.id,
                }
            )
            conn.commit()
            return employee

    # ------------------------------------------------------------------ #
    #  DELETE                                                              #
    # ------------------------------------------------------------------ #
    def delete(self, id: int) -> None:                 # ← méthode ajoutée
        with self._db.get_connection() as conn:
            conn.execute(
                "DELETE FROM employees WHERE id = :id",
                {"id": id}
            )
            conn.commit()
#💡Pourquoi "adapter" ? Parce qu'il adapte deux langages différents
# : le domaine parle "Employee",
# SQLite parle "tuple (1, 'Bonevy', 'BEBY', 'email')".
# L'adapter fait la traduction. Si on change pour PostgreSQL demain,
# on crée PostgreSQLAdapter — rien d'autre ne change.
#📌 Règle hexagonale : l'adapter outbound est le seul à connaître SQLite.
# Le domaine ne sait pas qu'il existe.