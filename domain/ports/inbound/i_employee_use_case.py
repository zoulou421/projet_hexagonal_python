#Le port entrant — ce que le domaine OFFRE
#IEmployeeUseCase est une interface ABC.
# Elle définit toutes les actions que l'extérieur
# peut demander au domaine : créer, lire, modifier,
# supprimer un employé. C'est le contrat que
# les adapters inbound (CLI, API...) vont appeler.

# domain/ports/inbound/i_employee_use_case.py
from abc import ABC, abstractmethod

class IEmployeeUseCase(ABC):

    @abstractmethod
    def create_employee(self, first_name, last_name, email=None) -> dict:
        pass

    @abstractmethod
    def get_employee_by_id(self, id: int) -> dict:
        pass

    @abstractmethod
    def get_all_employees(self) -> list:
        pass

    @abstractmethod
    def update_employee(self, id, first_name, last_name, email=None) -> dict:
        pass

    @abstractmethod
    def delete_employee(self, id: int) -> None:
        pass

#💡 Pourquoi "inbound" ? Parce que c'est la porte
# d'entrée dans le domaine.
# Le monde extérieur entre par ici.
# Inbound = qui entre dans l'hexagone. Ce port est défini par le domaine lui-même — pas par la CLI ou l'API.
#📌 Règle hexagonale : le port entrant est écrit par le domaine.
# Il dit 'voici ce que tu peux me demander'. Pas l'inverse.