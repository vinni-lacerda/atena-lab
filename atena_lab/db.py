import sqlite3
from pathlib import Path


def connect(database: str | Path) -> sqlite3.Connection:
    """Abra uma conexão SQLite. Quem chama é responsável por fechá-la."""
    connection = sqlite3.connect(database)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return connection
