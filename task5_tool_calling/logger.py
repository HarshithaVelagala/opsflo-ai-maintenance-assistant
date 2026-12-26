
import json
import logging
from pathlib import Path


LOG_FILE = Path(__file__).resolve().parent / "tool_execution.log"


def get_logger():
    """Create and configure the tool execution logger."""

    logger = logging.getLogger("opsflo_tool_agent")
    logger.setLevel(logging.INFO)

    if not logger.handlers:
        handler = logging.FileHandler(
            LOG_FILE,
            encoding="utf-8"
        )

        formatter = logging.Formatter(
            "%(asctime)s - %(levelname)s - %(message)s"
        )

        handler.setFormatter(formatter)
        logger.addHandler(handler)

    return logger


def log_tool_execution(
    tool_name: str,
    arguments: dict,
    result: dict
):
    """Log tool name, arguments, and execution result."""

    logger = get_logger()

    logger.info(
        "TOOL EXECUTION: %s",
        json.dumps({
            "tool_name": tool_name,
            "arguments": arguments,
            "result": result
        }, ensure_ascii=False)
    )


def log_agent_decision(
    user_request: str,
    selected_tool: str
):
    """Log the agent's tool selection decision."""

    logger = get_logger()

    logger.info(
        "AGENT DECISION: %s",
        json.dumps({
            "user_request": user_request,
            "selected_tool": selected_tool
        }, ensure_ascii=False)
    )


def log_error(error: str):
    """Log tool execution errors."""

    logger = get_logger()
    logger.error("ERROR: %s", error)
