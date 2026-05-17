# application/dtos/employee_response_dto.py
from dataclasses import dataclass, field


@dataclass
class EmployeeResponseDTO:
    """
    Transporte les données SORTANTES.
    Vient du use case vers
    l'adapter inbound (CLI, API...).

    Contient uniquement :
    - les données formatées pour l'affichage
    - full_name calculé automatiquement
    """

    id:         int
    first_name: str
    last_name:  str
    email:      str = None
    full_name:  str = field(default=None, init=False)

    def __post_init__(self):
        """Calculé automatiquement à la création"""
        self.full_name = f"{self.first_name} {self.last_name}"

    def to_dict(self) -> dict:
        """
        Convertit le DTO en dictionnaire.
        Utile pour les APIs REST qui
        retournent du JSON.
        """
        return {
            "id":         self.id,
            "first_name": self.first_name,
            "last_name":  self.last_name,
            "email":      self.email,
            "full_name":  self.full_name,
        }

    def __repr__(self):
        return (
            f"EmployeeResponseDTO("
            f"id={self.id}, "
            f"full_name={self.full_name}, "
            f"email={self.email})"
        )