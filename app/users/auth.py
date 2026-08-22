import jwt
from pwdlib import PasswordHash
from pydantic import EmailStr
from datetime import datetime, timedelta, UTC

from ..users.dao import UsersDAO
from ..config import settings

pwd_context = PasswordHash.recommended()

def get_password_hash(password: str) -> str:
    return pwd_context.hash(password)


def verify_password(plain_password: str, hashed_password: str)->bool:
    return pwd_context.verify(plain_password, hashed_password)


def create_acces_token(data: dict) -> str:
     to_encode = data.copy()
     expire = datetime.now(UTC) + timedelta(minutes=30)
     to_encode.update({"exp": expire})
     encoded_jwt = jwt.encode(to_encode, settings.secret_code, algorithm=settings.algorithm)
     return encoded_jwt


async def authenticate_user(email:EmailStr, password: str): 
    user = await UsersDAO.find_one_or_none(email=email)
    if not user or not verify_password(password, user.hashed_password):
            return None
    return user
