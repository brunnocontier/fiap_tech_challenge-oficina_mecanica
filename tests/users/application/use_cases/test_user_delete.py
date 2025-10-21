import pytest

from app.application.users.use_cases import UserDeleteUseCase
from app.domain.users.exceptions.exceptions import UserNotFoundError


class TestUserDeleteUseCase:
    @pytest.fixture
    def delete_use_case(self, mock_user_repository):
        """Cria uma instância do caso de uso para exclusão de usuários"""
        return UserDeleteUseCase(repo=mock_user_repository)

    def test_execute_deletes_user(self, delete_use_case, mock_user_repository, mock_uuid):
        """Testa a exclusão bem-sucedida de um usuário"""
        # Arrange
        user_id = mock_uuid

        # Act
        delete_use_case.execute(user_id)

        # Assert
        # Verificar se o método read_by_id foi chamado com o ID correto
        mock_user_repository.read_by_id.assert_called_once_with(user_id)

        # Verificar se o método delete foi chamado com o ID correto
        mock_user_repository.delete.assert_called_once_with(user_id)

    def test_user_not_found(self, delete_use_case, mock_user_repository):
        """Testa a exclusão de um usuário que não existe"""
        # Arrange
        user_id = "id_inexistente"
        mock_user_repository.read_by_id.return_value = None

        # Act & Assert
        with pytest.raises(UserNotFoundError, match="User not found"):
            delete_use_case.execute(user_id)

        # Verificar se o método read_by_id foi chamado com o ID correto
        mock_user_repository.read_by_id.assert_called_once_with(user_id)

        # Verificar que o método delete não foi chamado
        mock_user_repository.delete.assert_not_called()
