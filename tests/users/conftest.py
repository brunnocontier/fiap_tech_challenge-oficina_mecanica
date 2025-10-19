import datetime
from unittest.mock import Mock

import pytest

from app.application.users.dto.user_input import UserCreateInput
from app.domain.users.entities.user_entities import UserEntity
from app.domain.users.repositories.user_repository import UserRepository
from app.domain.users.services.jwt_service import JWTService
from app.domain.users.services.password_hasher_service import PasswordHasher
from app.domain.users.value_objects.cpf_cnpj import CpfCnpj
from app.domain.users.value_objects.password import Password


@pytest.fixture
def user_input_data():
    """Dados de entrada para criação de usuário"""
    return UserCreateInput(email="usuario@teste.com", password="senha123", name="Novo Usuário", cpf_cnpj="529.982.247-25", phone="11999999999")


@pytest.fixture
def valid_user_entity(mock_password, mock_cpf_cnpj, sample_date):
    """Cria uma entidade de usuário válida para testes"""
    return UserEntity(
        id="123e4567-e89b-12d3-a456-426614174000",
        email="usuario@teste.com",
        password=mock_password,
        name="Usuário de Teste",
        cpf_cnpj=mock_cpf_cnpj,
        phone="11999999999",
        is_active=True,
        created_at=sample_date,
        updated_at=sample_date,
    )


@pytest.fixture
def sample_date():
    """Data de exemplo para testes"""
    return datetime.datetime(2025, 10, 17, 14, 30, 0)


@pytest.fixture
def sample_date_utc():
    """Data de exemplo para testes com timezone UTC"""
    return datetime.datetime(2025, 10, 17, 14, 30, 0, tzinfo=datetime.timezone.utc)


@pytest.fixture
def mock_uuid():
    """Retorna um UUID fixo para testes"""
    return "123e4567-e89b-12d3-a456-426614174000"


@pytest.fixture
def mock_password():
    """Mock para o objeto Password"""
    mock = Mock(spec=Password)
    mock.hashed_value = "senha_hashed_123"
    mock.__str__ = Mock(return_value="**********")
    return mock


@pytest.fixture
def mock_cpf_cnpj():
    """Mock para o objeto CpfCnpj"""
    mock = Mock(spec=CpfCnpj)
    mock.value = "529.982.247-25"
    mock.__str__ = Mock(return_value="529.982.247-25")
    return mock


@pytest.fixture
def mock_hasher():
    """Mock para o serviço de hash de senha"""
    mock = Mock(spec=PasswordHasher)
    mock.hash.return_value = "senha_hashed_123"
    mock.verify.return_value = True
    return mock


@pytest.fixture
def mock_jwt_service():
    """Mock para o serviço JWT"""
    mock = Mock(spec=JWTService)
    mock.encode.return_value = "token_jwt"
    return mock


@pytest.fixture
def mock_user_repository():
    """Fixture que retorna um mock do repositório."""
    mock = Mock(spec=UserRepository)

    return mock
