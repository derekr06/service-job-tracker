import json

# we will put common response headers for success and error
def success(body, status_code = 200):
    return {
        "statusCode": status_code, 
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps(body)
    }

def error(message, status_code):
    return {
        "statusCode": status_code,
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps({"error": message})
    }
