import pytest

from app.application.users.dto import UserAuthenticateOutput
from app.application.users.use_cases import UserAuthUseCase
from app.domain.users.exceptions.exceptions import InvalidCredentialsError, UnauthorizedError


class TestUserAuthUseCase:
    @pytest.fixture
    def auth_use_case(self, mock_user_repository, mock_jwt_service, mock_hasher):
        """Cria uma instância do caso de uso para autenticação"""
        return UserAuthUseCase(repo=mock_user_repository, jwt_service=mock_jwt_service, hasher=mock_hasher)

    def test_auth_successful(self, auth_use_case, mock_user_repository, mock_hasher, valid_user_entity):
        """Testa autenticação bem-sucedida de usuário"""
        # Arrange
        email = "usuario@teste.com"
        password = "senha123"

        mock_user_repository.read_by_email.return_value = valid_user_entity

        # Act
        result = auth_use_case.execute(email, password)

        # Assert
        mock_user_repository.read_by_email.assert_called_once_with(email)

        assert isinstance(result, UserAuthenticateOutput)
        assert result.token.access_token == "token_jwt"
        assert result.token.token_type == "Bearer"
        assert result.user.email == email
        assert result.user.name == "Usuário de Teste"

        mock_hasher.verify.assert_called_once()

    def test_auth_invalid_email(self, auth_use_case, mock_user_repository):
        """Testa autenticação com email inexistente"""
        # Arrange
        mock_user_repository.read_by_email.return_value = None
        email = "email_inexistente@teste.com"
        password = "senha123"

        # Act / Assert
        with pytest.raises(UnauthorizedError, match="Invalid email or password"):
            auth_use_case.execute(email, password)

        mock_user_repository.read_by_email.assert_called_once_with(email)

    def test_auth_invalid_password(self, auth_use_case, mock_user_repository, mock_hasher):
        """Testa autenticação com senha incorreta"""
        # Arrange
        mock_hasher.verify.return_value = False
        email = "usuario@teste.com"
        password = "senha_errada"

        # Act / Assert
        with pytest.raises(InvalidCredentialsError, match="Invalid email or password"):
            auth_use_case.execute(email, password)

        mock_user_repository.read_by_email.assert_called_once_with(email)
        mock_hasher.verify.assert_called_once()
