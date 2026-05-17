# application/dtos/employee_request_dto.py
from dataclasses import dataclass
from exceptions  import EmployeeValidationException


@dataclass
class EmployeeRequestDTO:
    """
    Transporte les données ENTRANTES.
    Vient de l'adapter inbound (CLI, API...)
    vers le use case.

    Contient uniquement :
    - les données brutes
    - la validation du FORMAT (pas du métier)
    """

    first_name: str
    last_name:  str
    email:      str = None

    def validate(self):
        """
        Validation du FORMAT des données.
        Pas de logique métier ici —
        juste vérifier que les données
        sont bien formées.
        """
        if not self.first_name or not self.first_name.strip():
            raise EmployeeValidationException(
                "Le prénom est obligatoire")

        if not self.last_name or not self.last_name.strip():
            raise EmployeeValidationException(
                "Le nom est obligatoire")

        if self.email and "@" not in self.email:
            raise EmployeeValidationException(
                f"Email invalide : {self.email}")