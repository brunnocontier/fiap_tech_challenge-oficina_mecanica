import pytest

from app.domain.veiculos.entities.veiculos_entity import VeiculoEntity
from app.domain.veiculos.value_objects.placa import Placa
from app.infrastructure.veiculos.repositories.veiculos_repository import SqlAlchemyVeiculoRepository


class TestSqlAlchemyVeiculoRepository:
    @pytest.fixture
    def repository(self, mock_session):
        """Cria instância do repositório para testes"""
        return SqlAlchemyVeiculoRepository(session=mock_session)

    def test_create_veiculo(self, repository, valid_veiculo_entity):
        """Testa criação de veículo no repositório"""
        created = repository.create(valid_veiculo_entity)

        assert created is not None
        assert created.id == valid_veiculo_entity.id
        assert str(created.placa) == "ABC-1234"
        assert created.marca == "Toyota"

    def test_read_by_id(self, repository, valid_veiculo_entity):
        """Testa busca de veículo por ID"""
        repository.create(valid_veiculo_entity)

        found = repository.read_by_id(valid_veiculo_entity.id)

        assert found is not None
        assert found.id == valid_veiculo_entity.id
        assert found.marca == "Toyota"

    def test_read_by_id_not_found(self, repository):
        """Testa busca de veículo por ID quando não encontra"""
        result = repository.read_by_id("non-existent-id")
        assert result is None

    def test_read_by_placa(self, repository, valid_veiculo_entity):
        """Testa busca de veículo por placa"""
        repository.create(valid_veiculo_entity)

        found = repository.read_by_placa(Placa("ABC-1234"))

        assert found is not None
        assert str(found.placa) == "ABC-1234"

    def test_read_by_placa_not_found(self, repository):
        """Testa busca de veículo por placa quando não encontra"""
        result = repository.read_by_placa(Placa("XYZ-9999"))
        assert result is None

    def test_read_all(self, repository, valid_veiculo_entity):
        """Testa listagem de todos os veículos"""
        repository.create(valid_veiculo_entity)

        veiculos = repository.read_all()

        assert len(veiculos) > 0
        assert veiculos[0].marca == "Toyota"

    def test_update_veiculo(self, repository, valid_veiculo_entity):
        """Testa atualização de veículo"""
        repository.create(valid_veiculo_entity)

        valid_veiculo_entity.marca = "Honda"
        valid_veiculo_entity.modelo = "Civic"

        updated = repository.update(valid_veiculo_entity)

        assert updated.marca == "Honda"
        assert updated.modelo == "Civic"

    def test_delete_veiculo(self, repository, valid_veiculo_entity):
        """Testa exclusão de veículo"""
        repository.create(valid_veiculo_entity)

        repository.delete(valid_veiculo_entity.id)

        result = repository.read_by_id(valid_veiculo_entity.id)
        assert result is None