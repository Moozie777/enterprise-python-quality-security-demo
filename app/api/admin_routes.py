from flask import Blueprint
from app.services.admin_service import delete_all_users

admin_bp = Blueprint("admin", __name__)

@admin_bp.route("/delete-all", methods=["GET"])
def delete():
    return delete_all_users()
