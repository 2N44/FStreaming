from fastapi import HTTPException, status

class AlreadyExistingUserError(HTTPException):

    def __init__(self, email: str=None, username: str=None):
        message = f"Email \"{email}\" is already used" if username is None else f"Username \"{username}\" is already used"
        super().__init__(status_code=status.HTTP_409_CONFLICT, detail=message)

class AuthenticationError(HTTPException):

    def __init__(self):
        super().__init__(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"}
        )

class CredentialsError(HTTPException):

    def __init__(self):
        super().__init__(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials",
            headers={"WWW-Authenticate": "Bearer"}
        )