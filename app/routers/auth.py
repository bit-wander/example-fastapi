from fastapi import APIRouter, Depends
from ..database import engine, Session
from fastapi import FastAPI, HTTPException, status, Response, APIRouter
from sqlmodel import select
from .. import models, schemas, utils, oauth2
from fastapi.security.oauth2 import OAuth2PasswordRequestForm

router = APIRouter(
    tags=["Authenticate"]
)

@router.post("/login")
def login(user_creadential: OAuth2PasswordRequestForm = Depends()):
    with Session(engine) as session:
        statement = select(models.User).where(models.User.email == user_creadential.username)
        result = session.exec(statement) 
        user = result.first()

        if not user:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN, 
                detail=f"Invalid user creadential")

        if not utils.verify_password(user_creadential.password, user.password):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN, 
                detail=f"Invalid user creadential")

 
        # generate jwt token 
        new_token = oauth2.create_access_token({"user_id": user.id})

        return {"access_token": new_token, "token_type": "bearer"}