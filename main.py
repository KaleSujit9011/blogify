
from fastapi import FastAPI
import models
from database import engine
from blog.routers import blog,user,authentication


app = FastAPI()
models.Base.metadata.create_all(bind=engine)

app.include_router(authentication.router)
app.include_router(blog.router)
app.include_router(user.router)

# def get_db():
#     db = SessionLocal()
#     try:
#         yield db
#
#     finally:
#         db.close()
#
# @app.post("/blog",status_code=status.HTTP_201_CREATED,tags=['Blogs'])
# def create(request:schemas.Blog,db:Session = Depends(get_db)):
#     blog = models.Blog(title=request.title,body=request.body, user_id = 1)
#     db.add(blog)
#     db.commit()
#     db.refresh(blog)
#     return blog
#
# @app.get('/blog',status_code=200, response_model=List[schemas.ShowBlog],tags=['Blogs'])
# def show_all(db:Session=Depends(get_db)):
#     blogs = db.query(models.Blog).all()
#     return blogs
#
# @app.get('/blog/{id}',status_code=200, response_model=schemas.ShowBlog , tags=['Blogs'])
# def show(id:int,db:Session = Depends(get_db)):
#     blog = (
#         db.query(models.Blog)
#         .options(joinedload(models.Blog.creator))
#         .filter(models.Blog.id == id)
#         .first()
#     )
#     if not blog:
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
#                             detail=f"Blog with id {id} not available")
#         # response.status_code = status.HTTP_404_NOT_FOUND
#         # return {'detail':f"Blog with id {id} not available"}
#     return blog
#
# @app.put('/blog/{id}',tags=['Blogs'])
# def update(id:int,request:schemas.Blog,db:Session=Depends(get_db)):
#     blog = db.query(models.Blog).filter(models.Blog.id == id)
#     if not blog.first():
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Blog with id {id} not found.")
#     blog.update(request.dict(exclude={"id"}), synchronize_session=False)
#     db.commit()
#     return Response(status_code=status.HTTP_204_NO_CONTENT)
#
# @app.delete('/blog/{id}',status_code=status.HTTP_204_NO_CONTENT,tags=['Blogs'])
# def destroy(id:int,db:Session=Depends(get_db)):
#     blog = db.query(models.Blog).filter(models.Blog.id == id)
#     if not blog.first():
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"Blog with id {id} not found.")
#     blog.delete(synchronize_session=False)
#     db.commit()
#     return Response(status_code=status.HTTP_204_NO_CONTENT)
#
# @app.post('/user', response_model=schemas.UserShow, status_code=201,tags=['Users'])
# def create_user(request: schemas.User, db: Session = Depends(get_db)):
#     new_user = models.User(
#         name=request.name,
#         email=request.email,
#         password = bcrypt(request.password)
#     )
#     db.add(new_user)
#     db.commit()
#     db.refresh(new_user)
#     return new_user
#
# @app.get('/user', response_model=List[schemas.UserShow],tags=['Users'])
# def show_users(db:Session = Depends(get_db)):
#     return db.query(models.User).all()
#
# @app.delete('/user/{name}',status_code=status.HTTP_204_NO_CONTENT,tags=['Users'])
# def delete_users(name:str,db:Session=Depends(get_db)):
#     user = db.query(models.User).filter(models.User.name  == name)
#     if not user.first():
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Blog with id {user} not found.")
#     user.delete(synchronize_session=False)
#     db.commit()
#     return Response(status_code=status.HTTP_204_NO_CONTENT)
#
# import uvicorn
# if __name__ == '__main__':
#     uvicorn.run(app, host="127.0.0.1", port=8000)


