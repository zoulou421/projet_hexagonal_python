# adapters/__init__.py
from .inbound  import CLIAdapter
from .outbound import SQLiteAdapter

__all__ = [
    "CLIAdapter",
    "SQLiteAdapter",
]