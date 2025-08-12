from sqlalchemy import create_engine #type:ignore
from sqlalchemy.ext.declarative import declarative_base #type:ignore
from sqlalchemy.orm import sessionmaker #type:ignore
import os
from dotenv import load_dotenv #type:ignore

load_dotenv()

DATABASE_URL = f"postgresql://{os.getenv('DB_USER')}:{os.getenv('DB_PASS')}@{os.getenv('DB_HOST')}:{os.getenv('DB_PORT')}/{os.getenv('DB_NAME')}"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()