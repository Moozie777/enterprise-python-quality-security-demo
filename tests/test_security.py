from app.security.password_util import hash_password

def test_hash():
    hash_password("test")
