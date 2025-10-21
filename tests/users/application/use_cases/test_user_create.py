import pytest

from app.application.users.dto import UserOutput
from app.application.users.use_cases import UserCreateUseCase
from app.domain.users.entities.user_entities import UserEntity


class TestUserCreateUseCase:
    @pytest.fixture
    def create_use_case(self, mock_user_repository, mock_hasher):
        """Cria uma instância do caso de uso para criação de usuários"""
        return UserCreateUseCase(repo=mock_user_repository, hasher=mock_hasher)

    def test_execute_creates_user(self, create_use_case, mock_user_repository, user_input_data):
        """Testa a criação de um novo usuário"""
        # Act
        mock_user_repository.read_by_email.return_value = None  # Simula que o usuário não existe

        result = create_use_case.execute(user_input_data)

        # Assert
        # Verificar se o repositório foi chamado para criar o usuário
        mock_user_repository.create.assert_called_once()

        # Verificar o resultado retornado pelo caso de uso
        assert isinstance(result, UserOutput)
        assert result.email == "usuario@teste.com"
        assert result.name == "Novo Usuário"
        assert result.cpf_cnpj == "52998224725"
        assert result.phone == "11999999999"
        assert result.is_active is True

    def test_password_is_hashed(self, create_use_case, mock_user_repository, mock_hasher, user_input_data):
        """Testa se a senha é transformada em um objeto Password usando o hasher e o repositório é chamado"""
        # Act
        mock_user_repository.read_by_email.return_value = None  # Simula que o usuário não existe

        create_use_case.execute(user_input_data)

        # Assert
        # Verificar se o repositório foi chamado
        mock_user_repository.create.assert_called_once()

        # Verificar se o hasher foi usado durante o processo
        mock_hasher.hash.assert_called_once()

    def test_validates_and_creates_user_entity(self, create_use_case, mock_user_repository, user_input_data):
        """Testa se o caso de uso cria uma entidade de usuário corretamente"""
        # Act

        mock_user_repository.read_by_email.return_value = None  # Simula que o usuário não existe

        create_use_case.execute(user_input_data)

        # Assert
        mock_user_repository.create.assert_called_once()

        # Verificar que uma entidade UserEntity foi passada para o repositório
        created_user = mock_user_repository.create.call_args[1]["user"]
        assert isinstance(created_user, UserEntity)
        assert created_user.email == user_input_data.email
        assert created_user.name == user_input_data.name
        assert created_user.phone == user_input_data.phone
