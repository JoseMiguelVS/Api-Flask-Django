from services.firebase import db

def get_cart(uid):
    cart = db.child("carts").child(uid).get().val() or {}
    # items: {productId: {qty, price}}
    return cart

def add_item(uid, product_id, qty, price):
    db.child("carts").child(uid).child("items").child(product_id).set({"qty": qty, "price": price})
    return get_cart(uid)

def remove_item(uid, product_id):
    db.child("carts").child(uid).child("items").child(product_id).remove()
    return get_cart(uid)

def clear_cart(uid):
    db.child("carts").child(uid).remove()
    return {}
