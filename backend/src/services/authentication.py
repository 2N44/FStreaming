from fastapi import Depends
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from typing import Annotated
from db.core import get_db
from sqlalchemy.orm import Session
from sqlalchemy import select
from pwdlib import PasswordHash
from schemas.user import UserCreateSchema
from db.models.user import User
from datetime import datetime, timedelta, timezone
from schemas.token import Token, TokenData
from common.exceptions import AlreadyExistingUserError, CredentialsError, AuthenticationError
from jwt.exceptions import InvalidTokenError
import jwt
import config

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/token")

password_hash = PasswordHash.recommended()


def _verify_password(plain_password, hashed_password):
    return password_hash.verify(plain_password, hashed_password)

def _get_user_by_username(username: str, db_session: Session) -> User:
    queryable = select(User).where(User.username == username)

    return db_session.scalars(queryable).one_or_none()


def register_user(user: UserCreateSchema, db_session: Session):
    queryable = select(User).where(User.email == user.email)
    already_existing_user = db_session.scalars(queryable).one_or_none()
    
    if already_existing_user is not None:
        raise AlreadyExistingUserError(email=user.email)

    already_existing_user = _get_user_by_username(user.username, db_session)

    if already_existing_user is not None:
        raise AlreadyExistingUserError(username=user.username)

    user_to_create = User(
        username=user.username,
        email=user.email,
        password_hash=password_hash.hash(user.password)
    )

    db_session.add(user_to_create)
    db_session.commit()

def _authenticate_user(username: str, password: str, db_session: Session) -> User | bool:
    user = _get_user_by_username(username, db_session)
    print(user)
    if not user or not _verify_password(password, user.password_hash):
        # TODO log
        return False

    return user

def _create_access_token(data: dict, expires_delta: timedelta | None = None) -> Token:
    to_encode = data.copy()

    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(minutes=60)

    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(
        to_encode,
        config.settings.encryption_key,
        algorithm=config.settings.algorithm
    )

    return Token(
        access_token=encoded_jwt,
        token_type="bearer"
    )

def login_for_access_token(form_data: Annotated[OAuth2PasswordRequestForm, Depends()], db_session: Session) -> Token:
    user = _authenticate_user(form_data.username, form_data.password, db_session)

    if not user:
        raise AuthenticationError()
    
    data = {
        "sub": str(user.id)
    }
    
    return _create_access_token(data, timedelta(days=1))

    
async def get_current_user(token: Annotated[str, Depends(oauth2_scheme)]) -> TokenData:
    try:
        payload = jwt.decode(
            token,
            config.settings.encryption_key,
            algorithms=[config.settings.algorithm]
        )
        user_id = payload.get("sub")

        if user_id is None:
            raise CredentialsError()

        token_data = TokenData(user_id=user_id)

    except InvalidTokenError:
        raise CredentialsError()

    return token_data

CurrentUser = Annotated[TokenData, Depends(get_current_user)]