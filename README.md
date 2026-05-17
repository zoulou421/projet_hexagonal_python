# 🏢 Employee Management — Architecture Hexagonale (Ports & Adapters)

> Projet Python implémentant l'**Architecture Hexagonale** d'Alistair Cockburn (2005).  
> Le domaine métier est au centre. Les détails techniques (SQLite, CLI) sont à la périphérie.

---

## 📋 Table des matières

- [Origine de l'architecture](#-origine-de-larchitecture)
- [Vocabulaire essentiel](#-vocabulaire-essentiel)
- [Structure du projet](#-structure-du-projet)
- [Les couches expliquées](#-les-couches-expliquées)
- [Flux des données](#-flux-des-données)
- [Différence avec l'architecture en couches](#-différence-avec-larchitecture-en-couches)
- [Prérequis et installation](#-prérequis-et-installation)
- [Utilisation](#-utilisation)
- [Résultat attendu](#-résultat-attendu)
- [Principes SOLID appliqués](#-principes-solid-appliqués)
- [Remplacer SQLite par PostgreSQL](#-remplacer-sqlite-par-postgresql)
- [Remplacer CLI par une API REST](#-remplacer-cli-par-une-api-rest)
- [Améliorations possibles](#-améliorations-possibles)

---

## 🎯 Origine de l'architecture

En **2005**, Alistair Cockburn constate un problème récurrent : le code métier est toujours mélangé avec les détails techniques (base de données, interface utilisateur). Changer de base de données fait tout s'effondrer. Tester la logique métier impose de démarrer toute l'infrastructure.

Sa solution : **mettre le domaine métier au centre**, et connecter le monde extérieur via des **ports** (contrats) et des **adapters** (traducteurs).

Le nom "hexagonale" vient uniquement du dessin qu'il utilisait — un hexagone avec des prises tout autour. Il aurait pu dessiner un cercle. L'hexagone est resté par convention.

> L'architecture est aussi appelée **Ports & Adapters** — c'est son vrai nom technique.

---

## 📖 Vocabulaire essentiel

| Terme | Définition | Dans ce projet |
|---|---|---|
| **Domain** | Code métier pur — règles de l'entreprise, sans technologie | `domain/` |
| **Entité** | Objet métier avec identité et logique pure | `Employee` |
| **Port entrant** | Contrat que le domaine offre au monde extérieur | `IEmployeeUseCase` |
| **Port sortant** | Contrat que le domaine demande au monde extérieur | `IEmployeeRepository` |
| **Adapter inbound** | Traduit une commande externe vers le port entrant | `CLIAdapter` |
| **Adapter outbound** | Implémente le port sortant avec une technologie concrète | `SQLiteAdapter` |
| **Use Case** | Scénario métier orchestré (= Service en architecture couches) | `EmployeeUseCase` |
| **DTO** | Objet de transfert de données entre les couches | `EmployeeRequestDTO` |
| **Mapper** | Convertit les données techniques en entités du domaine | `EmployeeMapper` |

> **Pourquoi `domain/` et pas `core/` ou `metier/` ?**  
> Le nom vient du DDD (Domain-Driven Design — Eric Evans, 2003). Vous pouvez l'appeler autrement — Python s'en fiche. Ce qui compte : ce dossier n'importe jamais `sqlite3`, `requests`, ou tout autre outil technique.

---

## 📁 Structure du projet

```
projet_hexagonal_python/
│
├── app.py                                  → Point d'entrée — assemblage final
│
├── .env                                    → Variables d'environnement (non versionné)
├── .env.example                            → Modèle de configuration
├── .gitignore
│
├── config/                                 → Configuration centralisée
│   ├── __init__.py
│   └── database_config.py                  → Lit DB_PATH et DB_TIMEOUT depuis .env
│
├── database/                               → Infrastructure SQLite
│   ├── __init__.py
│   └── connection.py                       → Connexion + création des tables
│
├── domain/                                 → LE CŒUR — ne dépend de rien
│   ├── __init__.py
│   ├── entities/
│   │   ├── __init__.py
│   │   └── employee.py                     → Entité métier pure
│   └── ports/
│       ├── __init__.py
│       ├── inbound/
│       │   ├── __init__.py
│       │   └── i_employee_use_case.py      → Port entrant (ce que le domaine offre)
│       └── outbound/
│           ├── __init__.py
│           └── i_employee_repository.py    → Port sortant (ce que le domaine demande)
│
├── application/                            → Logique applicative (orchestration)
│   ├── __init__.py
│   ├── use_cases/
│   │   ├── __init__.py
│   │   └── employee_use_case.py            → Implémente IEmployeeUseCase
│   └── dtos/
│       ├── __init__.py
│       ├── employee_request_dto.py         → Données entrantes + validation format
│       └── employee_response_dto.py        → Données sortantes + full_name calculé
│
├── adapters/                               → Traducteurs entre domaine et monde extérieur
│   ├── __init__.py
│   ├── inbound/
│   │   ├── __init__.py
│   │   └── cli_adapter.py                  → Adapter inbound — interface terminal
│   └── outbound/
│       ├── __init__.py
│       ├── sqlite_adapter.py               → Adapter outbound — base de données SQLite
│       └── mappers/
│           ├── __init__.py
│           └── employee_mapper.py          → Convertit Row SQLite → Employee
│
└── exceptions/                             → Exceptions métier transversales
    ├── __init__.py
    └── employee_exception.py               → NotFoundException, ValidationException...
```

---

## 🏗️ Les couches expliquées

### ① `config/` — Configuration

Premier package chargé. Lit le fichier `.env` et expose les paramètres techniques.  
Aucune couche n'écrit de valeurs "en dur" — tout passe par ici.

```python
class DatabaseConfig:
    DB_PATH    = os.getenv("DB_PATH", "hexagonal.db")
    DB_TIMEOUT = int(os.getenv("DB_TIMEOUT", 30))
```

---

### ② `database/` — Infrastructure

Gère la connexion SQLite et crée les tables au premier démarrage.  
**Ce n'est pas un adapter** — c'est un outil technique que l'adapter outbound utilise.  
Le domaine ne connaît jamais ce package.

---

### ③ `domain/entities/` — Le métier pur

`Employee` est le centre de l'hexagone. Il contient les règles métier de l'entreprise :

```python
def is_valid(self) -> bool:   # règle RH : prénom + nom obligatoires
def full_name(self) -> str:   # règle présentation : "Prénom Nom"
def has_email(self) -> bool:  # règle communication : email valide
```

**Imports autorisés** : uniquement `dataclasses` (module standard Python).  
**Jamais** : `sqlite3`, `requests`, `config`, ou tout framework externe.

---

### ④ `domain/ports/inbound/` — Ce que le domaine OFFRE

`IEmployeeUseCase` est une interface ABC. Elle définit les actions disponibles :  
`create_employee`, `get_employee_by_id`, `get_all_employees`, `update_employee`, `delete_employee`.

C'est le **contrat que les adapters inbound** (CLI, API REST...) vont appeler.  
Le domaine l'écrit lui-même — pas la CLI, pas l'API.

---

### ⑤ `domain/ports/outbound/` — Ce que le domaine DEMANDE

`IEmployeeRepository` est une interface ABC. Elle définit les besoins du domaine :  
`save`, `find_by_id`, `find_all`, `update`, `delete`.

Le domaine ne sait pas si c'est SQLite ou PostgreSQL qui répond — il s'en fiche.

---

### ⑥ `application/use_cases/` — Logique applicative

`EmployeeUseCase` implémente `IEmployeeUseCase` (port entrant) et orchestre les scénarios :

```
1. Valider le format via DTO
2. Créer l'entité domaine
3. Vérifier les règles métier (is_valid())
4. Persister via le port sortant
5. Retourner un DTO réponse
```

Ne connaît ni SQLite, ni la CLI. Dépend uniquement des ports (abstractions).

> **Use Case vs Service** : même rôle, vocabulaire différent.  
> "Service" = concept technique. "Use Case" = scénario utilisateur métier.

---

### ⑦ `application/dtos/` — Transport des données

| DTO | Direction | Rôle |
|---|---|---|
| `EmployeeRequestDTO` | Entrée → domaine | Reçoit et valide le **format** des données |
| `EmployeeResponseDTO` | Domaine → sortie | Formate la réponse + calcule `full_name` |

> La validation dans `RequestDTO` = validation du **format** (données bien formées).  
> La validation dans `Employee.is_valid()` = validation **métier** (règles de l'entreprise).

---

### ⑧ `adapters/outbound/` — Adapter SQLite

`SQLiteAdapter` implémente `IEmployeeRepository` (port sortant).  
**Seul endroit du projet qui écrit du SQL.**  
`EmployeeMapper` convertit les tuples SQLite en entités `Employee`.

---

### ⑨ `adapters/inbound/` — Adapter CLI

`CLIAdapter` reçoit les commandes du terminal et les traduit vers `IEmployeeUseCase`.  
Il gère l'affichage (`print`) et les erreurs (`try/except`).  
Ne connaît pas le use case concret — seulement le port entrant.

---

### ⑩ `exceptions/` — Package transversal

Les exceptions traversent toutes les couches — accessibles partout sans dépendance circulaire.

```
EmployeeNotFoundException      → levée par SQLiteAdapter, attrapée par CLIAdapter
EmployeeValidationException    → levée par RequestDTO ou UseCase, attrapée par CLIAdapter
EmployeeAlreadyExistsException → levée par SQLiteAdapter ou UseCase
```

---

## 🔄 Flux des données

### CREATE — Créer un employé

```
Utilisateur (terminal)
        │ cmd_create("Bonevy", "BEBY", "bonevy@email.com")
        ▼
CLIAdapter                          ← adapter inbound
        │ appelle le port entrant
        ▼
IEmployeeUseCase.create_employee()  ← port entrant
        │
        ▼
EmployeeRequestDTO.validate()       ← validation format
        │
        ▼
Employee(first_name, last_name)     ← entité métier créée
        │
        ▼
Employee.is_valid()                 ← règle métier vérifiée
        │ appelle le port sortant
        ▼
IEmployeeRepository.save()          ← port sortant
        │ implémenté par
        ▼
SQLiteAdapter → INSERT INTO ...     ← SQL exécuté
        │
        ▼
EmployeeMapper.from_row()           ← Row → Employee
        │
        ▼
EmployeeResponseDTO                 ← données formatées
        │ .to_dict()
        ▼
CLIAdapter → print("✅ Créé : ...")  ← affichage terminal
        │
        ▼
Utilisateur voit le résultat
```

---

## ⚖️ Différence avec l'architecture en couches

| | Architecture en couches | Architecture hexagonale |
|---|---|---|
| **Logique métier** | Dans `models/` (passive) | Dans `entities/` (active — méthodes métier) |
| **Interfaces** | Dans `interfaces/` (séparées) | Dans `domain/ports/` (possédées par le domaine) |
| **Service** | `EmployeeService` (classe normale) | `EmployeeUseCase` (implémente un port) |
| **Repository** | `EmployeeRepository` | `SQLiteAdapter` (adapter outbound) |
| **Point d'entrée** | `app.py` appelle le service directement | `CLIAdapter` traduit vers le port entrant |
| **Remplacement DB** | Modifier plusieurs fichiers | Créer un nouvel adapter outbound |
| **Remplacement UI** | Modifier `app.py` | Créer un nouvel adapter inbound |

---

## 🚀 Prérequis et installation

### 1. Cloner le dépôt

```bash
git clone https://github.com/votre-username/projet_hexagonal_python.git
cd projet_hexagonal_python
```

### 2. Créer un environnement virtuel

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Installer les dépendances

```bash
pip install python-dotenv
```

### 4. Configurer `.env`

```bash
cp .env.example .env
```

Contenu du fichier `.env` :

```env
DB_PATH=hexagonal.db
DB_TIMEOUT=30
```

### 5. Lancer le projet

```bash
python app.py
```

---

## 🖥️ Utilisation

```python
# app.py — assemblage par injection de dépendances
from database.connection                     import Database
from adapters.outbound.sqlite_adapter        import SQLiteAdapter
from adapters.inbound.cli_adapter            import CLIAdapter
from application.use_cases.employee_use_case import EmployeeUseCase

db       = Database()
sqlite   = SQLiteAdapter(db)
use_case = EmployeeUseCase(repository=sqlite)
cli      = CLIAdapter(use_case=use_case)

cli.cmd_create("Bonevy", "BEBY", "bonevy@email.com")
cli.cmd_get(1)
cli.cmd_list()
cli.cmd_update(1, "Bonevy", "UPDATED", "new@email.com")
cli.cmd_delete(1)
```

---

## ✅ Résultat attendu

```
✅ Créé : {'id': 1, 'first_name': 'Bonevy', 'last_name': 'BEBY', 'full_name': 'Bonevy BEBY', ...}
✅ Créé : {'id': 2, 'first_name': 'Alice',  'last_name': 'SMITH', ...}
🔍 Trouvé : {'id': 1, 'full_name': 'Bonevy BEBY', ...}
📋 {'id': 1, 'full_name': 'Bonevy BEBY', ...}
📋 {'id': 2, 'full_name': 'Alice SMITH', ...}
✏️  Mis à jour : {'id': 1, 'full_name': 'Bonevy UPDATED', ...}
🗑️  Employé id=2 supprimé
❌ Employé avec l'id '999' introuvable
❌ Erreur de validation : Le prénom est obligatoire
```

---

## 🧱 Principes SOLID appliqués

| Principe | Application dans ce projet |
|---|---|
| **S** — Single Responsibility | Chaque classe a un seul rôle : `CLIAdapter` affiche, `SQLiteAdapter` persiste, `Employee` contient le métier |
| **O** — Open/Closed | Nouvel adapter = nouveau fichier, rien ne change dans le domaine |
| **L** — Liskov Substitution | `SQLiteAdapter` remplace `IEmployeeRepository` sans casser le use case |
| **I** — Interface Segregation | `IEmployeeUseCase` et `IEmployeeRepository` sont des contrats séparés et précis |
| **D** — Dependency Inversion | `EmployeeUseCase` dépend de `IEmployeeRepository` (abstraction), jamais de `SQLiteAdapter` (concret) |

---

## 🔄 Remplacer SQLite par PostgreSQL

Grâce aux ports, un seul fichier change :

```python
# Créer un nouvel adapter outbound
class PostgreSQLAdapter(IEmployeeRepository):
    def save(self, employee): ...
    def find_by_id(self, id): ...
    def find_all(self): ...
    def update(self, employee): ...
    def delete(self, id): ...

# app.py — UNE SEULE LIGNE change
postgres = PostgreSQLAdapter(pg_connection)
use_case = EmployeeUseCase(repository=postgres)  # ← ici
cli      = CLIAdapter(use_case=use_case)         # ← rien ne change
```

Le domaine, les ports, les use cases, les DTOs → **rien ne change**.

---

## 🌐 Remplacer CLI par une API REST

```python
# Créer un nouvel adapter inbound
from fastapi import FastAPI

class RestAPIAdapter:
    def __init__(self, use_case: IEmployeeUseCase):
        self._use_case = use_case
        self.router = FastAPI()

# app.py — UNE SEULE LIGNE change
api = RestAPIAdapter(use_case=use_case)  # ← ici
# cli = CLIAdapter(use_case=use_case)   ← remplacé
```

---

## 🚀 Améliorations possibles

- [ ] Ajouter un `RestAPIAdapter` avec **FastAPI**
- [ ] Remplacer SQLite par **PostgreSQL**
- [ ] Ajouter des **tests unitaires** avec `pytest`
- [ ] Ajouter un système de **logging**
- [ ] Implémenter la **pagination** dans `get_all_employees()`
- [ ] Ajouter **Docker** pour la conteneurisation
- [ ] Mettre en place une **CI/CD** avec GitHub Actions
- [ ] Passer à **CQRS** comme prochaine architecture

---

## 👤 Professeur

**Bonevy BEBY**  
📧 bonevybeby@gmail.com  
🔗 [GitHub](https://github.com/zoulou421)  
🔗 [LinkedIn](https://linkedin.com/in/bonevybeby)

---

## 📄 Licence

Ce projet est sous licence **MIT**.

---

> 💡 **Note** : Ce projet a été réalisé dans le cadre de travaux pratiques à **SWISS UMEF University**.  
> Il illustre l'architecture **Hexagonale (Ports & Adapters)** d'Alistair Cockburn en Python,  
> après maîtrise de l'**architecture en couches** (DTOs, Mappers, Interfaces, Repository, Service).
