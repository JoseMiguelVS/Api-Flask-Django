from flask import Blueprint, request
from core.middleware.auth import firebase_required
from core.utils.responses import ok
from services.users_services import get_profile, upsert_profile

bp = Blueprint("users", __name__)

@bp.get("/me")
@firebase_required
def me():
    uid = request.user["uid"]
    return ok(get_profile(uid))

@bp.put("/me")
@firebase_required
def update_me():
    uid = request.user["uid"]
    payload = request.get_json() or {}
    return ok(upsert_profile(uid, payload))
