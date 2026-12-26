
from pydantic import BaseModel, Field, ConfigDict


class StrictSchema(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)


class DowntimeInput(StrictSchema):
    hours: float = Field(
        gt=0,
        description="Number of production downtime hours"
    )

    cost_per_hour: float = Field(
        ge=0,
        description="Production loss cost per hour"
    )


class RepairCostInput(StrictSchema):
    parts_cost: float = Field(
        ge=0,
        description="Total cost of replacement parts"
    )

    labor_cost: float = Field(
        ge=0,
        description="Total technician labor cost"
    )


class SummaryInput(StrictSchema):
    report_text: str = Field(
        min_length=10,
        description="Maintenance report text to summarize"
    )


class ToolResult(BaseModel):
    tool_name: str
    arguments: dict
    result: dict


class AgentResponse(BaseModel):
    user_request: str
    selected_tool: str
    tool_result: dict
    final_response: str
    success: bool
