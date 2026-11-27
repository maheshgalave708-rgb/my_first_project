from database import (
    create_database,
    log_activity,
    get_logs
)

# Create database
create_database()

# Store sample activities
log_activity(
    "P1", "CPU", 2, "APPROVED"
)

log_activity(
    "P2", "RAM", 4, "REJECTED"
)

# Display stored activities
print("RESOURCE ACTIVITY LOGS")

logs = get_logs()

for log in logs:
    print(log)