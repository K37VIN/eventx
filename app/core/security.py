from fastapi import HTTPException
from pwdlib import PasswordHash
import jwt
from app.core.config import ACCESS_TOKEN_EXPIRE_MINUTES,SECRET_KEY,ALGORITHM
from datetime import datetime,timezone,timedelta

password_hash = PasswordHash.recommended()


def hash_password(password: str) -> str:
    return password_hash.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    return password_hash.verify(plain_password, hashed_password)

def create_access_token(data:dict):
    to_encode = data.copy()

    expire = datetime.now(timezone.utc) + timedelta(
        minutes=ACCESS_TOKEN_EXPIRE_MINUTES
    )

    to_encode.update({"exp":expire})

    token = jwt.encode(to_encode,SECRET_KEY,algorithm=ALGORITHM)

    return token


def verify_access_token(token:str):
    try:
        payload = jwt.decode(token,SECRET_KEY,algorithm=ALGORITHM)
        
        user_id = payload.get("sub")
        
        if not user_id:
            return None

    except jwt.InvalidTokenError:
        return None

    
        


    
