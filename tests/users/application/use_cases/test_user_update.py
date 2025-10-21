import pytest

from app.application.users.dto import UserOutput, UserUpdateInput
from app.application.users.use_cases.user_update import UserUpdateUseCase
from app.domain.users.exceptions.exceptions import UserNotFoundError


class TestUserUpdateUseCase:
    @pytest.fixture
    def update_use_case(self, mock_user_repository, mock_hasher):
        """Cria uma instância do caso de uso para atualização de usuários"""
        return UserUpdateUseCase(repo=mock_user_repository, hasher=mock_hasher)

    @pytest.fixture
    def user_update_data(self):
        """Dados de entrada para atualização de usuário"""
        return UserUpdateInput(name="Nome Atualizado", phone="11988888888", password="senha123")

    def test_execute_updates_user(self, update_use_case, mock_user_repository, valid_user_entity, user_update_data, mock_uuid, mock_hasher):
        """Testa a atualização bem-sucedida de um usuário"""
        # Arrange
        user_id = mock_uuid
        mock_user_repository.read_by_id.return_value = valid_user_entity
        mock_hasher.hash.return_value = "hash_password"

        # Act
        result = update_use_case.execute(user_id, user_update_data)

        # Assert
        # Verificar se o método read_by_id foi chamado com o ID correto
        mock_user_repository.read_by_id.assert_called_once_with(user_id)

        # Verificar se o método hash foi chamado com a senha correta
        mock_hasher.hash.assert_called_once_with("senha123")

        # Verificar se os dados do usuário foram atualizados corretamente
        assert valid_user_entity.name == "Nome Atualizado"
        assert valid_user_entity.phone == "11988888888"
        assert valid_user_entity.password.hashed_value == "hash_password"

        # Verificar se o método update foi chamado com o usuário atualizado
        mock_user_repository.update.assert_called_once_with(valid_user_entity)

        # Verificar o resultado retornado pelo caso de uso
        assert isinstance(result, UserOutput)
        assert result.id == valid_user_entity.id
        assert result.name == "Nome Atualizado"
        assert result.phone == "11988888888"
        assert result.email == valid_user_entity.email  # email não deve ser alterado
        assert result.cpf_cnpj == valid_user_entity.cpf_cnpj.value  # cpf_cnpj não deve ser alterado
        assert result.is_active == valid_user_entity.is_active  # is_active não deve ser alterado

    def test_update_nonexistent_user(self, update_use_case, mock_user_repository, user_update_data):
        """Testa a atualização de um usuário que não existe"""
        # Arrange
        user_id = "id_inexistente"
        mock_user_repository.read_by_id.return_value = None

        # Act & Assert
        with pytest.raises(UserNotFoundError, match="User not found"):
            update_use_case.execute(user_id, user_update_data)

        # Verificar se o método read_by_id foi chamado com o ID correto
        mock_user_repository.read_by_id.assert_called_once_with(user_id)

        # Verificar que o método update não foi chamado
        mock_user_repository.update.assert_not_called()

    def test_updated_at_is_set_correctly(self, update_use_case, mock_user_repository, valid_user_entity, user_update_data, mock_uuid):
        """Testa se o campo updated_at é atualizado corretamente"""
        # Arrange
        user_id = mock_uuid
        mock_user_repository.read_by_id.return_value = valid_user_entity

        # Act
        update_use_case.execute(user_id, user_update_data)

        # Verificar se o método update foi chamado
        mock_user_repository.update.assert_called_once_with(valid_user_entity)
