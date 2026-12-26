
import sqlite3
from pathlib import Path

from .models import MaintenanceAnalysis


DATABASE_PATH = (
    Path(__file__).resolve().parent
    / "maintenance.db"
)


def get_connection():
    """Create a connection to the SQLite database."""
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():
    """Create the maintenance complaints table if it doesn't exist."""

    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS maintenance_complaints (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                complaint TEXT NOT NULL,
                category TEXT NOT NULL,
                priority TEXT NOT NULL,
                explanation TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        """)

        connection.commit()


def save_analysis(analysis: MaintenanceAnalysis) -> int:
    """Save a validated maintenance analysis and return its ID."""

    with get_connection() as connection:
        cursor = connection.execute("""
            INSERT INTO maintenance_complaints (
                complaint,
                category,
                priority,
                explanation,
                created_at
            )
            VALUES (?, ?, ?, ?, ?)
        """, (
            analysis.complaint,
            analysis.category.value,
            analysis.priority.value,
            analysis.explanation,
            analysis.created_at.isoformat()
        ))

        connection.commit()
        return cursor.lastrowid


def get_all_analyses():
    """Retrieve all stored maintenance analyses."""

    with get_connection() as connection:
        rows = connection.execute("""
            SELECT * FROM maintenance_complaints
            ORDER BY id DESC
        """).fetchall()

        return [dict(row) for row in rows]
