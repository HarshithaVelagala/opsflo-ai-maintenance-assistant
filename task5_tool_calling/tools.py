
import re

from .schemas import (
    DowntimeInput,
    RepairCostInput,
    SummaryInput
)


def calculate_downtime(
    hours: float,
    cost_per_hour: float
) -> dict:
    """
    Calculate the financial loss caused by production downtime.
    """

    data = DowntimeInput.model_validate({
        "hours": hours,
        "cost_per_hour": cost_per_hour
    })

    total_loss = data.hours * data.cost_per_hour

    return {
        "tool_name": "calculate_downtime",
        "downtime_hours": data.hours,
        "cost_per_hour": data.cost_per_hour,
        "total_downtime_cost": round(total_loss, 2),
        "currency": "INR"
    }


def estimate_repair_cost(
    parts_cost: float,
    labor_cost: float
) -> dict:
    """
    Calculate the total estimated equipment repair cost.
    """

    data = RepairCostInput.model_validate({
        "parts_cost": parts_cost,
        "labor_cost": labor_cost
    })

    total_cost = data.parts_cost + data.labor_cost

    return {
        "tool_name": "estimate_repair_cost",
        "parts_cost": data.parts_cost,
        "labor_cost": data.labor_cost,
        "total_repair_cost": round(total_cost, 2),
        "currency": "INR"
    }


def generate_summary(report_text: str) -> dict:
    """
    Generate a short summary from a maintenance report.
    """

    data = SummaryInput.model_validate({
        "report_text": report_text
    })

    cleaned_text = " ".join(data.report_text.split())

    sentences = re.split(
        r'(?<=[.!?])\s+',
        cleaned_text
    )

    summary = " ".join(sentences[:2])

    if len(summary) > 300:
        summary = summary[:297] + "..."

    return {
        "tool_name": "generate_summary",
        "summary": summary,
        "original_length": len(cleaned_text)
    }
