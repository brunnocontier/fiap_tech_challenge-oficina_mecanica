import datetime
from unittest.mock import Mock

import pytest

from app.application.veiculos.dtos import VeiculoCreateInput, VeiculoOutput
from app.domain.users.entities.user_entities import UserEntity
from app.domain.users.repositories.user_repository import UserRepository
from app.domain.users.value_objects.cpf_cnpj import CpfCnpj
from app.domain.users.value_objects.password import Password
from app.domain.veiculos.entities.veiculos_entity import VeiculoEntity
from app.domain.veiculos.repositories.veiculos_repository import VeiculoRepository
from app.domain.veiculos.value_objects.placa import Placa
from app.infrastructure.veiculos.db.models.veiculo_model import VeiculoModel


@pytest.fixture
def sample_date():
    """Data de exemplo para testes"""
    return datetime.datetime(2025, 1, 23, 10, 0, 0)


@pytest.fixture
def mock_uuid():
    """Retorna um UUID fixo para testes"""
    return "123e4567-e89b-12d3-a456-426614174000"


@pytest.fixture
def mock_placa():
    """Mock para o objeto Placa"""
    mock = Mock(spec=Placa)
    mock.value = "ABC-1234"
    mock.__str__ = Mock(return_value="ABC-1234")
    return mock


@pytest.fixture
def valid_veiculo_entity(mock_placa, sample_date):
    """Cria uma entidade de veículo válida para testes"""
    return VeiculoEntity(
        id="123e4567-e89b-12d3-a456-426614174000",
        placa=mock_placa,
        marca="Toyota",
        modelo="Corolla",
        ano=2020,
        cor="Preto",
        user_id="user-123",
        is_active=True,
        created_at=sample_date,
        updated_at=sample_date,
    )


@pytest.fixture
def veiculo_input_data():
    """Dados de entrada para criação de veículo"""
    return VeiculoCreateInput(
        placa="ABC-1234",
        marca="Honda",
        modelo="Civic",
        ano=2021,
        cor="Branco",
        user_id=None,
    )


@pytest.fixture
def veiculo_output_dto(sample_date):
    """DTO de saída de veículo para testes"""
    return VeiculoOutput(
        id="123e4567-e89b-12d3-a456-426614174000",
        placa="ABC-1234",
        marca="Toyota",
        modelo="Corolla",
        ano=2020,
        cor="Preto",
        user_id="user-123",
        is_active=True,
        created_at=sample_date,
        updated_at=sample_date,
    )


@pytest.fixture
def mock_veiculo_repository():
    """Mock do repositório de veículos"""
    mock = Mock(spec=VeiculoRepository)
    return mock


@pytest.fixture
def mock_user_repository():
    """Mock do repositório de usuários"""
    mock = Mock(spec=UserRepository)
    return mock


@pytest.fixture
def valid_user_entity(sample_date):
    """Cria uma entidade de usuário válida para testes"""
    mock_password = Mock(spec=Password)
    mock_password.hashed_value = "senha_hashed_123"
    
    mock_cpf = Mock(spec=CpfCnpj)
    mock_cpf.value = "52998224725"
    mock_cpf.__str__ = Mock(return_value="529.982.247-25")
    
    return UserEntity(
        id="user-123",
        email="usuario@teste.com",
        password=mock_password,
        name="Usuário de Teste",
        cpf_cnpj=mock_cpf,
        phone="11999999999",
        is_active=True,
        created_at=sample_date,
        updated_at=sample_date,
    )


@pytest.fixture
def mock_veiculo_model(sample_date):
    """Cria um mock de VeiculoModel para testes"""
    mock = Mock(spec=VeiculoModel)
    mock.id = "123e4567-e89b-12d3-a456-426614174000"
    mock.placa = "ABC-1234"
    mock.marca = "Toyota"
    mock.modelo = "Corolla"
    mock.ano = 2020
    mock.cor = "Preto"
    mock.user_id = "user-123"
    mock.is_active = True
    mock.created_at = sample_date
    mock.updated_at = sample_date
    return mock

@pytest.fixture
def mock_veiculo_repository():
    """Mock do repositório de veículos"""
    mock = Mock(spec=VeiculoRepository)
    # Configurar o novo método
    mock.read_by_user_id = Mock(return_value=[])  # Por padrão retorna lista vazia
    return mock