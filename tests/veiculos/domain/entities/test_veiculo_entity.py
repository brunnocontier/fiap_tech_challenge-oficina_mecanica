import datetime

import pytest

from app.domain.veiculos.entities.veiculos_entity import VeiculoEntity
from app.domain.veiculos.value_objects.placa import Placa


class TestVeiculoEntity:
    def test_create_veiculo_entity(self, sample_date):
        """Testa criação de entidade de veículo"""
        placa = Placa("ABC-1234")

        veiculo = VeiculoEntity(
            id="123e4567-e89b-12d3-a456-426614174000",
            placa=placa,
            marca="Toyota",
            modelo="Corolla",
            ano=2020,
            cor="Preto",
            user_id="user-123",
            is_active=True,
            created_at=sample_date,
            updated_at=sample_date,
        )

        assert veiculo.id == "123e4567-e89b-12d3-a456-426614174000"
        assert str(veiculo.placa) == "ABC-1234"
        assert veiculo.marca == "Toyota"
        assert veiculo.modelo == "Corolla"
        assert veiculo.ano == 2020
        assert veiculo.cor == "Preto"
        assert veiculo.user_id == "user-123"
        assert veiculo.is_active is True

    def test_veiculo_to_dict(self, sample_date):
        """Testa conversão de entidade para dict"""
        placa = Placa("XYZ-9876")

        veiculo = VeiculoEntity(
            id="456",
            placa=placa,
            marca="Honda",
            modelo="Civic",
            ano=2021,
            cor="Branco",
            user_id=None,
            is_active=True,
            created_at=sample_date,
            updated_at=sample_date,
        )

        veiculo_dict = veiculo.to_dict()

        assert veiculo_dict["id"] == "456"
        assert veiculo_dict["placa"] == "XYZ-9876"
        assert veiculo_dict["marca"] == "Honda"
        assert veiculo_dict["modelo"] == "Civic"
        assert veiculo_dict["ano"] == 2021
        assert veiculo_dict["user_id"] is None

    def test_veiculo_entity_attributes_can_be_updated(self, valid_veiculo_entity):
        """Testa se os atributos da entidade podem ser atualizados"""
        new_date = datetime.datetime(2025, 1, 24, 10, 0, 0)

        valid_veiculo_entity.marca = "Ford"
        valid_veiculo_entity.modelo = "Fiesta"
        valid_veiculo_entity.ano = 2019
        valid_veiculo_entity.cor = "Vermelho"
        valid_veiculo_entity.updated_at = new_date
        valid_veiculo_entity.is_active = False

        assert valid_veiculo_entity.marca == "Ford"
        assert valid_veiculo_entity.modelo == "Fiesta"
        assert valid_veiculo_entity.ano == 2019
        assert valid_veiculo_entity.cor == "Vermelho"
        assert valid_veiculo_entity.updated_at == new_date
        assert valid_veiculo_entity.is_active is False

    def test_veiculo_entity_equality(self, mock_placa, sample_date):
        """Testa se dois objetos VeiculoEntity com mesmo ID são considerados iguais"""
        veiculo1 = VeiculoEntity(
            id="123",
            placa=mock_placa,
            marca="Toyota",
            modelo="Corolla",
            ano=2020,
            cor="Preto",
            created_at=sample_date,
            updated_at=sample_date,
        )

        veiculo2 = VeiculoEntity(
            id="123",
            placa=mock_placa,
            marca="Honda",
            modelo="Civic",
            ano=2021,
            cor="Branco",
            created_at=sample_date,
            updated_at=sample_date,
        )

        veiculo3 = VeiculoEntity(
            id="456",
            placa=mock_placa,
            marca="Ford",
            modelo="Fiesta",
            ano=2019,
            cor="Azul",
            created_at=sample_date,
            updated_at=sample_date,
        )

        assert veiculo1 == veiculo2  # Mesmo ID
        assert veiculo1 != veiculo3  # IDs diferentes