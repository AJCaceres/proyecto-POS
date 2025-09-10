from flask import Flask, jsonify
from flask_cors import CORS
from flask_compress import Compress
from flask_jwt_extended import JWTManager
from app.core.config import Config
from app.core.json_loader import JsonLoader
from app.api.v1.health_bp import bp as health_bp
from app.api.v1.settings_bp import bp as settings_bp
from app.api.v1.content_bp import bp as content_bp
from app.api.v1.catalog_bp import bp as catalog_bp
from app.api.v1.checkout_bp import bp as checkout_bp
from app.api.v1.forms_bp import bp as forms_bp
from app.api.v1.auth_bp import bp as auth_bp


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config())

    # extensions
    CORS(app, origins=app.config.get('CORS_ORIGINS'))
    Compress(app)
    JWTManager(app)

    # init simple services
    app.json_loader = JsonLoader(config_path=app.config.get('CONFIGS_PATH'))

    # register blueprints
    app.register_blueprint(health_bp, url_prefix="/v1")
    app.register_blueprint(settings_bp, url_prefix="/v1")
    app.register_blueprint(content_bp, url_prefix="/v1")
    app.register_blueprint(catalog_bp, url_prefix="/v1")
    app.register_blueprint(checkout_bp, url_prefix="/v1")
    app.register_blueprint(forms_bp, url_prefix="/v1")
    app.register_blueprint(auth_bp, url_prefix="/v1")

    @app.route("/docs")
    def docs():
        return jsonify({"docs": "Swagger UI placeholder", "openapi": "/v1/openapi.json"})

    @app.route('/v1/openapi.json')
    def openapi():
        return app.send_static_file('openapi/swagger.json')

    return app


app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)
