import pytest

from app.application.veiculos.dtos import VeiculoOutput, VeiculoUpdateInput
from app.application.veiculos.use_cases import VeiculoUpdateUseCase
from app.domain.veiculos.exceptions.exceptions import InvalidPlacaError, VeiculoNotFoundError


class TestVeiculoUpdateUseCase:
    @pytest.fixture
    def update_use_case(self, mock_veiculo_repository):
        """Cria uma instância do caso de uso para atualização de veículos"""
        return VeiculoUpdateUseCase(repo=mock_veiculo_repository)

    @pytest.fixture
    def veiculo_update_data(self):
        """Dados de entrada para atualização de veículo"""
        return VeiculoUpdateInput(marca="Honda", modelo="Civic", ano=2021, cor="Branco")

    def test_execute_updates_veiculo(
        self, update_use_case, mock_veiculo_repository, valid_veiculo_entity, veiculo_update_data
    ):
        """Testa a atualização bem-sucedida de um veículo"""
        # Arrange
        placa = "ABC-1234"
        mock_veiculo_repository.read_by_placa.return_value = valid_veiculo_entity
        mock_veiculo_repository.update.return_value = valid_veiculo_entity

        # Act
        result = update_use_case.execute(placa=placa, data=veiculo_update_data)

        # Assert
        mock_veiculo_repository.read_by_placa.assert_called_once()
        mock_veiculo_repository.update.assert_called_once_with(valid_veiculo_entity)

        assert isinstance(result, VeiculoOutput)
        assert result.placa == "ABC-1234"

    def test_update_nonexistent_veiculo(self, update_use_case, mock_veiculo_repository, veiculo_update_data):
        """Testa a atualização de um veículo que não existe"""
        # Arrange
        placa = "XYZ-9999"
        mock_veiculo_repository.read_by_placa.return_value = None

        # Act & Assert
        with pytest.raises(VeiculoNotFoundError, match="Vehicle with plate XYZ-9999 not found"):
            update_use_case.execute(placa=placa, data=veiculo_update_data)

        mock_veiculo_repository.read_by_placa.assert_called_once()
        mock_veiculo_repository.update.assert_not_called()

    def test_update_with_invalid_placa(self, update_use_case, veiculo_update_data):
        """Testa atualização com placa inválida"""
        # Arrange
        invalid_placa = "INVALID"

        # Act & Assert
        with pytest.raises(InvalidPlacaError, match="Formato de placa inválido"):
            update_use_case.execute(placa=invalid_placa, data=veiculo_update_data)

    def test_update_partial_data(self, update_use_case, mock_veiculo_repository, valid_veiculo_entity):
        """Testa atualização parcial de dados (apenas marca)"""
        # Arrange
        placa = "ABC-1234"
        partial_data = VeiculoUpdateInput(marca="Ford")
        mock_veiculo_repository.read_by_placa.return_value = valid_veiculo_entity
        mock_veiculo_repository.update.return_value = valid_veiculo_entity

        # Act
        result = update_use_case.execute(placa=placa, data=partial_data)

        # Assert
        assert isinstance(result, VeiculoOutput)
        mock_veiculo_repository.update.assert_called_once()