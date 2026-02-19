from psycopg2.sql import SQL
from datetime import datetime, timezone
from .database import SQLModel
from sqlmodel import Field, Relationship
from sqlalchemy import DateTime


def get_datetime_utc() -> datetime:
    return datetime.now(timezone.utc)


class User(SQLModel, table=True):
    email: str = Field(unique=True)
    password: str
    id: int | None = Field(default=None, primary_key=True)
    created_at: datetime | None = Field(
            default_factory=get_datetime_utc, 
            sa_type=DateTime(timezone=True)
    )
    posts: list["Post"] = Relationship(back_populates="user", cascade_delete=True)


class Post(SQLModel, table=True):
    id: int | None = Field(primary_key=True, default=None)
    title: str 
    content: str 
    published: bool = True 
    created_at: datetime | None = Field(
        default_factory=get_datetime_utc, 
        sa_type=DateTime(timezone=True)
    )
    user_id: int = Field(foreign_key="user.id", ondelete="CASCADE")
    user: User | None = Relationship(
        back_populates="posts",
        sa_relationship_kwargs={"lazy": "selectin"}
    )
        
class Vote(SQLModel, table=True):
    user_id: int = Field(primary_key=True, foreign_key="user.id", ondelete="CASCADE")
    post_id: int = Field(primary_key=True, foreign_key="post.id", ondelete="CASCADE")
     
