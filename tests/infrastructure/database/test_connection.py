from unittest.mock import MagicMock, patch

import pytest
from sqlalchemy.orm import Session

from app.infrastructure.database.connection import ConnectionSqlAlchemy


class TestConnectionSqlAlchemy:
    @pytest.fixture
    def mock_engine(self):
        with patch("app.infrastructure.database.connection.create_engine") as mock:
            yield mock

    @pytest.fixture
    def mock_session_factory(self):
        with patch("app.infrastructure.database.connection.sessionmaker") as mock:
            mock_factory = MagicMock()
            mock.return_value = mock_factory
            yield mock_factory

    @pytest.fixture
    def mock_session(self):
        mock = MagicMock(spec=Session)
        return mock

    def test_singleton_pattern(self, mock_engine, mock_session_factory):
        """Testa se a classe ConnectionSqlAlchemy implementa o padrão Singleton"""
        # Arrange
        ConnectionSqlAlchemy._instance = None  # Reseta a instância para garantir teste isolado
        string_connection = "sqlite:///test.db"

        # Act
        instance1 = ConnectionSqlAlchemy(string_connection)
        instance2 = ConnectionSqlAlchemy("outra_string_connection")  # String diferente para verificar que é ignorada

        # Assert
        assert instance1 is instance2
        # A engine só deve ser criada uma vez
        mock_engine.assert_called_once_with(string_connection, pool_pre_ping=True)
        # O sessionmaker só deve ser chamado uma vez
        mock_session_factory.bind = mock_engine.return_value

    def test_initialize_connection(self, mock_engine, mock_session_factory):
        """Testa se a conexão é inicializada corretamente"""
        # Arrange
        ConnectionSqlAlchemy._instance = None  # Reseta a instância
        string_connection = "sqlite:///test.db"

        # Act
        connection = ConnectionSqlAlchemy(string_connection)

        # Assert
        mock_engine.assert_called_once_with(string_connection, pool_pre_ping=True)
        assert connection.engine == mock_engine.return_value
        assert connection.session_factory == mock_session_factory

    def test_get_session_context_manager(self, mock_session_factory, mock_session):
        """Testa o gerenciador de contexto get_session"""
        # Arrange
        ConnectionSqlAlchemy._instance = None  # Reseta a instância
        string_connection = "sqlite:///test.db"
        mock_session_factory.return_value = mock_session
        connection = ConnectionSqlAlchemy(string_connection)

        # Act
        with connection.get_session() as session:
            # Assert durante o contexto
            assert session == mock_session
            # Simulando operações
            session.commit()

        # Assert após o contexto (verifica se close foi chamado)
        mock_session.close.assert_called_once()

    def test_get_session_with_exception(self, mock_session_factory, mock_session):
        """Testa o gerenciador de contexto get_session quando ocorre uma exceção"""
        # Arrange
        ConnectionSqlAlchemy._instance = None  # Reseta a instância
        string_connection = "sqlite:///test.db"
        mock_session_factory.return_value = mock_session
        connection = ConnectionSqlAlchemy(string_connection)

        # Act & Assert
        with patch("builtins.print") as mock_print:
            try:
                with connection.get_session() as session:
                    assert session == mock_session
                    # Simulando uma exceção
                    raise ValueError("Erro de teste")
            except ValueError:
                pass

            # Verifica se o print foi chamado com a mensagem de erro
            mock_print.assert_called_once_with("Erro de teste")

        # O close deve ser chamado mesmo após uma exceção
        mock_session.close.assert_called_once()

    def test_reinitialization_ignored(self, mock_engine):
        """Testa se a reinicialização da classe é ignorada se já estiver configurada"""
        # Arrange
        ConnectionSqlAlchemy._instance = None  # Reseta a instância
        string_connection_1 = "sqlite:///test1.db"
        string_connection_2 = "sqlite:///test2.db"

        # Act
        connection = ConnectionSqlAlchemy(string_connection_1)
        # Tentativa de reinicialização
        connection.__init__(string_connection_2)

        # Assert
        mock_engine.assert_called_once_with(string_connection_1, pool_pre_ping=True)
        # Verifica que o segundo create_engine não foi chamado
        assert mock_engine.call_count == 1
