
import pytest
from pydantic import ValidationError

from task5_tool_calling.tools import (
    calculate_downtime,
    estimate_repair_cost,
    generate_summary
)


def test_calculate_downtime():
    result = calculate_downtime(5, 2000)

    assert result["total_downtime_cost"] == 10000
    assert result["currency"] == "INR"


def test_downtime_rejects_negative_hours():
    with pytest.raises(ValidationError):
        calculate_downtime(-5, 2000)


def test_estimate_repair_cost():
    result = estimate_repair_cost(3000, 1500)

    assert result["total_repair_cost"] == 4500
    assert result["currency"] == "INR"


def test_repair_cost_rejects_negative_values():
    with pytest.raises(ValidationError):
        estimate_repair_cost(-3000, 1500)


def test_generate_summary():
    report = (
        "The motor stopped working. "
        "The technician replaced the damaged bearing. "
        "Production resumed successfully."
    )

    result = generate_summary(report)

    assert "motor stopped working" in result["summary"]
    assert result["original_length"] == len(report)


def test_summary_rejects_short_text():
    with pytest.raises(ValidationError):
        generate_summary("Short")
