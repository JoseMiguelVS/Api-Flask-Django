from services.firebase import db

def get_profile(uid):
    return db.child("users").child(uid).get().val()

def upsert_profile(uid, payload):
    db.child("users").child(uid).update(payload)
    return {"uid": uid, **payload}
