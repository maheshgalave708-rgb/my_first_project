from database import (
    create_security_table,
    log_security_event,
    get_security_events
)

# Create security table
create_security_table()

# Save a test security event
log_security_event(
    "TEST SECURITY EVENT",
    "HIGH",
    "Testing security event logging"
)

# Display saved events
print("SECURITY EVENTS")

for event in get_security_events():
    print(event)