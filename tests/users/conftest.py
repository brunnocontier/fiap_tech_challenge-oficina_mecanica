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
from app.infrastructure.users.db.models.user_model import UserModel
from app.infrastructure.users.security.pyjwt_service import PyJWTService


@pytest.fixture
def user_input_data():
    """Dados de entrada para criação de usuário"""
    return UserCreateInput(email="usuario@teste.com", password="senha123", name="Novo Usuário", cpf_cnpj="529.982.247-25", phone="11999999999")


@pytest.fixture
def valid_user_entity(mock_password, mock_cpf, sample_date):
    """Cria uma entidade de usuário válida para testes"""
    return UserEntity(
        id="123e4567-e89b-12d3-a456-426614174000",
        email="usuario@teste.com",
        password=mock_password,
        name="Usuário de Teste",
        cpf_cnpj=mock_cpf,
        phone="11999999999",
        is_active=True,
        role="ADMIN",
        created_at=sample_date,
        updated_at=sample_date,
    )


@pytest.fixture
def valid_list_user_entity(mock_password, mock_cpf, mock_cnpj, sample_date):
    """Cria uma lista de entidades de usuário válidas para testes"""
    return [
        UserEntity(
            id="123e4567-e89b-12d3-a456-426614174000",
            email="usuario@teste.com",
            password=mock_password,
            name="Usuário de Teste",
            cpf_cnpj=mock_cpf,
            phone="11999999999",
            is_active=True,
            role="ADMIN",
            created_at=sample_date,
            updated_at=sample_date,
        ),
        UserEntity(
            id="223e4567-e89b-12d3-a456-426614174001",
            email="usuario2@teste.com",
            password=mock_password,
            name="Usuário de Teste 2",
            cpf_cnpj=mock_cnpj,
            phone="11999999998",
            is_active=True,
            role="CLIENT",
            created_at=sample_date,
            updated_at=sample_date,
        ),
    ]


@pytest.fixture
def mock_user_model(sample_date):
    """Cria um mock de UserModel para testes"""
    mock = Mock(spec=UserModel)
    mock.id = "123e4567-e89b-12d3-a456-426614174000"
    mock.email = "usuario@teste.com"
    mock.password = "senha_hashed_123"
    mock.name = "Usuário de Teste"
    mock.cpf_cnpj = "529.982.247-25"
    mock.phone = "11999999999"
    mock.is_active = True
    mock.role = "ADMIN"
    mock.created_at = sample_date
    mock.updated_at = sample_date
    return mock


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
def jwt_service():
    """Cria uma instância do PyJWTService para testes"""
    return PyJWTService()


@pytest.fixture
def mock_password():
    """Mock para o objeto Password"""
    mock = Mock(spec=Password)
    mock.hashed_value = "senha_hashed_123"
    mock.__str__ = Mock(return_value="**********")
    return mock


@pytest.fixture
def mock_cpf():
    """Mock para o objeto CpfCnpj"""
    mock = Mock(spec=CpfCnpj)
    mock.value = "52998224725"
    mock.__str__ = Mock(return_value="529.982.247-25")
    return mock


@pytest.fixture
def mock_cnpj():
    """Mock para o objeto CpfCnpj"""
    mock = Mock(spec=CpfCnpj)
    mock.value = "48223283000167"
    mock.__str__ = Mock(return_value="48.223.283/0001-67")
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
