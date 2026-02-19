from ..database import engine, Session
from fastapi import FastAPI, HTTPException, status, Response, APIRouter, Depends
from sqlmodel import select
from .. import oauth2, schemas
from .. import models
from ..database import Session, engine

router = APIRouter(
    prefix="/vote",
    tags = ["Vote"]
)

@router.post("/", status_code=status.HTTP_201_CREATED)
def vote(vote: schemas.Vote, current_user = Depends(oauth2.get_current_user)):

    with Session(engine) as session:

        post_exist = session.exec(select(models.Post).where(models.Post.id ==  vote.post_id)).first()

        if not post_exist:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f'Post with id {vote.post_id} doesn\'t exist') 

        
        statement = select(models.Vote).where(models.Vote.post_id == vote.post_id, models.Vote.user_id == current_user.id)
        result = session.exec(statement)
        found_vote = result.first() 

        if (vote.dir == 1):
            if found_vote:
                raise HTTPException(
                    status_code=status.HTTP_409_CONFLICT,
                    detail=f'user {current_user.id} has already voted on post {vote.post_id}'
                )

            new_vote = models.Vote(post_id=vote.post_id, user_id=current_user.id)
            session.add(new_vote) 
            session.commit()
            session.refresh(new_vote)

            return {"message": "successfully created vote"}

        else:
            if not found_vote:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND, 
                    detail=f'Vote does not exist'
                )

            session.delete(found_vote) 
            session.commit()

            return {"message": "successfully deleted vote"}

        

