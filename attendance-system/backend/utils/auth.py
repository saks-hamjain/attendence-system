import jwt
import pyotp
import os
from passlib.hash import argon2

JWT_SECRET = os.getenv("JWT_SECRET", "your_jwt_secret")
JWT_ALGORITHM = "HS256"

# JWT encode/decode
async def create_jwt_token(data: dict):
    return jwt.encode(data, JWT_SECRET, algorithm=JWT_ALGORITHM)

def decode_jwt_token(token: str):
    return jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALGORITHM])

# Argon2 password hashing
async def hash_password(password: str) -> str:
    return argon2.hash(password)

async def verify_password(password: str, hash: str) -> bool:
    return argon2.verify(password, hash)

# TOTP for 2FA
async def generate_totp_secret():
    return pyotp.random_base32()

async def get_totp_uri(username: str, secret: str):
    return pyotp.totp.TOTP(secret).provisioning_uri(name=username, issuer_name="AttendanceSystem")

async def verify_totp(token: str, secret: str) -> bool:
    totp = pyotp.TOTP(secret)
    return totp.verify(token)
