from fastapi import Depends,status,HTTPException,Response
from sqlalchemy.orm import Session
from hashing import bcrypt
import schemas,models,database


get_db = database.get_db

def create(request: schemas.User, db: Session = Depends(get_db)):
    new_user = models.User(
        name=request.name,
        email=request.email,
        password = bcrypt(request.password)
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

def show(db:Session = Depends(get_db)):
    return db.query(models.User).all()

def delete(name:str,db:Session=Depends(get_db)):
    user = db.query(models.User).filter(models.User.name == name)
    if not user.first():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Blog with id {user} not found.")
    user.delete(synchronize_session=False)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)
