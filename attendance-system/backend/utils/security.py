from cryptography.fernet import Fernet
import os

AES_KEY = os.getenv("AES_KEY", Fernet.generate_key())
fernet = Fernet(AES_KEY)

def encrypt_field(data: str) -> str:
    return fernet.encrypt(data.encode()).decode()

def decrypt_field(token: str) -> str:
    return fernet.decrypt(token.encode()).decode()
