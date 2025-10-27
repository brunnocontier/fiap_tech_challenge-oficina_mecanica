import pytest

from app.application.veiculos.dtos import VeiculoOutput
from app.application.veiculos.use_cases import VeiculoCreateUseCase
from app.domain.users.exceptions.exceptions import InvalidCpfCnpjError, UserNotFoundError
from app.domain.veiculos.exceptions.exceptions import VeiculoAlreadyExistsError


class TestVeiculoCreateUseCase:
    @pytest.fixture
    def create_use_case(self, mock_veiculo_repository, mock_user_repository):
        """Cria uma instância do caso de uso para criação de veículos"""
        return VeiculoCreateUseCase(repo=mock_veiculo_repository, user_repo=mock_user_repository)

    def test_execute_creates_veiculo_without_user(self, create_use_case, mock_veiculo_repository, veiculo_input_data, valid_veiculo_entity):
        """Testa a criação de um novo veículo sem usuário associado"""
        # Arrange
        mock_veiculo_repository.read_by_placa.return_value = None
        mock_veiculo_repository.create.return_value = valid_veiculo_entity

        # Act
        result = create_use_case.execute(veiculo_input_data, cpf_cnpj_cliente=None)

        # Assert
        mock_veiculo_repository.create.assert_called_once()
        assert isinstance(result, VeiculoOutput)
        assert result.placa == "ABC-1234"
        assert result.marca == "Toyota"

    def test_execute_creates_veiculo_with_user(
        self, create_use_case, mock_veiculo_repository, mock_user_repository, veiculo_input_data, valid_veiculo_entity, valid_user_entity
    ):
        """Testa a criação de um veículo com usuário associado"""
        # Arrange
        mock_veiculo_repository.read_by_placa.return_value = None
        mock_user_repository.read_by_cpf_cnpj.return_value = valid_user_entity
        mock_veiculo_repository.create.return_value = valid_veiculo_entity

        # Act
        result = create_use_case.execute(veiculo_input_data, cpf_cnpj_cliente="12345678909")  # CPF VÁLIDO

        # Assert
        mock_user_repository.read_by_cpf_cnpj.assert_called_once()
        mock_veiculo_repository.create.assert_called_once()
        assert isinstance(result, VeiculoOutput)

    def test_execute_raises_error_when_placa_exists(self, create_use_case, mock_veiculo_repository, veiculo_input_data, valid_veiculo_entity):
        """Testa que exceção é lançada quando placa já existe"""
        # Arrange
        mock_veiculo_repository.read_by_placa.return_value = valid_veiculo_entity

        # Act & Assert
        with pytest.raises(VeiculoAlreadyExistsError, match="Vehicle with this plate already exists"):
            create_use_case.execute(veiculo_input_data, cpf_cnpj_cliente=None)

        mock_veiculo_repository.create.assert_not_called()

    def test_execute_raises_error_when_user_not_found(self, create_use_case, mock_veiculo_repository, mock_user_repository, veiculo_input_data):
        """Testa que exceção é lançada quando usuário não é encontrado"""
        # Arrange
        mock_veiculo_repository.read_by_placa.return_value = None
        mock_user_repository.read_by_cpf_cnpj.return_value = None

        # Act & Assert
        with pytest.raises(UserNotFoundError, match="User with provided CPF/CNPJ not found"):
            create_use_case.execute(veiculo_input_data, cpf_cnpj_cliente="12345678909s")  # CPF VÁLIDO ← CORRIGIDO

        mock_veiculo_repository.create.assert_not_called()

    def test_execute_raises_error_with_invalid_cpf(self, create_use_case, mock_veiculo_repository, veiculo_input_data):
        """Testa que exceção é lançada quando CPF/CNPJ tem formato inválido"""
        # Arrange
        mock_veiculo_repository.read_by_placa.return_value = None

        # Act & Assert
        with pytest.raises(InvalidCpfCnpjError, match="CPF/CNPJ inválido"):
            create_use_case.execute(veiculo_input_data, cpf_cnpj_cliente="12345678900")  # CPF INVÁLIDO

        mock_veiculo_repository.create.assert_not_called()