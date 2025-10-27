import datetime

import pytest

from app.domain.veiculos.entities.veiculos_entity import VeiculoEntity
from app.domain.veiculos.value_objects.placa import Placa
from app.infrastructure.veiculos.db.models.veiculo_model import VeiculoModel
from app.infrastructure.veiculos.mappers.veiculo_entity_model import to_entity, to_model


class TestVeiculoMappers:
    def test_to_entity_with_valid_model(self, sample_date):
        """Testa conversão de Model para Entity"""
        model = VeiculoModel(
            id="123",
            placa="ABC-1234",
            marca="Ford",
            modelo="Fiesta",
            ano=2019,
            cor="Azul",
            user_id="user-456",
            is_active=True,
            created_at=sample_date,
            updated_at=sample_date,
        )

        entity = to_entity(model)

        assert entity is not None
        assert entity.id == "123"
        assert str(entity.placa) == "ABC-1234"
        assert isinstance(entity.placa, Placa)
        assert entity.marca == "Ford"
        assert entity.modelo == "Fiesta"
        assert entity.ano == 2019
        assert entity.cor == "Azul"
        assert entity.user_id == "user-456"

    def test_to_entity_with_none(self):
        """Testa conversão quando model é None"""
        entity = to_entity(None)
        assert entity is None

    def test_to_model_with_valid_entity(self, sample_date):
        """Testa conversão de Entity para Model"""
        placa = Placa("XYZ-5678")

        entity = VeiculoEntity(
            id="789",
            placa=placa,
            marca="Chevrolet",
            modelo="Onix",
            ano=2022,
            cor="Vermelho",
            user_id="user-789",
            is_active=True,
            created_at=sample_date,
            updated_at=sample_date,
        )

        model = to_model(entity)

        assert model.id == "789"
        assert model.placa == "XYZ-5678"
        assert model.marca == "Chevrolet"
        assert model.modelo == "Onix"
        assert model.ano == 2022
        assert model.cor == "Vermelho"
        assert model.user_id == "user-789"
        assert model.is_active is True