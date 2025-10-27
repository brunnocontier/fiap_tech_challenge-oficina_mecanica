import pytest

from app.application.veiculos.dtos import VeiculoOutput
from app.application.veiculos.use_cases import VeiculoReadByIdUseCase
from app.domain.veiculos.exceptions.exceptions import VeiculoNotFoundError


class TestVeiculoReadByIdUseCase:
    @pytest.fixture
    def read_by_id_use_case(self, mock_veiculo_repository):
        """Cria uma instância do caso de uso para buscar veículo por ID"""
        return VeiculoReadByIdUseCase(repo=mock_veiculo_repository)

    def test_execute_returns_veiculo(self, read_by_id_use_case, mock_veiculo_repository, valid_veiculo_entity, mock_uuid):
        """Testa a busca bem-sucedida de um veículo por ID"""
        # Arrange
        mock_veiculo_repository.read_by_id.return_value = valid_veiculo_entity

        # Act
        result = read_by_id_use_case.execute(mock_uuid)

        # Assert
        mock_veiculo_repository.read_by_id.assert_called_once_with(mock_uuid)
        assert isinstance(result, VeiculoOutput)
        assert result.id == valid_veiculo_entity.id
        assert result.placa == "ABC-1234"

    def test_veiculo_not_found(self, read_by_id_use_case, mock_veiculo_repository):
        """Testa a busca de um veículo que não existe"""
        # Arrange
        mock_veiculo_repository.read_by_id.return_value = None

        # Act & Assert
        with pytest.raises(VeiculoNotFoundError, match="Vehicle not found"):
            read_by_id_use_case.execute("id_inexistente")

        mock_veiculo_repository.read_by_id.assert_called_once_with("id_inexistente")