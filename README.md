# OpsFlo – AI Maintenance Assistant

An AI-powered industrial maintenance assistant built using Python, Google Gemini API, Pydantic, and SQLite.

OpsFlo helps analyze industrial maintenance complaints, classify equipment issues, estimate priorities, calculate production downtime costs, estimate repair costs, and summarize maintenance reports.

## Features

### Task 1 – AI Maintenance Assistant
- Analyzes maintenance complaints using Google Gemini.
- Classifies issues into Electrical, Mechanical, Sensor, or Unknown.
- Assigns Low, Medium, or High priority.
- Generates an explanation for each classification.
- Validates structured responses using Pydantic.
- Stores maintenance records in SQLite.
- Automatically generates timestamps.

### Task 5 – Gemini Tool-Calling Agent
- Uses Gemini function calling to select appropriate Python tools.
- Calculates production downtime costs.
- Estimates equipment repair costs.
- Generates maintenance report summaries.
- Validates tool inputs using Pydantic.
- Logs agent decisions, tool executions, and errors.

## Technologies Used

- Python
- Google Gemini API
- Google Gen AI SDK
- Pydantic
- SQLite
- Python-dotenv
- Pytest
- Logging

## Project Structure

```text
opsflo-ai-maintenance-assistant/
│
├── task1_maintenance_agent/
│   ├── __init__.py
│   ├── agent.py
│   ├── classifier.py
│   ├── database.py
│   └── models.py
│
├── task5_tool_calling/
│   ├── __init__.py
│   ├── agent.py
│   ├── tools.py
│   ├── schemas.py
│   └── logger.py
│
├── tests/
│   ├── test_task1.py
│   └── test_task5_tools.py
│
├── docs/
│
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
└── check_database.py
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd opsflo-ai-maintenance-assistant
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the project root.

Add the following configuration:

```env
GEMINI_API_KEY=your_gemini_api_key_here
GEMINI_MODEL=gemini-3.5-flash-lite
```

Replace the placeholder with your own Google Gemini API key.

**Important:** Never commit your actual `.env` file or API key to GitHub.

## Running the Application

### Task 1 – AI Maintenance Assistant

```bash
python -m task1_maintenance_agent.agent
```

Example complaint:

```text
The motor is producing sparks and smoke during operation.
```

The assistant analyzes the complaint and returns:
- Issue category
- Priority level
- Explanation
- Timestamp
- Database record ID

### View Stored Maintenance Records

```bash
python check_database.py
```

### Task 5 – Tool-Calling Agent

```bash
python -m task5_tool_calling.agent
```

Example requests:

**Calculate downtime cost**

```text
Calculate downtime cost for 5 hours at 2000 rupees per hour.
```

**Estimate repair cost**

```text
Estimate repair cost if replacement parts cost 3000 rupees and technician labor costs 1500 rupees.
```

**Generate maintenance summary**

```text
Summarize this maintenance report: The factory conveyor motor stopped working during production.
```

## Automated Testing

Run all tests:

```bash
python -m pytest -v
```

Run Task 1 tests:

```bash
python -m pytest tests/test_task1.py -v
```

Run Task 5 tests:

```bash
python -m pytest tests/test_task5_tools.py -v
```

### Test Results

The project currently has 10 automated tests.

- Task 1: 4 tests passed.
- Task 5: 6 tests passed.
- Total: 10 tests passed.

## Database and Logging

**SQLite Database**

Maintenance complaint records are stored in:

```text
task1_maintenance_agent/maintenance.db
```

**Execution Logs**

Tool execution and agent decisions are recorded in:

```text
task5_tool_calling/tool_execution.log
```

## Security

- API credentials are stored in environment variables.
- `.env` should be excluded from version control.
- Pydantic validates incoming tool arguments.
- Invalid input is rejected before calculations are performed.

## Future Improvements

- Build a web-based maintenance dashboard.
- Add maintenance history and analytics.
- Support more industrial maintenance tools.
- Add equipment health monitoring.
- Integrate predictive maintenance capabilities.

## Author

Developed as part of the AI Developer Technical Assessment.

**Project:** OpsFlo – AI Maintenance Assistant  
**Selected Tasks:** Task 1 and Task 5