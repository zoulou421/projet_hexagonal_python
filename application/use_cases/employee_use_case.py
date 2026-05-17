#Le chef d'orchestre — le use case
#EmployeeUseCase implémente IEmployeeUseCase (le port entrant).
# Il reçoit les demandes, valide via le DTO
# , crée l'entité Employee, vérifie les règles métier
# , puis appelle le port sortant pour persister.
# Il ne connaît ni SQLite, ni la CLI.
# application/use_cases/employee_use_case.py
from domain.entities       import Employee
from domain.ports.inbound  import IEmployeeUseCase
from domain.ports.outbound import IEmployeeRepository
from application.dtos      import EmployeeRequestDTO, EmployeeResponseDTO  # ← corrigé
from exceptions            import EmployeeValidationException


class EmployeeUseCase(IEmployeeUseCase):
    """
    Chef d'orchestre — logique applicative.
    Implémente IEmployeeUseCase (port entrant).
    Dépend de IEmployeeRepository (port sortant).
    Ne connaît ni SQLite, ni la CLI.
    """

    def __init__(self, repository: IEmployeeRepository):
        self._repository = repository

    # ------------------------------------------------------------------ #
    #  CREATE                                                              #
    # ------------------------------------------------------------------ #
    def create_employee(self, first_name, last_name, email=None) -> dict:
        # 1. Valider le format via DTO
        dto = EmployeeRequestDTO(first_name, last_name, email)
        dto.validate()
        # 2. Créer l'entité domaine
        employee = Employee(
            first_name=first_name,
            last_name=last_name,
            email=email
        )
        # 3. Vérifier les règles métier
        if not employee.is_valid():
            raise EmployeeValidationException("Données invalides")
        # 4. Persister via le port sortant
        saved = self._repository.save(employee)
        # 5. Retourner un DTO réponse
        return self._to_response(saved).to_dict()

    # ------------------------------------------------------------------ #
    #  READ                                                                #
    # ------------------------------------------------------------------ #
    def get_employee_by_id(self, id: int) -> dict:      # ← ajouté
        employee = self._repository.find_by_id(id)
        return self._to_response(employee).to_dict()

    def get_all_employees(self) -> list:                 # ← ajouté
        employees = self._repository.find_all()
        return [self._to_response(e).to_dict() for e in employees]

    # ------------------------------------------------------------------ #
    #  UPDATE                                                              #
    # ------------------------------------------------------------------ #
    def update_employee(self, id, first_name, last_name, email=None) -> dict:  # ← ajouté
        # 1. Valider le format
        dto = EmployeeRequestDTO(first_name, last_name, email)
        dto.validate()
        # 2. Vérifier existence
        employee = self._repository.find_by_id(id)
        # 3. Modifier l'entité
        employee.first_name = first_name
        employee.last_name  = last_name
        employee.email      = email
        # 4. Persister
        updated = self._repository.update(employee)
        return self._to_response(updated).to_dict()

    # ------------------------------------------------------------------ #
    #  DELETE                                                              #
    # ------------------------------------------------------------------ #
    def delete_employee(self, id: int) -> None:          # ← ajouté
        self._repository.find_by_id(id)  # vérifie existence
        self._repository.delete(id)

    # ------------------------------------------------------------------ #
    #  MÉTHODE PRIVÉE                                                      #
    # ------------------------------------------------------------------ #
    def _to_response(self, employee: Employee) -> EmployeeResponseDTO:  # ← ajouté
        """Convertit une entité domaine en DTO réponse."""
        return EmployeeResponseDTO(
            id=employee.id,
            first_name=employee.first_name,
            last_name=employee.last_name,
            email=employee.email
        )
#💡Pourquoi "use_case" au lieu de "service" ? Un service est un concept technique flou.
# Un use case est un scénario utilisateur précis : "créer un employé", "supprimer un compte".
# C'est le vocabulaire métier, pas technique. Chaque méthode raconte une histoire.
#📌 Règle hexagonale : le use case dépend des PORTS (abstractions),
# jamais des implémentations concrètes (SQLite, CLI).