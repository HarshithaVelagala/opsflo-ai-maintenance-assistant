# OpsFlo – Assumptions, Trade-offs and Production Improvements

## 1. Assumptions

- Maintenance complaints are provided as text in English.
- Each complaint is classified into one primary category: Electrical, Mechanical, Sensor, or Unknown.
- Priority levels are Low, Medium, and High.
- Gemini AI is used to analyze complaints and select appropriate tools.
- Downtime and repair costs are calculated using values provided by the user.
- All cost calculations use INR.
- SQLite is sufficient for this assessment and local development.

## 2. Technical Trade-offs

- **Google Gemini API:** Provides AI-based complaint analysis and function calling. It requires internet access and a valid API key.
- **Pydantic:** Provides structured data validation and helps reject invalid inputs.
- **SQLite:** Simple and lightweight for local storage. A production system may require a server-based database.
- **Python tool functions:** Keep calculations deterministic and separate from AI-generated responses.
- **Rule-based report summary:** Keeps summarization simple but may not capture the full meaning of complex reports.

## 3. Production Improvements

- Add authentication and role-based access for maintenance staff and administrators.
- Use PostgreSQL for scalable database storage.
- Add retry handling, API timeout management, and improved error handling.
- Introduce equipment-specific maintenance history and analytics.
- Add a web dashboard for monitoring complaints and maintenance activities.
- Implement predictive maintenance using historical equipment data.
- Add monitoring, automated backups, and secure secret management.
- Expand automated tests to cover complete agent workflows and API failure scenarios.

## 4. Conclusion

OpsFlo demonstrates AI-powered maintenance complaint classification, priority assignment, structured database storage, and Gemini function calling with executable Python tools. The current implementation provides a foundation that can be extended into a production-ready industrial maintenance platform.