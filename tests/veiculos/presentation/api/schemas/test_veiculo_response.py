import datetime

import pytest

from app.application.veiculos.dtos import VeiculoOutput
from app.presentation.veiculos.api.schemas.veiculo_response import VeiculoSchema


class TestVeiculoResponseSchemas:
    @pytest.fixture
    def sample_date(self):
        """Data de exemplo para testes"""
        return datetime.datetime(2025, 1, 23, 10, 0, 0)

    @pytest.fixture
    def veiculo_output_dto(self, sample_date):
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

    def test_veiculo_schema_from_dto(self, veiculo_output_dto):
        """Testa conversão de DTO para schema de veículo"""
        # Act
        schema = VeiculoSchema.from_dto(veiculo_output_dto)

        # Assert
        assert schema.id == veiculo_output_dto.id
        assert schema.placa == veiculo_output_dto.placa
        assert schema.marca == veiculo_output_dto.marca
        assert schema.modelo == veiculo_output_dto.modelo
        assert schema.ano == veiculo_output_dto.ano
        assert schema.cor == veiculo_output_dto.cor
        assert schema.user_id == veiculo_output_dto.user_id
        assert schema.is_active == veiculo_output_dto.is_active
        assert schema.created_at == veiculo_output_dto.created_at
        assert schema.updated_at == veiculo_output_dto.updated_at

    def test_veiculo_schema_creation(self, sample_date):
        """Testa criação direta de schema de veículo"""
        # Arrange
        data = {
            "id": "123e4567-e89b-12d3-a456-426614174000",
            "placa": "ABC-1234",
            "marca": "Toyota",
            "modelo": "Corolla",
            "ano": 2020,
            "cor": "Preto",
            "user_id": "user-123",
            "is_active": True,
            "created_at": sample_date,
            "updated_at": sample_date,
        }

        # Act
        schema = VeiculoSchema(**data)

        # Assert
        assert schema.id == data["id"]
        assert schema.placa == data["placa"]
        assert schema.marca == data["marca"]
        assert schema.modelo == data["modelo"]
        assert schema.ano == data["ano"]
        assert schema.cor == data["cor"]
        assert schema.user_id == data["user_id"]
        assert schema.is_active == data["is_active"]
        assert schema.created_at == data["created_at"]
        assert schema.updated_at == data["updated_at"]

    def test_veiculo_schema_partial_data(self):
        """Testa criação de schema de veículo com dados parciais (sem user_id)"""
        # Arrange
        data = {
            "id": "456",
            "placa": "XYZ-5678",
            "marca": "Honda",
            "modelo": "Civic",
            "ano": 2021,
            "cor": "Branco",
            "is_active": True,
        }

        # Act
        schema = VeiculoSchema(**data)

        # Assert
        assert schema.id == data["id"]
        assert schema.placa == data["placa"]
        assert schema.user_id is None
        assert schema.created_at is None
        assert schema.updated_at is None