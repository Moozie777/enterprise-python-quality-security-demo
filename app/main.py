from flask import Flask
from app.api.user_routes import user_bp
from app.api.admin_routes import admin_bp
from app.api.health_routes import health_bp

app = Flask(__name__)

app.register_blueprint(user_bp, url_prefix="/users")
app.register_blueprint(admin_bp, url_prefix="/admin")
app.register_blueprint(health_bp, url_prefix="/health")
