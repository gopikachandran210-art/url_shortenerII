from pwdlib import PasswordHash
from pwdlib.hashers.bcrypt import BcryptHasher

from dotenv import load_dotenv
from datetime import datetime, timedelta, timezone
import os
import jwt

load_dotenv()

# -------------------------
# JWT configuration
# -------------------------

SECRET_KEY = os.getenv("SECRET_KEY")

password_hash =PasswordHash((BcryptHasher(),))

# -------------------------
# Password hashing
# -------------------------

def hash_password(password:str)->str:
    return password_hash.hash(password)

def verify_password(password:str, hashed_password:str)->bool:
    return password_hash.verify(password, hashed_password)

# -------------------------
# JWT creation
# -------------------------


def create_access_token(user_id:int):
    pay_load = {"sub":str(user_id),
                "exp":datetime.now(timezone.utc)+timedelta(minutes=30)}

    token =jwt.encode(
        pay_load, 
        SECRET_KEY,
        algorithm="HS256"
    )
    return token