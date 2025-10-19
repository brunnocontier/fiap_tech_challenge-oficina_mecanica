from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

from app.core.config import Settings

Base = declarative_base()

string_connection = (
    f"{Settings().DB_DRIVER}://{Settings().DB_USER}:{Settings().DB_PASSWORD}@{Settings().DB_HOST}:{Settings().DB_PORT}/{Settings().DB_NAME}"  # type: ignore
)

engine = create_engine(string_connection)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
