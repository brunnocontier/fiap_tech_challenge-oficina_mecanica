import pytest

from app.application.veiculos.use_cases import VeiculoDeleteUseCase
from app.domain.veiculos.exceptions.exceptions import VeiculoNotFoundError


class TestVeiculoDeleteUseCase:
    @pytest.fixture
    def delete_use_case(self, mock_veiculo_repository):
        """Cria uma instância do caso de uso para exclusão de veículos"""
        return VeiculoDeleteUseCase(repo=mock_veiculo_repository)

    def test_execute_deletes_veiculo(self, delete_use_case, mock_veiculo_repository, valid_veiculo_entity):
        """Testa a exclusão bem-sucedida de um veículo"""
        # Arrange
        placa = "ABC-1234"
        mock_veiculo_repository.read_by_placa.return_value = valid_veiculo_entity

        # Act
        delete_use_case.execute(placa=placa)

        # Assert
        mock_veiculo_repository.read_by_placa.assert_called_once()
        mock_veiculo_repository.delete.assert_called_once_with(valid_veiculo_entity.id)

    def test_veiculo_not_found(self, delete_use_case, mock_veiculo_repository):
        """Testa a exclusão de um veículo que não existe"""
        # Arrange
        placa = "XYZ-9999"
        mock_veiculo_repository.read_by_placa.return_value = None

        # Act & Assert
        with pytest.raises(VeiculoNotFoundError, match="Vehicle with plate XYZ-9999 not found"):
            delete_use_case.execute(placa=placa)

        mock_veiculo_repository.read_by_placa.assert_called_once()
        mock_veiculo_repository.delete.assert_not_called()

    def test_delete_with_invalid_placa_format(self, delete_use_case, mock_veiculo_repository):
        """Testa exclusão com placa em formato inválido"""
        # Arrange
        invalid_placa = "INVALID123"

        # Act & Assert
        # Como a validação de placa é feita no Value Object, 
        # o erro será lançado antes de chegar no use case
        with pytest.raises(Exception):  # Pode ser ValueError ou InvalidPlacaError
            delete_use_case.execute(placa=invalid_placa)