from fastapi import APIRouter, Depends
from schemas.user import UserCreateSchema
from db.core import DbSession
from typing import Annotated
from fastapi.security import OAuth2PasswordRequestForm
from schemas.token import Token
import config
import services.authentication as service

router = APIRouter(
    prefix = "/auth",
    tags = ["authentication"]
)

@router.post("/")
async def register_user(
    user: UserCreateSchema,
    db_session: DbSession
):
    service.register_user(user, db_session)

@router.post("/token")
async def login_for_access_token(
    form_data: Annotated[OAuth2PasswordRequestForm, Depends()],
    db_session: DbSession
) -> Token:
   return service.login_for_access_token(form_data, db_session)