from fastapi import FastAPI
from .routers import post, user, auth, vote
from . import models
from .database import engine 
from fastapi.middleware.cors import CORSMiddleware

# def create_db_and_table():
#     models.SQLModel.metadata.create_all(engine)

# create_db_and_table()


app = FastAPI()

origins = ["*"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(post.router)
app.include_router(user.router)
app.include_router(auth.router)
app.include_router(vote.router)

@app.get("/")
def root():
    return {"data": "Hello World"}


