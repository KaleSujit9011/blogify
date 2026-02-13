
from fastapi import Depends,status,HTTPException
from fastapi.security import OAuth2PasswordBearer
import JWTToken
from sqlalchemy.orm import Session
import database,models

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")


def get_current_user(
        token: str = Depends(oauth2_scheme),
        db: Session = Depends(database.get_db)
):
    credential_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials.",
        headers={"WWW-Authenticate": "Bearer"}
    )

    token_data = JWTToken.verify_token(token, credential_exception)

    user = db.query(models.User).filter(
        models.User.email == token_data.email
    ).first()

    if user is None:
        raise credential_exception

    return user