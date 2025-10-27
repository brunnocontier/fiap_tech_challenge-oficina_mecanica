import pytest

from app.application.veiculos.dtos import VeiculoOutput
from app.application.veiculos.use_cases import VeiculoReadByPlacaUseCase
from app.domain.veiculos.exceptions.exceptions import VeiculoNotFoundError


class TestVeiculoReadByPlacaUseCase:
    @pytest.fixture
    def read_by_placa_use_case(self, mock_veiculo_repository):
        """Cria uma instância do caso de uso para buscar veículo por placa"""
        return VeiculoReadByPlacaUseCase(repo=mock_veiculo_repository)

    def test_execute_returns_veiculo(self, read_by_placa_use_case, mock_veiculo_repository, valid_veiculo_entity):
        """Testa a busca bem-sucedida de um veículo por placa"""
        # Arrange
        mock_veiculo_repository.read_by_placa.return_value = valid_veiculo_entity

        # Act
        result = read_by_placa_use_case.execute("ABC-1234")

        # Assert
        mock_veiculo_repository.read_by_placa.assert_called_once()
        assert isinstance(result, VeiculoOutput)
        assert result.placa == "ABC-1234"

    def test_veiculo_not_found(self, read_by_placa_use_case, mock_veiculo_repository):
        """Testa a busca de um veículo que não existe"""
        # Arrange
        mock_veiculo_repository.read_by_placa.return_value = None

        # Act & Assert
        with pytest.raises(VeiculoNotFoundError, match="Vehicle not found"):
            read_by_placa_use_case.execute("XYZ-9999")