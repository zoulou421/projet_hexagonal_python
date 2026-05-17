#L'adaptateur inbound — CLI
#CLIAdapter reçoit les commandes de l'utilisateur
# et les traduit en appels vers IEmployeeUseCase(le port entrant).
# Il gère l'affichage et les erreurs. Il ne connaît pas le use case concret — seulement le port.
# adapters/inbound/cli_adapter.py
# adapters/inbound/cli_adapter.py
from domain.ports.inbound import IEmployeeUseCase
from exceptions           import (
    EmployeeNotFoundException,       # ← ajouté
    EmployeeValidationException,     # ← ajouté
)


class CLIAdapter:
    """
    Adapter inbound — CLI.
    Reçoit les commandes utilisateur via le terminal.
    Traduit vers le port entrant (IEmployeeUseCase).
    Ne connaît jamais le use case concret ni SQLite.
    """

    def __init__(self, use_case: IEmployeeUseCase):
        self._use_case = use_case

    # ------------------------------------------------------------------ #
    #  COMMANDES                                                           #
    # ------------------------------------------------------------------ #

    def cmd_create(self, first_name, last_name, email=None):
        try:
            result = self._use_case.create_employee(
                first_name, last_name, email)
            print(f"✅ Créé : {result}")
        except EmployeeValidationException as e:
            print(f"{e}")

    def cmd_get(self, id: int):
        try:
            result = self._use_case.get_employee_by_id(id)
            print(f"🔍 Trouvé : {result}")
        except EmployeeNotFoundException as e:
            print(f"{e}")

    def cmd_list(self):
        results = self._use_case.get_all_employees()
        if not results:
            print("📋 Aucun employé trouvé")
            return
        for emp in results:
            print(f"📋 {emp}")

    def cmd_update(self, id, first_name, last_name, email=None):
        try:
            result = self._use_case.update_employee(
                id, first_name, last_name, email)
            print(f"✏️  Mis à jour : {result}")
        except (EmployeeNotFoundException,
                EmployeeValidationException) as e:
            print(f"{e}")

    def cmd_delete(self, id: int):
        try:
            self._use_case.delete_employee(id)
            print(f"🗑️  Employé id={id} supprimé")
        except EmployeeNotFoundException as e:
            print(f"{e}")

#💡 Pourquoi "inbound" ? Parce que les actions arrivent de l'extérieur vers le domaine.
# La CLI est remplaçable : on pourrait brancher une API REST sur le même port entrant (IEmployeeUseCase)
# sans rien changer au domaine. C'est la puissance des ports et adapters.
#📌 Règle hexagonale : l'adapter inbound ne connaît que le port entrant.
# Jamais le use case concret, jamais SQLite.