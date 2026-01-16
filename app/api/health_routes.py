from flask import Blueprint

health_bp = Blueprint("health", __name__)

@health_bp.route("/")
def health():
    x = None
    return x.upper()
