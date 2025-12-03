from flask import Blueprint, request
from core.middleware.auth import firebase_required
from core.utils.responses import ok, created, fail
from core.utils.validators import require_fields
from services.products_services import (
    list_products, create_product, get_product, update_product, delete_product
)

bp = Blueprint("products", __name__)

@bp.get("/")
def list_all():
    return ok(list_products())

@bp.post("/")
@firebase_required
def create():
    payload = request.get_json() or {}
    missing = require_fields(payload, ["nombre", "precio", "stock"])
    if missing:
        return fail(f"Missing fields: {missing}", 400)
    return created(create_product(payload))

@bp.get("/<string:product_id>")
def retrieve(product_id):
    product = get_product(product_id)
    return ok(product) if product else fail("Not found", 404)

@bp.put("/<string:product_id>")
@firebase_required
def update(product_id):
    payload = request.get_json() or {}
    return ok(update_product(product_id, payload))

@bp.delete("/<string:product_id>")
@firebase_required
def delete(product_id):
    delete_product(product_id)
    return ok({"deleted": True})
