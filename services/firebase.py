# services/firebase.py
import pyrebase
import firebase_admin
from firebase_admin import credentials, auth
from config.setting import settings

firebase = pyrebase.initialize_app(settings.FIREBASE_WEB)
db = firebase.database()
storage = firebase.storage()
web_auth = firebase.auth()

cred = credentials.Certificate(settings.FIREBASE_ADMIN_CRED_PATH)
firebase_admin.initialize_app(cred)

def verify_token(bearer: str):
    token = bearer.replace("Bearer ", "") if bearer else None
    if not token:
        return None
    try:
        return auth.verify_id_token(token)
    except Exception:
        return None
