import pytest

from app.application.veiculos.dtos import VeiculoOutput
from app.application.veiculos.use_cases import VeiculoReadByProprietarioUseCase
from app.domain.users.exceptions.exceptions import UserNotFoundError


class TestVeiculoReadByProprietarioUseCase:
    @pytest.fixture
    def use_case(self, mock_veiculo_repository, mock_user_repository):
        return VeiculoReadByProprietarioUseCase(
            repo=mock_veiculo_repository,
            user_repo=mock_user_repository
        )

    def test_success_flow(
        self, 
        use_case, 
        mock_user_repository, 
        mock_veiculo_repository,
        valid_user_entity,
        valid_veiculo_entity
    ):
        # Arrange
        cpf_cnpj = "529.982.247-25"
        mock_user_repository.read_by_cpf_cnpj.return_value = valid_user_entity
        mock_veiculo_repository.read_by_user_id.return_value = [valid_veiculo_entity]
        
        # Act
        result = use_case.execute(cpf_cnpj)
        
        # Assert
        assert len(result) == 1
        veiculo = result[0]
        assert isinstance(veiculo, VeiculoOutput)
        assert veiculo.user_id == valid_user_entity.id
        assert veiculo.placa == str(valid_veiculo_entity.placa)

    def test_user_not_found(self, use_case, mock_user_repository):
        # Arrange
        cpf_cnpj = "529.982.247-25"
        mock_user_repository.read_by_cpf_cnpj.return_value = None

        # Act & Assert
        with pytest.raises(UserNotFoundError, match=f"Cliente com CPF/CNPJ {cpf_cnpj} não encontrado"):
            use_case.execute(cpf_cnpj)

    def test_user_without_vehicles(
        self,
        use_case,
        mock_user_repository,
        mock_veiculo_repository,
        valid_user_entity
    ):
        # Arrange
        cpf_cnpj = "529.982.247-25"
        mock_user_repository.read_by_cpf_cnpj.return_value = valid_user_entity
        mock_veiculo_repository.read_by_user_id.return_value = []  # sem veículos

        # Act
        result = use_case.execute(cpf_cnpj)

        # Assert
        assert isinstance(result, list)
        assert len(result) == 0  # lista vazia