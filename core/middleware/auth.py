from functools import wraps
from flask import request, jsonify
from services.firebase import verify_token

def firebase_required(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        bearer = request.headers.get("Authorization")
        decoded = verify_token(bearer)
        if not decoded:
            return jsonify({"error": "Invalid or missing token"}), 401
        request.user = decoded
        return fn(*args, **kwargs)
    return wrapper
