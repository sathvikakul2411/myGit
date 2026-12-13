
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine
db_url="postgresql://postgres:sathvik2411@localhost:5432/products"
engine=create_engine(db_url)
session=sessionmaker(autoflush=False,autocommit=False,bind=engine)