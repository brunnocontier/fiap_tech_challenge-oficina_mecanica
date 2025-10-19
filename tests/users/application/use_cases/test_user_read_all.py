import pytest

from app.application.users.dto import UserOutput
from app.application.users.use_cases.user_read_all import UserReadAllUseCase


class TestUserReadAllUseCase:
    @pytest.fixture
    def read_all_use_case(self, mock_user_repository):
        """Cria uma instância do caso de uso para listar todos os usuários"""
        return UserReadAllUseCase(user_repository=mock_user_repository)

    def test_execute_returns_all_users(self, read_all_use_case, mock_user_repository, valid_user_entity):
        """Testa a listagem bem-sucedida de todos os usuários"""
        # Arrange
        mock_user_repository.read_all.return_value = [valid_user_entity]

        # Act
        result = read_all_use_case.execute()

        # Assert
        # Verificar se o método read_all foi chamado
        mock_user_repository.read_all.assert_called_once()

        # Verificar se o resultado contém os usuários esperados
        assert len(result) == 1
        assert isinstance(result[0], UserOutput)
        assert result[0].id == valid_user_entity.id
        assert result[0].email == valid_user_entity.email
        assert result[0].name == valid_user_entity.name
        assert result[0].cpf_cnpj == valid_user_entity.cpf_cnpj.value
        assert result[0].phone == valid_user_entity.phone
        assert result[0].is_active == valid_user_entity.is_active
        assert result[0].created_at == valid_user_entity.created_at
        assert result[0].updated_at == valid_user_entity.updated_at

    def test_execute_returns_multiple_users(self, read_all_use_case, mock_user_repository, valid_user_entity):
        """Testa a listagem de múltiplos usuários"""
        # Arrange
        # Criar um segundo usuário para o teste
        second_user = valid_user_entity
        second_user.id = "456e7890-f12g-34h5-i678-9012345678"
        second_user.email = "outro@teste.com"
        second_user.name = "Outro Usuário"

        mock_user_repository.read_all.return_value = [valid_user_entity, second_user]

        # Act
        result = read_all_use_case.execute()

        # Assert
        # Verificar se o método read_all foi chamado
        mock_user_repository.read_all.assert_called_once()

        # Verificar se o resultado contém os usuários esperados
        assert len(result) == 2

        # Verificar o primeiro usuário
        assert result[0].id == valid_user_entity.id
        assert result[0].email == valid_user_entity.email
        assert result[0].name == valid_user_entity.name

        # Verificar o segundo usuário
        assert result[1].id == second_user.id
        assert result[1].email == "outro@teste.com"
        assert result[1].name == "Outro Usuário"

    def test_execute_returns_empty_list_when_no_users(self, read_all_use_case, mock_user_repository):
        """Testa a listagem quando não há usuários cadastrados"""
        # Arrange
        mock_user_repository.read_all.return_value = []

        # Act
        result = read_all_use_case.execute()

        # Assert
        # Verificar se o método read_all foi chamado
        mock_user_repository.read_all.assert_called_once()

        # Verificar se o resultado é uma lista vazia
        assert result == []
        assert len(result) == 0
