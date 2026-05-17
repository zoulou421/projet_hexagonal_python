# adapters/outbound/mappers/employee_mapper.py
from domain.entities import Employee


class EmployeeMapper:
    """
    Convertit les données techniques SQLite
    en entités du domaine Employee.

    RÔLE :
    SQLite retourne des tuples bruts :
    (1, 'Bonevy', 'BEBY', 'bonevy@email.com')

    Le mapper traduit ces tuples en objets Employee
    que le domaine comprend.

    APPARTIENT à l'adapter outbound car il connaît
    la structure technique de la base (ordre des colonnes).
    Le domaine ne sait pas comment les données sont stockées.
    """

    @staticmethod
    def from_row(row: tuple) -> Employee:
        """Une ligne SQLite → une entité Employee"""
        return Employee(
            id=row[0],
            first_name=row[1],
            last_name=row[2],
            email=row[3] if len(row) > 3 else None
        )

    @staticmethod
    def from_rows(rows: list) -> list[Employee]:
        """Plusieurs lignes SQLite → liste d'entités Employee"""
        return [EmployeeMapper.from_row(row) for row in rows]