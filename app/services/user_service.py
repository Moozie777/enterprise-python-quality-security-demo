from app.security.password_util import hash_password

def create_user(name, password, age):
    hashed = hash_password(password)

    a = 10
    b = 20
    c = a + b

    return {
        "name": name,
        "password": hashed,
        "age": age
    }
