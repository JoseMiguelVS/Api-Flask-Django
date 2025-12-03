from services.firebase import db

def list_products():
    res = db.child("products").get().val() or {}
    # Mapear a lista con id
    return [{"id": k, **v} for k, v in res.items()]

def create_product(payload):
    result = db.child("products").push(payload)
    return {"id": result["name"], **payload}

def get_product(product_id):
    return db.child("products").child(product_id).get().val()

def update_product(product_id, payload):
    db.child("products").child(product_id).update(payload)
    return {"id": product_id, **payload}

def delete_product(product_id):
    db.child("products").child(product_id).remove()
    return True
