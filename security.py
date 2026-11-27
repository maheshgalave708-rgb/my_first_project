from datetime import datetime

def check_request(request, need, available):

    if len(request) != len(need) or len(request) != len(available):
        return False, "Invalid request dimensions!"

    if any(not isinstance(x, int) or isinstance(x, bool) or x < 0 for x in request):
        return False, "Security Alert: Invalid request!"

    if any(request[i] > need[i] for i in range(len(request))):
        return False, "Request exceeds maximum need!"

    if any(request[i] > available[i] for i in range(len(request))):
        return False, "Resources are not available!"

    return True, "Request passed security checks!"


def detect_suspicious_activity(failed_attempts):

    if failed_attempts >= 5:
        return True

    return False


def classify_event(message):

    if "Invalid" in message or "dimensions" in message:
        return "HIGH"

    if "maximum need" in message:
        return "HIGH"

    if "not available" in message:
        return "MEDIUM"

    return "INFO"


def get_security_time():

    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")