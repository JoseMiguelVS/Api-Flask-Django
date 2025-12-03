from flask import Flask
from config.setting import settings
from core.security.cors import init_cors
from core.middleware.errors import init_error_handlers
from routes.products import bp as products_bp
from routes.carts import bp as carts_bp
from routes.users import bp as users_bp

def create_app():
    app = Flask(__name__)
    init_cors(app, settings.ALLOW_ORIGINS)
    init_error_handlers(app)

    app.register_blueprint(products_bp, url_prefix="/api/products")
    app.register_blueprint(carts_bp, url_prefix="/api/carts")
    app.register_blueprint(users_bp, url_prefix="/api/users")
    return app

app = create_app()

if __name__ == "__main__":
    app.run(port=settings.PORT, debug=(settings.FLASK_ENV == "development"))
