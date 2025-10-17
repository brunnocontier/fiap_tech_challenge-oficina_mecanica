import pytest

from app.users.application.dto import UserOutput
from app.users.application.use_cases.user_read_by_id import UserReadUseCase


class TestUserReadUseCase:
    @pytest.fixture
    def read_use_case(self, mock_user_repository):
        """Cria uma instância do caso de uso para buscar usuário por ID"""
        return UserReadUseCase(user_repository=mock_user_repository)

    def test_execute_returns_user(self, read_use_case, mock_user_repository, valid_user_entity, mock_uuid):
        """Testa a busca bem-sucedida de um usuário por ID"""
        # Arrange
        user_id = mock_uuid
        mock_user_repository.read_by_id.return_value = valid_user_entity

        # Act
        result = read_use_case.execute(user_id)

        # Assert
        # Verificar se o método read_by_id foi chamado com o ID correto
        mock_user_repository.read_by_id.assert_called_once_with(user_id)

        # Verificar se o resultado contém os dados esperados do usuário
        assert isinstance(result, UserOutput)
        assert result.id == valid_user_entity.id
        assert result.email == valid_user_entity.email
        assert result.name == valid_user_entity.name
        assert result.cpf_cnpj == valid_user_entity.cpf_cnpj.value
        assert result.phone == valid_user_entity.phone
        assert result.is_active == valid_user_entity.is_active
        assert result.created_at == valid_user_entity.created_at
        assert result.updated_at == valid_user_entity.updated_at

    def test_user_not_found(self, read_use_case, mock_user_repository):
        """Testa a busca de um usuário que não existe"""
        # Arrange
        user_id = "id_inexistente"
        mock_user_repository.read_by_id.return_value = None

        # Act & Assert
        with pytest.raises(ValueError, match="User not found"):
            read_use_case.execute(user_id)

        # Verificar se o método read_by_id foi chamado com o ID correto
        mock_user_repository.read_by_id.assert_called_once_with(user_id)
