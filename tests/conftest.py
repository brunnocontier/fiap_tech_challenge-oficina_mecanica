import pytest
from fastapi.testclient import TestClient
from sqlalchemy import StaticPool, create_engine
from sqlalchemy.orm import Session


@pytest.fixture
def mock_session():
    """Cria uma sessão SQLAlchemy em memória para testes"""
    engine = create_engine(
        "sqlite:///:memory:",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )

    # Retornar a sessão
    with Session(engine) as session:
        from app.core.db.db_config import Base

        Base.metadata.create_all(bind=engine)

        yield session

        session.close()

        Base.metadata.drop_all(bind=engine)


@pytest.fixture
def client():
    """Cria um cliente de teste FastAPI"""
    from app.main import app

    with TestClient(app) as test_client:
        yield test_client
