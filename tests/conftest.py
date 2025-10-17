import pytest
from fastapi.testclient import TestClient
from sqlalchemy import StaticPool, create_engine
from sqlalchemy.orm import Session


@pytest.fixture
def session():
    """Cria uma sessão SQLAlchemy em memória para testes"""
    engine = create_engine(
        "sqlite:///:memory:",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )

    # Retornar a sessão
    with Session(engine) as session:
        yield session


@pytest.fixture
def client():
    """Cria um cliente de teste FastAPI"""
    from app.main import app  # Importa a aplicação FastAPI

    with TestClient(app) as test_client:
        yield test_client
