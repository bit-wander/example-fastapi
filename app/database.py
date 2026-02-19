from sqlmodel import create_engine, Session, SQLModel
import psycopg2
from psycopg2.extras import RealDictCursor
import time
from .config import settings

# DATABASE_URL = "postgresql://<username>:<password>@<ip-address/hostname>/<database_name>" 
DATABASE_URL = f"postgresql://{settings.database_username}:{settings.database_password}@{settings.database_hostname}/{settings.database_name}"
engine = create_engine(DATABASE_URL, echo=True)


# while True:

#     try:
#         conn = psycopg2.connect(host='localhost', database='fastapi', user='sarangsho', password='5423687', cursor_factory=RealDictCursor)
#         cursor = conn.cursor()
#         print('Database connection was successful')
#         break

#     except Exception as error:
#         print("Connecting to database failed")
#         print("Error: ", error)
#         time.sleep(2)



