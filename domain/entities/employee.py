#Le cœur — l'entité métier pure
#Employee est l'objet central.
# Il représente ce qu'est un employé dans le langage
# de l'entreprise. Il contient de la logique métier
# pure : is_valid(), full_name(), has_email().
# Aucune dépendance technique.

# domain/entities/employee.py
from dataclasses import dataclass, field

@dataclass
class Employee:
    first_name: str
    last_name:  str
    email:      str = None
    id:         int = field(default=None)

    def full_name(self) -> str:
        return f"{self.first_name} {self.last_name}"

    def has_email(self) -> bool:
        return self.email is not None and "@" in self.email

    def is_valid(self) -> bool:
        return (
            bool(self.first_name and self.first_name.strip()) and
            bool(self.last_name  and self.last_name.strip())
        )