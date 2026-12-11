from fastapi import HTTPException, status, Request, BackgroundTasks
from sqlalchemy.orm import Session
from src.users.dtos import UserSchema, loginSchema
from src.users.models import UserModel
from src.utils.settings import settings
from datetime import datetime, timedelta
from pwdlib import PasswordHash
import jwt
from jwt.exceptions import InvalidTokenError
from src.utils.mail import send_email

password_hash = PasswordHash.recommended()


def verify_password(plain_password, hashed_password):
    return password_hash.verify(plain_password, hashed_password)


def get_password_hash(password):
    return password_hash.hash(password)


async def register(body: UserSchema, db: Session, bg_task:BackgroundTasks):

    is_user = db.query(UserModel).filter(UserModel.username == body.username).first()
    if is_user:
        raise HTTPException(status_code=400, detail="Username already exist")

    is_mail = db.query(UserModel).filter(UserModel.email == body.email).first()
    if is_mail:
        raise HTTPException(status_code=400, detail="Email already exist")

    hash_password = get_password_hash(body.password)

    new_user = UserModel(
        name=body.name,
        username=body.username,
        hashed_password=hash_password,
        email=body.email,
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    bg_task.add_task(send_email, [new_user.email])

    return new_user


def login_user(body: loginSchema, db: Session):
    user = db.query(UserModel).filter(UserModel.username == body.username).first()
    if not user:
        raise HTTPException( status_code=status.HTTP_401_UNAUTHORIZED,detail="Please Enter correct username")

    if not verify_password(body.password, user.hashed_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Please Enter correct Password")

    exp_time = datetime.now() + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)

    token = jwt.encode({"_id": user.id, "exp":exp_time.timestamp()}, settings.SECRET_KEY, settings.ALGORITHM)

    return {"token": token}

def is_authenticated(request:Request, db:Session):

    try:
        token=request.headers.get("authorization")
        if not token:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Unauthorized Access")
        
        token=token.split(" ")[-1]

        data=jwt.decode(token, settings.SECRET_KEY, settings.ALGORITHM)
        user_id=data.get("_id")

        user = db.query(UserModel).filter(UserModel.id == user_id).first()
        if not user:
            raise HTTPException( status_code=status.HTTP_401_UNAUTHORIZED,detail="userID not found")

        return user

    except InvalidTokenError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Unauthorized Access, token expire")

        
    