
from .classifier import analyze_complaint
from .database import initialize_database, save_analysis


def process_complaint(complaint: str) -> dict:
    """
    Process a maintenance complaint:
    1. Initialize the database.
    2. Analyze the complaint using Gemini.
    3. Validate the result.
    4. Store the result in SQLite.
    5. Return structured JSON data.
    """

    initialize_database()

    # Analyze the complaint using Gemini
    analysis = analyze_complaint(complaint)

    # Save the validated result in the database
    record_id = save_analysis(analysis)

    # Convert the Pydantic model into a dictionary
    result = analysis.model_dump(mode="json")

    result["record_id"] = record_id

    return result


if __name__ == "__main__":
    import json

    print("====================================")
    print("   OPSFLO AI MAINTENANCE ASSISTANT")
    print("====================================")

    complaint = input("\nEnter maintenance complaint: ")

    try:
        result = process_complaint(complaint)

        print("\nMaintenance Analysis Result:")
        print(json.dumps(result, indent=4))

        print("\nResult successfully saved to SQLite!")

    except Exception as error:
        print(f"\nError: {error}")
