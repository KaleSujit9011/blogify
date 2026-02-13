from fastapi import APIRouter,Depends,status
from sqlalchemy.orm import Session
from typing import List
import schemas
import database

get_db = database.get_db
from ..repository import user

router = APIRouter(
            prefix="/user",#replace /user with /
            tags=['Users']
        )

@router.post('/', response_model=schemas.UserShow, status_code=201)
def create_user(request: schemas.User, db: Session = Depends(get_db)):
    return user.create(request,db)

@router.get('/', response_model=List[schemas.UserShow])
def show_users(db:Session = Depends(get_db)):
    return user.show(db)

@router.delete('/{name}',status_code=status.HTTP_204_NO_CONTENT)
def delete_users(name:str,db:Session=Depends(get_db)):
    return user.delete(name,db)