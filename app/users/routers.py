from fastapi import APIRouter, HTTPException, status, Response

from ..users.schemas import UserAuthSchema
from ..users.dao import UsersDAO
from .auth import get_password_hash, authenticate_user, create_acces_token

router = APIRouter(
    prefix="/auth",
    tags=["Users & Authentication"]
)

@router.post("/register")
async def register_user(data: UserAuthSchema):
    existing_user = await UsersDAO.find_one_or_none(email=data.email)
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT, 
            detail="Username exist"    
        )
    hashed_password = get_password_hash(data.password)
    await UsersDAO.add(email=data.email, hashed_password=hashed_password)
    return None


@router.post("/login")
async def login_user(response: Response, user_data: UserAuthSchema):
    auth_user = await authenticate_user(user_data.email, user_data.password)
    if not auth_user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Not Authenticated")
    access_token =create_acces_token({"sub":auth_user.id})
    response.set_cookie("booking_access_token", access_token, httponly=True)
    return access_token

    
