#Le port sortant — ce que le domaine DEMANDE
#IEmployeeRepository est aussi une interface ABC.
# Elle définit ce dont le domaine a besoin
# de l'extérieur : sauvegarder, trouver, mettre à jour, supprimer.
# Le domaine ne sait pas si c'est SQLite
# ou PostgreSQL qui répond — il s'en fiche.

# domain/ports/outbound/i_employee_repository.py
from abc import ABC, abstractmethod
from domain.entities import Employee

class IEmployeeRepository(ABC):

    @abstractmethod
    def save(self, employee: Employee) -> Employee:
        pass

    @abstractmethod
    def find_by_id(self, id: int) -> Employee:
        pass

    @abstractmethod
    def find_all(self) -> list[Employee]:
        pass

    @abstractmethod
    def update(self, employee: Employee) -> Employee:
        pass

    @abstractmethod
    def delete(self, id: int) -> None:
        pass
#💡 Pourquoi "outbound" ? Parce que c'est la porte
# de sortie du domaine
# vers l'extérieur. Le domaine sort pour
# demander un service. Outbound = qui sort de l'hexagone.
# C'est la grande différence avec les couches : ici, c'est le domaine qui possède ce contrat, pas l'infrastructure.
#📌 Règle hexagonale : le domaine définit lui-même
# ce dont il a besoin. L'adapter vient s'y conformer — jamais
# l'inverse.