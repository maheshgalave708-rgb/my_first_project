from security import (
    check_request,
    classify_event,
    detect_suspicious_activity
)

available = [3, 3]
need = [3, 2]

print("TEST 1: VALID REQUEST")

result, message = check_request(
    [1, 1], need, available
)

print(message)

print("\nTEST 2: INVALID REQUEST")

result, message = check_request(
    [-1, 0], need, available
)

print(message)
print("Severity:", classify_event(message))

print("\nTEST 3: SUSPICIOUS ACTIVITY")

print(detect_suspicious_activity(5))