
from pydantic import BaseModel, EmailStr
from fastapi.security import OAuth2PasswordRequestForm
from fastapi import  Depends, HTTPException, APIRouter
from sqlalchemy.orm import Session

from url_shortner.database import get_session
from url_shortner.models.user import User
from url_shortner.security import hash_password, verify_password, create_access_token


router = APIRouter()

class UserCreate(BaseModel):
    email:EmailStr
    password:str


class UserLogin(BaseModel):
    email:EmailStr
    password:str


@router.post('/register',  status_code=201)
def register_user(user_data:UserCreate, session:Session=Depends(get_session)):
    
    # check if the same user exist
    is_user_exist = (session.query(User).filter(User.email == user_data.email).first())
    if is_user_exist:
        raise HTTPException(
            status_code=409,
            detail="Email already registered"
        )

    password_hashed = hash_password(user_data.password)

    #create SQLAlchemy User object
    user = User(email = user_data.email, hashed_password = password_hashed)

    # Add object database session
    session.add(user)

    # Insert arow in Database
    session.commit()

    # Refresh object to get generated ID
    session.refresh(user)


    return {
            "id": user.id,
            "email": str(user.email),
        }


@router.post('/login',  status_code=201)
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    session: Session = Depends(get_session)
):
# def login(user_data:UserLogin, session:Session = Depends(get_session)):
    user = (session.query(User).filter(User.email==form_data.username).first())

    if user is None:
            raise HTTPException(
                status_code=401,
                detail ="Invalid email or password "
            )

    if not verify_password(form_data.password, user.hashed_password):
          raise HTTPException(
              status_code=401,
              detail="Invalid email or password"
          )

    access_token = create_access_token(user.id)

    return {
          "access_token":access_token,
          "token_type":"bearer"
      }