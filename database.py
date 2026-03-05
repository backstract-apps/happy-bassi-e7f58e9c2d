

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-1cfeef02982c4b1fabec27491e462c21-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzI2ODk2OTcsInAiOnsicm9hIjp7Im5zIjpbIjAxOWNiYzhhLTBkMDEtNzA1ZS04OTAxLTY3ZWI4MzBmYzRhMiJdfSwicnciOnsibnMiOlsiMDE5Y2JjOGEtMGQwMS03MDVlLTg5MDEtNjdlYjgzMGZjNGEyIl19fSwicmlkIjoiNDg5ZmY1NDYtYTdjOS00YjlkLWFjNzctMDdlZjNlNzk4NGM0In0.SCLuPKpaUnnLeXUlaj15cisw_feLisl8hLeRReM0gXHElG95SPtqtFrodM5RGZaMlv73azrxVZzjiR3bpbOFBQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

