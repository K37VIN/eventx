from fastapi import APIRouter,HTTPException,Depends
from app.core.dependencies import get_db,get_current_user
from sqlalchemy.orm import Session
from app.models.user import User
from app.schemas.user import UserCreate,UserResponse
from app.core.security import hash_password,create_access_token,verify_password
from fastapi.security import OAuth2PasswordRequestForm


router = APIRouter(prefix="/auth",tags=["Authentication"])


@router.post("/register",response_model=UserResponse,status_code=201)
def register_user(user_data:UserCreate,db:Session=Depends(get_db)):
    existing_user = db.query(User).filter(User.email == user_data.email).first()

    if existing_user:
        raise HTTPException(status_code=400,detail="User already registered")

    hashed_password = hash_password(user_data.password)

    new_user = User(
        username = user_data.username,
        email=user_data.email,
        hashed_password=hashed_password,
        role="customer"
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


@router.post("/login")
def login_user(form_data:OAuth2PasswordRequestForm=Depends(),db:Session=Depends(get_db)):
    user = db.query(User).filter(User.email == form_data.username).first()

    if not user:
        raise HTTPException(status_code=401,detail="Invalid email or password")

    if not verify_password(form_data.password,user.hashed_password):
        raise HTTPException(status_code=401,detail="Invalid email or password")

    access_token = create_access_token({"sub":str(user.id)})


    return{
        "access_token":access_token,
        "token_type":"bearer"
    }



@router.get("/me",response_model=UserResponse)
def get_my_profile(current_user:User = Depends(get_current_user)):
    return current_user




