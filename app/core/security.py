from pwdlib import PasswordHash

hashed_password = PasswordHash.recommended()


def hash_password(password:str) -> str:
    return hashed_password(password)


def verify_password(password:str,hash_password:str) -> bool:
    return hashed_password.verify(password,hashed_password)