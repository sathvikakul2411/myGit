
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine
db_url="postgresql+psycopg://postgres:sathvik2411@localhost:5432/fastapi_db"
engine=create_engine(db_url)
session=sessionmaker(autoflush=False,autocommit=False,bind=engine)