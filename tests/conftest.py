import pytest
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
