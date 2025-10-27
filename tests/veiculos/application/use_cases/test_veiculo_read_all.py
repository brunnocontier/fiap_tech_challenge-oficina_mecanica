import pytest

from app.application.veiculos.dtos import VeiculoOutput
from app.application.veiculos.use_cases import VeiculoReadAllUseCase


class TestVeiculoReadAllUseCase:
    @pytest.fixture
    def read_all_use_case(self, mock_veiculo_repository):
        """Cria uma instância do caso de uso para listar todos os veículos"""
        return VeiculoReadAllUseCase(repo=mock_veiculo_repository)

    def test_execute_returns_all_veiculos(self, read_all_use_case, mock_veiculo_repository, valid_veiculo_entity):
        """Testa a listagem bem-sucedida de todos os veículos"""
        # Arrange
        mock_veiculo_repository.read_all.return_value = [valid_veiculo_entity]

        # Act
        result = read_all_use_case.execute()

        # Assert
        mock_veiculo_repository.read_all.assert_called_once()
        assert len(result) == 1
        assert isinstance(result[0], VeiculoOutput)
        assert result[0].placa == "ABC-1234"

    def test_execute_returns_empty_list_when_no_veiculos(self, read_all_use_case, mock_veiculo_repository):
        """Testa a listagem quando não há veículos cadastrados"""
        # Arrange
        mock_veiculo_repository.read_all.return_value = []

        # Act
        result = read_all_use_case.execute()

        # Assert
        mock_veiculo_repository.read_all.assert_called_once()
        assert result == []
        assert len(result) == 0