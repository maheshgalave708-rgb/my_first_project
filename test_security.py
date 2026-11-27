from security import check_request

available = [3, 3, 2]
need = [3, 2, 2]

# Test 1: Valid request
print("TEST 1: VALID REQUEST")

request = [1, 0, 1]

approved, message = check_request(
    request, need, available
)

print(message)

# Test 2: Request exceeds available resources
print("\nTEST 2: RESOURCE LIMIT")

request = [5, 0, 0]

approved, message = check_request(
    request, need, available
)

print(message)

# Test 3: Negative resource request
print("\nTEST 3: INVALID REQUEST")

request = [-1, 0, 0]

approved, message = check_request(
    request, need, available
)

print(message)