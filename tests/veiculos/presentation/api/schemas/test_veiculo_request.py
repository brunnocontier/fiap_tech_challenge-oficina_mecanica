import pytest
from pydantic import ValidationError

from app.presentation.veiculos.api.schemas.veiculo_request import VeiculoCreateSchema, VeiculoUpdateSchema


class TestVeiculoRequestSchemas:
    def test_veiculo_create_schema_valid(self):
        """Testa criação de schema de veículo com dados válidos"""
        data = {
            "placa": "ABC-1234",
            "marca": "Toyota",
            "modelo": "Corolla",
            "ano": 2020,
            "cor": "Preto",
            "cpf_cnpj_cliente": "529.982.247-25",
        }

        schema = VeiculoCreateSchema(**data)

        assert schema.placa == "ABC-1234"
        assert schema.marca == "Toyota"
        assert schema.ano == 2020

    def test_veiculo_create_schema_invalid_ano(self):
        """Testa criação de schema com ano inválido"""
        data = {
            "placa": "ABC-1234",
            "marca": "Toyota",
            "modelo": "Corolla",
            "ano": 1800,  # Ano inválido
            "cor": "Preto",
        }

        with pytest.raises(ValidationError):
            VeiculoCreateSchema(**data)

    def test_veiculo_update_schema(self):
        """Testa schema de atualização de veículo"""
        data = {"marca": "Honda", "modelo": "Civic"}

        schema = VeiculoUpdateSchema(**data)

        assert schema.marca == "Honda"
        assert schema.modelo == "Civic"
        assert schema.ano is None