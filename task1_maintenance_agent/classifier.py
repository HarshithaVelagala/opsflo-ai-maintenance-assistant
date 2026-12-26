
import os
import json

from dotenv import load_dotenv
from google import genai
from google.genai import types
from pydantic import ValidationError

from .models import MaintenanceAnalysis


# Load API configuration from .env
load_dotenv()


def analyze_complaint(complaint: str) -> MaintenanceAnalysis:
    """
    Analyze a maintenance complaint using Gemini AI.
    Returns a validated MaintenanceAnalysis object.
    """

    if not complaint or len(complaint.strip()) < 5:
        raise ValueError(
            "Complaint must contain at least 5 characters."
        )

    api_key = os.getenv("GEMINI_API_KEY")
    model_name = os.getenv(
        "GEMINI_MODEL",
        "gemini-3.5-flash-lite"
    )

    if not api_key:
        raise ValueError(
            "GEMINI_API_KEY is missing. Check your .env file."
        )

    client = genai.Client(api_key=api_key)

    prompt = f"""
    You are an industrial maintenance analysis assistant.

    Analyze the following maintenance complaint.

    Complaint: {complaint}

    Follow these rules:

    1. Classify the issue into exactly one category:
       - Electrical
       - Mechanical
       - Sensor
       - Unknown

    2. Assign exactly one priority:
       - Low: Minor issue with no immediate operational risk.
       - Medium: Issue needs attention but is not immediately critical.
       - High: Serious issue involving safety, equipment damage,
         production stoppage, or urgent intervention.

    3. Do not invent facts that are not present in the complaint.
    4. If the issue cannot be identified, choose Unknown.
    5. Provide a short explanation for your decision.
    6. Preserve the original complaint.
    7. Do not generate the created_at field.
    """

    try:
        response = client.models.generate_content(
            model=model_name,
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                response_schema=MaintenanceAnalysis,
                temperature=0.1
            )
        )

        if response.parsed is not None:
            data = response.parsed

            if isinstance(data, MaintenanceAnalysis):
                data = data.model_dump()

            data = dict(data)
        else:
            if not response.text:
                raise ValueError(
                    "Gemini returned an empty response."
                )

            data = json.loads(response.text)

        # Python will generate the actual timestamp.
        data.pop("created_at", None)

        return MaintenanceAnalysis.model_validate(data)

    except ValidationError as error:
        raise ValueError(
            "Gemini returned invalid maintenance data."
        ) from error

    finally:
        client.close()
