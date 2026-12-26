from task1_maintenance_agent.database import get_all_analyses

records = get_all_analyses()

print("\n===== STORED MAINTENANCE RECORDS =====")

for record in records:
    print(record)