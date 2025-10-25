from contextlib import contextmanager
from typing import Any, Generator, Optional

from sqlalchemy import create_engine
from sqlalchemy.engine import Engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.orm.session import Session

from app.domain.shared.protocols.connection import ConnectionProtocol


class ConnectionSqlAlchemy(ConnectionProtocol):
    _instance: Optional["ConnectionSqlAlchemy"] = None

    def __new__(cls, string_connection: str = None):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self, string_connection: str) -> None:
        # Evita reinicializar se já foi configurado
        if not hasattr(self, "engine"):
            self.engine: Engine = create_engine(string_connection, pool_pre_ping=True)
            self.session_factory: sessionmaker[Session] = sessionmaker(bind=self.engine)

    @contextmanager
    def get_session(self) -> Generator[Session, Any, None]:
        session: Session = self.session_factory()
        try:
            yield session
        except Exception as error:
            print(str(error))
            raise
        finally:
            session.close()
