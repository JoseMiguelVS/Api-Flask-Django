def require_fields(payload: dict, fields: list):
    missing = [f for f in fields if payload.get(f) is None]
    return missing
