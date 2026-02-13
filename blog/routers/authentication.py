
from fastapi import APIRouter,Depends,HTTPException,status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
import models
import JWTToken
import hashing
import database

router = APIRouter(
    tags=['Authentication']
)

@router.post("/login")
def login(request:OAuth2PasswordRequestForm=Depends(), db:Session=Depends(database.get_db)):
    user = db.query(models.User).filter(models.User.email == request.username).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Invalid Credentials."
        )
    if not hashing.verify(user.password , request.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=f"Invalid Credentials password."
        )

    access_token = JWTToken.to_create_access_token(data={"sub": user.email})
    return {"access_token" : access_token, "token_type" : "bearer"}


