import jwt

def generate_token(data):
    return jwt.encode(data, "secret", algorithm="HS256")
