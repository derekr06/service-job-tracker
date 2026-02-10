# role enforcement

def get_role(event):
    # Placeholder: role will come from request context later
    return event.get("headers", {}).get("X-Role")

def require_role(role, allowed):
    if role not in allowed:
        raise PermissionError("Forbidden")
