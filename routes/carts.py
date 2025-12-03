from flask import Blueprint, request
from core.middleware.auth import firebase_required
from core.utils.responses import ok, fail
from services.carts_services import get_cart, add_item, remove_item, clear_cart

bp = Blueprint("carts", __name__)

@bp.get("/")
@firebase_required
def my_cart():
    uid = request.user["uid"]
    return ok(get_cart(uid))

@bp.post("/add")
@firebase_required
def add():
    uid = request.user["uid"]
    p = request.get_json() or {}
    if not all(k in p for k in ["productId", "qty", "price"]):
        return fail("productId, qty, price required")
    return ok(add_item(uid, p["productId"], p["qty"], p["price"]))

@bp.post("/remove")
@firebase_required
def remove():
    uid = request.user["uid"]
    p = request.get_json() or {}
    if "productId" not in p:
        return fail("productId required")
    return ok(remove_item(uid, p["productId"]))

@bp.post("/clear")
@firebase_required
def clear():
    uid = request.user["uid"]
    clear_cart(uid)
    return ok({})
