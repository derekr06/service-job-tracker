# input validation 

def require_fields(data, fields):
    missing = [f for f in fields if f not in data]
    if missing:
        raise ValueError(f"Missing fields: {', '.join(missing)}")
