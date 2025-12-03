# config/settings.py
import os
from dotenv import load_dotenv

# Cargar variables desde .env
load_dotenv()

class Settings:
    FLASK_ENV = os.getenv("FLASK_ENV", "development")
    PORT = int(os.getenv("PORT", "5000"))

    FIREBASE_WEB = {
        "apiKey": os.getenv("FIREBASE_API_KEY"),
        "authDomain": os.getenv("FIREBASE_AUTH_DOMAIN"),
        "databaseURL": os.getenv("FIREBASE_DB_URL"),   # ⚠️ aquí se asegura que no sea None
        "projectId": os.getenv("FIREBASE_PROJECT_ID"),
        "storageBucket": os.getenv("FIREBASE_STORAGE_BUCKET"),
        "messagingSenderId": os.getenv("FIREBASE_SENDER_ID"),
        "appId": os.getenv("FIREBASE_APP_ID"),
    }

    FIREBASE_ADMIN_CRED_PATH = os.getenv("FIREBASE_ADMIN_CRED_PATH")
    ALLOW_ORIGINS = os.getenv("ALLOW_ORIGINS", "").split(",")

settings = Settings()
