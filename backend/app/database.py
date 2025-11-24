from sqlalchemy import create_engine,text
from sqlalchemy.orm import sessionmaker, declarative_base
DATABASE_URL = "postgresql+psycopg://postgres:aravind%402003@localhost:5432/todo"

engine = create_engine(DATABASE_URL, pool_pre_ping=True)

SessionLocal = sessionmaker(autocommit=False,autoflush=False,bind=engine)
Base = declarative_base()

# dependency function
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

