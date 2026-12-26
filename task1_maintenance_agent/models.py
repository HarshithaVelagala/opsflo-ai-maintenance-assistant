
from enum import Enum
from datetime import datetime, timezone

from pydantic import BaseModel, Field


class IssueCategory(str, Enum):
    ELECTRICAL = "Electrical"
    MECHANICAL = "Mechanical"
    SENSOR = "Sensor"
    UNKNOWN = "Unknown"


class PriorityLevel(str, Enum):
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"


class MaintenanceAnalysis(BaseModel):

    complaint: str = Field(
        min_length=5,
        description="Original maintenance complaint"
    )

    category: IssueCategory

    priority: PriorityLevel

    explanation: str = Field(
        min_length=5,
        description="Reason for the classification and priority"
    )

    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )
