from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# URL de conexión para PostgreSQL (ajusta tu usuario, contraseña y nombre de BD)
SQLALCHEMY_DATABASE_URL = "postgresql://postgres:tu_password@localhost:5432/tu_base_datos"

engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()