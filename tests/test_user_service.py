from app.services.user_service import create_user

def test_create_user():
    create_user("test", "password", 20)
