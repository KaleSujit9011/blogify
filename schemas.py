from pydantic import BaseModel,ConfigDict,Field

class Blog(BaseModel):
    title:str
    body:str


class User(BaseModel):
    name:str
    email:str
    password: str= Field(min_length=8, max_length=72    )


class UserShow(BaseModel):
    name: str
    email:str
    model_config = ConfigDict(from_attributes=True)


class ShowBlog(BaseModel):
    title:str
    body : str
    creator : UserShow | None = None

    model_config = ConfigDict(from_attributes=True)

class Login(BaseModel):
    username:str
    password:str

class Token(BaseModel):
    access_token:str
    token_type :str

class TokenData(BaseModel):
    email: str | None = None
