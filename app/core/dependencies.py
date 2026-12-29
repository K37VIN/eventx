from app.database import SessionLocal
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordBearer
from fastapi import Depends,HTTPException
from app.models.user import User
from app.core.security import verify_access_token



oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login")


def get_db():

    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()



def get_current_user(token:str=Depends(oauth2_scheme),db:Session=Depends(get_db)):

    user_id = verify_access_token(token)

    if user_id is None:
        raise HTTPException(status_code=401,detail="Invalid or expired token")

    user = db.query(User).filter(User.id == int(user_id)).first()

    if user is None:
        raise HTTPException(
            status_code=401,
            detail="User not found"
        )

    return user


def required_roles(allowed_roles:list[str]):
    def role_checker(current_user:User = Depends(get_current_user)):
        if current_user.role not in allowed_roles:
            raise HTTPException(status=403,detail="You are forbidden to perform this action")

        return current_user

    return role_checker







    
    
    