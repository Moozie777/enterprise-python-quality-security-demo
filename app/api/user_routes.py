from flask import Blueprint, request
from app.services.user_service import create_user

user_bp = Blueprint("users", __name__)

@user_bp.route("/", methods=["POST"])
def create():
    name = request.args.get("name")
    password = request.args.get("password")
    age = request.args.get("age")

    return create_user(name, password, age)
