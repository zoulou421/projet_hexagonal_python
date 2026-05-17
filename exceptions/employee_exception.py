# exceptions/employee_exception.py


class EmployeeNotFoundException(Exception):
    """
    Levée quand un employé est introuvable en base.

    QUI la lève ?
    → SQLiteAdapter (adapter outbound)
      quand find_by_id() ne trouve rien

    QUI la attrape ?
    → CLIAdapter (adapter inbound)
      pour afficher un message propre
    → RestAPIAdapter pour retourner un HTTP 404
    """
    def __init__(self, id: int):
        super().__init__(
            f"❌ Employé avec l'id '{id}' introuvable"
        )
        self.id = id  # on garde l'id pour pouvoir l'utiliser


class EmployeeAlreadyExistsException(Exception):
    """
    Levée si on tente d'insérer un employé
    qui existe déjà en base.

    QUI la lève ?
    → SQLiteAdapter ou Use Case
      avant d'insérer un doublon

    QUI la attrape ?
    → CLIAdapter ou RestAPIAdapter
    """
    def __init__(self, name: str):
        super().__init__(
            f"❌ L'employé '{name}' existe déjà"
        )
        self.name = name


class EmployeeValidationException(Exception):
    """
    Levée lors d'une erreur de validation.

    QUI la lève ?
    → EmployeeRequestDTO.validate()
      quand les données sont mal formées
    → EmployeeUseCase
      quand employee.is_valid() échoue

    QUI la attrape ?
    → CLIAdapter pour afficher l'erreur
    → RestAPIAdapter pour retourner un HTTP 400
    """
    def __init__(self, message: str):
        super().__init__(
            f"❌ Erreur de validation : {message}"
        )
        self.message = message