from fastapi import APIRouter,Depends,status
from typing import List
import schemas
import oauth2
import database
from sqlalchemy.orm import Session
from ..repository import blog

router = APIRouter(
            prefix="/blogs",#to replace and make program simple
            tags=['Blogs']
        )

get_db = database.get_db#using get_db function from database

@router.get('/', status_code=200, response_model=List[schemas.ShowBlog])
def show_all(db:Session=Depends(get_db), current_user: schemas.User = Depends(oauth2.get_current_user)):
    return blog.get_all(db)

@router.post("/",status_code=status.HTTP_201_CREATED,response_model=schemas.ShowBlog)
def create(request: schemas.Blog, db:Session = Depends(get_db), current_user: schemas.User = Depends(
    oauth2.get_current_user)):
    return blog.create(request,db,current_user)


@router.get('/{id}', status_code=200, response_model=schemas.ShowBlog)
def show(id:int, db:Session = Depends(get_db), current_user: schemas.User = Depends(oauth2.get_current_user)):
    return blog.show(id,db)

@router.put('/{id}')
def update(id:int, request: schemas.Blog, db:Session=Depends(get_db), current_user: schemas.User = Depends(
    oauth2.get_current_user)):
    return blog.update(id,request,db)

@router.delete('/{id}',status_code=status.HTTP_204_NO_CONTENT)
def destroy(id:int, db:Session=Depends(get_db), current_user: schemas.User = Depends(oauth2.get_current_user)):
    return blog.destroy(id,db)

