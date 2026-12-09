import os
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://neondb_owner:npg_P7xgEh1ICfyi@ep-curly-king-be64v17m-pooler.c-9.us-east-2.aws.neon.tech/neondb?sslmode=require&channel_binding=require",
    
)

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)


class Base(DeclarativeBase):
    pass