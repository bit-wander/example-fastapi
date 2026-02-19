from .. import models, schemas, utils
from ..database import engine, Session
from fastapi import FastAPI, HTTPException, status, Response, APIRouter
from sqlmodel import select

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)

@router.post("/", status_code=status.HTTP_201_CREATED, response_model=schemas.UserOut)
def create_user(user: schemas.UserCreate):
    with Session(engine) as session:
        user.password = utils.get_password_hash(user.password)
        new_user = models.User(**user.model_dump())
        session.add(new_user)
        session.commit() 
        session.refresh(new_user)


    return new_user


@router.get("/{id}", response_model=schemas.UserOut)
def get_user(id: int):
    with Session(engine) as session:
        statement = select(models.User).where(models.User.id == id) 
        response = session.exec(statement) 
        user = response.first()

        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"User with {id} not found"
            )

        return user