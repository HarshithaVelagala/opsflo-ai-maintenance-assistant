
import os
import json

from dotenv import load_dotenv
from google import genai
from google.genai import types

from .tools import (
    calculate_downtime,
    estimate_repair_cost,
    generate_summary
)

from .logger import (
    log_tool_execution,
    log_agent_decision,
    log_error
)

from .schemas import AgentResponse


load_dotenv()


AVAILABLE_TOOLS = {
    "calculate_downtime": calculate_downtime,
    "estimate_repair_cost": estimate_repair_cost,
    "generate_summary": generate_summary
}


TOOL_DECLARATIONS = types.Tool(
    function_declarations=[
        types.FunctionDeclaration(
            name="calculate_downtime",
            description="Calculate production downtime loss in INR.",
            parameters_json_schema={
                "type": "object",
                "properties": {
                    "hours": {
                        "type": "number",
                        "description": "Number of downtime hours"
                    },
                    "cost_per_hour": {
                        "type": "number",
                        "description": "Production loss cost per hour in INR"
                    }
                },
                "required": ["hours", "cost_per_hour"]
            }
        ),
        types.FunctionDeclaration(
            name="estimate_repair_cost",
            description="Calculate total equipment repair cost.",
            parameters_json_schema={
                "type": "object",
                "properties": {
                    "parts_cost": {
                        "type": "number",
                        "description": "Cost of replacement parts in INR"
                    },
                    "labor_cost": {
                        "type": "number",
                        "description": "Technician labor cost in INR"
                    }
                },
                "required": ["parts_cost", "labor_cost"]
            }
        ),
        types.FunctionDeclaration(
            name="generate_summary",
            description="Generate a short summary of a maintenance report.",
            parameters_json_schema={
                "type": "object",
                "properties": {
                    "report_text": {
                        "type": "string",
                        "description": "Full maintenance report text"
                    }
                },
                "required": ["report_text"]
            }
        )
    ]
)


def run_agent(user_request: str) -> dict:

    if not user_request or len(user_request.strip()) < 5:
        raise ValueError("Please enter a valid request.")

    api_key = os.getenv("GEMINI_API_KEY")
    model_name = os.getenv(
        "GEMINI_MODEL",
        "gemini-3.5-flash-lite"
    )

    if not api_key:
        raise ValueError("GEMINI_API_KEY is missing.")

    client = genai.Client(api_key=api_key)

    history = [
        types.Content(
            role="user",
            parts=[types.Part.from_text(text=user_request)]
        )
    ]

    executed_tools = []
    tool_results = []

    try:
        for _ in range(5):

            response = client.models.generate_content(
                model=model_name,
                contents=history,
                config=types.GenerateContentConfig(
                    tools=[TOOL_DECLARATIONS],
                    temperature=0.1,
                    system_instruction="""
                    You are OpsFlo, an industrial maintenance assistant.

                    Understand the user's request and select the
                    most appropriate available tool.

                    Available tools:
                    1. calculate_downtime
                    2. estimate_repair_cost
                    3. generate_summary

                    Use a tool when the request requires its operation.
                    Never invent calculation results.
                    Explain the result clearly to the user.
                    """
                )
            )

            if not response.candidates:
                raise ValueError("Gemini returned no response.")

            model_content = response.candidates[0].content
            history.append(model_content)

            function_calls = [
                part.function_call
                for part in model_content.parts
                if part.function_call
            ]

            if not function_calls:

                final_text = response.text or (
                    "The request was processed."
                )

                result = AgentResponse(
                    user_request=user_request,
                    selected_tool=", ".join(executed_tools) or "None",
                    tool_result={
                        "executions": tool_results
                    },
                    final_response=final_text,
                    success=True
                )

                return result.model_dump(mode="json")

            function_response_parts = []

            for function_call in function_calls:

                tool_name = function_call.name
                arguments = dict(function_call.args or {})

                log_agent_decision(
                    user_request,
                    tool_name
                )

                if tool_name not in AVAILABLE_TOOLS:
                    raise ValueError(
                        f"Unknown tool requested: {tool_name}"
                    )

                selected_function = AVAILABLE_TOOLS[tool_name]

                tool_result = selected_function(**arguments)

                executed_tools.append(tool_name)
                tool_results.append(tool_result)

                log_tool_execution(
                    tool_name,
                    arguments,
                    tool_result
                )

                function_response_parts.append(
                    types.Part.from_function_response(
                        name=tool_name,
                        response=tool_result
                    )
                )

            # Important: Gemini expects the function response
            # in a user-role message in this API flow.
            history.append(
                types.Content(
                    role="user",
                    parts=function_response_parts
                )
            )

        raise RuntimeError(
            "Agent reached the maximum number of tool-calling steps."
        )

    except Exception as error:
        log_error(str(error))
        raise

    finally:
        client.close()


if __name__ == "__main__":

    print("=" * 50)
    print("       OPSFLO AI TOOL-CALLING AGENT")
    print("=" * 50)

    user_request = input("\nEnter your request: ")

    try:
        result = run_agent(user_request)

        print("\nAgent Response:")
        print(json.dumps(result, indent=4))

    except Exception as error:
        print(f"\nError: {error}")
