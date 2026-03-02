from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "postgresql://myuser:mypassword@localhost:5432/myapp_db"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)