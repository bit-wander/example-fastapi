from sqlalchemy.orm import selectinload
from .. import models, schemas, utils
from typing import List, Optional
from ..database import engine, Session
from fastapi import FastAPI, HTTPException, status, Response, APIRouter, Depends
from sqlmodel import select, text, func
from .. import oauth2



router = APIRouter(
    prefix="/posts",
    tags=["Posts"]
) 

@router.get("/", response_model=List[schemas.PostResponse], )
def get_posts(current_user:int = Depends(oauth2.get_current_user), limit: int = 10, skip:int = 0, search: Optional[str] = ""):
    # cursor.execute("""SELECT * FROM post;""")
    # posts = cursor.fetchall()

    with Session(engine) as session:
        # statement = select(models.Post).where(models.Post.title.ilike(f"%{search}%")).offset(skip).limit(limit)
        # result = session.exec(statement) 
        # posts = result.all()

        stmt = select(models.Post, func.count(models.Vote.post_id).label('votes')).join(models.Vote, isouter=True).group_by(models.Post.id).where(models.Post.title.ilike(f"%{search}%")).offset(skip).limit(limit)
        res = session.exec(stmt)
        posts = res.all()

    return [
        {"post": post, "votes": votes} 
        for post, votes in posts
    ] 

    


@router.post("/", status_code=status.HTTP_201_CREATED, response_model=schemas.Post)
def create_posts(post: schemas.PostCreate, current_user:int = Depends(oauth2.get_current_user)):

    # cursor.execute("""INSERT INTO post (title, content, published) VALUES (%s, %s, %s) RETURNING *;""", 
    #                 (post.title, post.content, post.published))
            
    # new_post = cursor.fetchone()

    # conn.commit()
    with Session(engine) as session:
        post_dict = post.dict()
        new_post = models.Post(user_id=current_user.id, **post_dict)
        session.add(new_post)
        session.commit() 
        session.refresh(new_post)


    return new_post


@router.get("/{id}", response_model=schemas.PostResponse)
def get_one_post(id: int, current_user:int = Depends(oauth2.get_current_user)):

    # cursor.execute("""SELECT * FROM post WHERE id = %s;""",(str(id)))
    # post = cursor.fetchone()
    
    with Session(engine) as session:
        # statement = select(models.Post).where(models.Post.id == id)
        # result = session.exec(statement) 
        # post = result.first()


        stmt = select(models.Post, func.count(models.Vote.post_id).label('votes')).join(models.Vote, isouter=True).where(models.Post.id == id).group_by(models.Post.id)
        res = session.exec(stmt)
        post = res.first()


        if not post:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Post with id: {id} not found",
            )

    return {"post": post[0], "votes": post[1]} 
     




@router.delete("/{id}")
def delete_post(id: int, current_user:int = Depends(oauth2.get_current_user)):
    
    # cursor.execute("""DELETE FROM post WHERE id = %s RETURNING *;""", (str(id)))
    # deleted_post = cursor.fetchone()


    with Session(engine) as session:
        statement = select(models.Post).where(models.Post.id == id)
        result = session.exec(statement)
        deleted_post = result.first()

        if deleted_post is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Post with id: {id} not found",
            )

        if deleted_post.user_id != current_user.id:
                raise HTTPException(
                    status_code=status.HTTP_403_FORBIDDEN, 
                    detail='Not authorized to perform requested action')
        
        session.delete(deleted_post)
        session.commit()
    # conn.commit()


    return Response(status_code=status.HTTP_204_NO_CONTENT)


@router.put("/{id}", response_model=schemas.Post)
def update_post(id: int, post: schemas.PostCreate, current_user:int = Depends(oauth2.get_current_user)):

    # cursor.execute("""UPDATE post SET title=%s, content=%s, published=%s WHERE id=%s RETURNING *;""", (post.title, post.content, post.published, id))

    # updated_post = cursor.fetchone()
    # conn.commit()

    with Session(engine) as session:
        statement = select(models.Post).where(models.Post.id == id)
        result = session.exec(statement)
        updated_post = result.first()

        if updated_post is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Post with id: {id} not found",
            )

        if updated_post.user_id != current_user.id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN, 
                detail='Not authorized to perform requested action')
    
        updated_post.title= post.title 
        updated_post.content = post.content
        updated_post.published = post.published

        session.add(updated_post) 
        session.commit() 
        session.refresh(updated_post)

    return updated_post

