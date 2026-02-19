from typing import Optional
from datetime import datetime
from pydantic import BaseModel, EmailStr, Field


class UserCreate(BaseModel):
    email: EmailStr 
    password: str

class UserOut(BaseModel):
    id: int
    email: EmailStr 
    created_at: datetime

class UserLogin(BaseModel):
    email: EmailStr 
    password: str

class Token(BaseModel):
    access_token: str


class PostBase(BaseModel):
    title: str
    content: str
    published: bool = True


class PostCreate(PostBase):
    pass


class Post(PostBase):
    id: int
    created_at: datetime
    user_id: int
    user: UserOut

class PostResponse(BaseModel):
    post: Post 
    votes: int

class TokenData(BaseModel):
    id: Optional[int] = None

class Vote(BaseModel):
    post_id: int 
    dir: int = Field(ge=0, le=1) 