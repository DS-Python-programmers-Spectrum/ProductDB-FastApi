from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.models import Base

DATABASES = {
    "company_a": "sqlite:///./company_a.db",
    "company_b": "sqlite:///./company_b.db"
}

engines = {
    company: create_engine(url, connect_args={"check_same_thread": False})
    for company, url in DATABASES.items()
}

SessionLocal = {
    company: sessionmaker(autocommit=False, autoflush=False, bind=engine)
    for company, engine in engines.items()
}

def create_tables():
    for engine in engines.values():
        Base.metadata.create_all(bind=engine)
