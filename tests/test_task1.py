
import pytest

from pydantic import ValidationError

from task1_maintenance_agent.models import (
    MaintenanceAnalysis,
    IssueCategory,
    PriorityLevel
)

from task1_maintenance_agent import database


def test_valid_maintenance_analysis():
    analysis = MaintenanceAnalysis(
        complaint="Motor is overheating during operation.",
        category=IssueCategory.MECHANICAL,
        priority=PriorityLevel.HIGH,
        explanation="Overheating may damage the equipment."
    )

    assert analysis.category == IssueCategory.MECHANICAL
    assert analysis.priority == PriorityLevel.HIGH
    assert analysis.created_at is not None


def test_invalid_short_complaint():
    with pytest.raises(ValidationError):
        MaintenanceAnalysis(
            complaint="Bad",
            category=IssueCategory.UNKNOWN,
            priority=PriorityLevel.LOW,
            explanation="Unknown issue."
        )


def test_invalid_category():
    with pytest.raises(ValidationError):
        MaintenanceAnalysis(
            complaint="Motor is making unusual noise.",
            category="InvalidCategory",
            priority=PriorityLevel.MEDIUM,
            explanation="The issue needs inspection."
        )


def test_database_save_and_retrieve(tmp_path, monkeypatch):
    # Use a temporary database so the real database is untouched.
    test_db = tmp_path / "test_maintenance.db"

    monkeypatch.setattr(
        database,
        "DATABASE_PATH",
        test_db
    )

    database.initialize_database()

    analysis = MaintenanceAnalysis(
        complaint="Motor is producing unusual noise.",
        category=IssueCategory.MECHANICAL,
        priority=PriorityLevel.MEDIUM,
        explanation="Unusual noise may indicate a mechanical issue."
    )

    record_id = database.save_analysis(analysis)

    records = database.get_all_analyses()

    assert record_id == 1
    assert len(records) == 1
    assert records[0]["complaint"] == analysis.complaint
    assert records[0]["category"] == "Mechanical"
    assert records[0]["priority"] == "Medium"
