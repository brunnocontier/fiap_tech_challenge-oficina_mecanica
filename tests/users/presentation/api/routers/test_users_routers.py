from unittest.mock import Mock

import pytest
from fastapi import status
from fastapi.testclient import TestClient

from app.application.users.dto import UserAuthenticateOutput, UserOutput
from app.application.users.dto.user_output import UserTokenOutput
from app.domain.users.exceptions.exceptions import (
    InvalidCpfCnpjError,
    InvalidCredentialsError,
    UnauthorizedError,
    UserAlreadyExistsError,
    UserNotFoundError,
)
from app.main import app
from app.presentation.users.api.dependencies.dependencies import (
    get_auth_uc,
    get_create_uc,
    get_current_user,
    get_delete_uc,
    get_read_all_uc,
    get_read_uc,
    get_update_uc,
)


class TestUsersRouters:
    @pytest.fixture
    def sample_user_output(self):
        """Exemplo de UserOutput para testes"""
        return UserOutput(
            id="123e4567-e89b-12d3-a456-426614174000",
            email="usuario@teste.com",
            name="Usuário de Teste",
            cpf_cnpj="529.982.247-25",
            phone="11999999999",
            is_active=True,
            role="CLIENT",
        )

    @pytest.fixture
    def sample_auth_output(self, sample_user_output):
        """Exemplo de UserAuthenticateOutput para testes"""
        token_output = UserTokenOutput(access_token="jwt_token_example")
        return UserAuthenticateOutput(user=sample_user_output, token=token_output)

    @pytest.fixture
    def mock_current_user(self, sample_user_output):
        """Mock do usuário autenticado"""
        return lambda: sample_user_output

    def test_authenticate_success(self, sample_auth_output):
        """Testa autenticação bem-sucedida"""
        # Arrange
        login_data = {"email": "usuario@teste.com", "password": "senha123"}
        mock_uc_authenticate = Mock()
        mock_uc_authenticate.execute.return_value = sample_auth_output

        with TestClient(app) as test_client:
            app.dependency_overrides[get_auth_uc] = lambda: mock_uc_authenticate
            # Act
            response = test_client.post("/users/authenticate", json=login_data)
            app.dependency_overrides.clear()

        # Assert
        assert response.status_code == status.HTTP_200_OK
        response_data = response.json()
        assert "user" in response_data
        assert "token" in response_data
        assert response_data["user"]["email"] == login_data["email"]
        assert response_data["token"]["access_token"] == "jwt_token_example"

    def test_authenticate_unauthorized_error(self, sample_user_output):
        """Testa autenticação com erro de não autorizado"""
        # Arrange
        login_data = {"email": "usuario@teste.com", "password": "senha_errada"}
        mock_auth_use_case = Mock()
        mock_auth_use_case.execute.side_effect = UnauthorizedError("Invalid email or password")

        # Act
        with TestClient(app) as test_client:
            app.dependency_overrides[get_auth_uc] = lambda: mock_auth_use_case
            app.dependency_overrides[get_current_user] = lambda: sample_user_output
            response = test_client.post("/users/authenticate", json=login_data)
            app.dependency_overrides.clear()

        # Assert
        assert response.status_code == status.HTTP_401_UNAUTHORIZED
        assert response.json()["detail"] == "Invalid email or password"

    def test_authenticate_invalid_credentials_error(self, sample_user_output):
        """Testa autenticação com credenciais inválidas"""
        # Arrange
        login_data = {"email": "usuario@inexistente.com", "password": "senha123"}
        mock_auth_use_case = Mock()
        mock_auth_use_case.execute.side_effect = InvalidCredentialsError("Invalid email or password")

        # Act
        with TestClient(app) as test_client:
            app.dependency_overrides[get_auth_uc] = lambda: mock_auth_use_case
            app.dependency_overrides[get_current_user] = lambda: sample_user_output
            response = test_client.post("/users/authenticate", json=login_data)
            app.dependency_overrides.clear()

        # Assert
        assert response.status_code == status.HTTP_401_UNAUTHORIZED
        assert response.json()["detail"] == "Invalid email or password"

    def test_read_users_success(self, sample_user_output):
        """Testa listagem de usuários com sucesso"""
        # Arrange
        mock_read_all_use_case = Mock()
        mock_read_all_use_case.execute.return_value = [sample_user_output]

        # Act
        with TestClient(app) as test_client:
            app.dependency_overrides[get_read_all_uc] = lambda: mock_read_all_use_case
            app.dependency_overrides[get_current_user] = lambda: sample_user_output
            response = test_client.get("/users/")
            app.dependency_overrides.clear()

        # Assert
        assert response.status_code == status.HTTP_200_OK
        response_data = response.json()
        assert len(response_data) == 1
        assert response_data[0]["email"] == sample_user_output.email
        mock_read_all_use_case.execute.assert_called_once()

    def test_read_user_success(self, sample_user_output):
        """Testa leitura de usuário específico com sucesso"""
        # Arrange
        user_id = "123e4567-e89b-12d3-a456-426614174000"
        mock_read_use_case = Mock()
        mock_read_use_case.execute.return_value = sample_user_output

        # Act
        with TestClient(app) as test_client:
            app.dependency_overrides[get_read_uc] = lambda: mock_read_use_case
            app.dependency_overrides[get_current_user] = lambda: sample_user_output
            response = test_client.get(f"/users/{user_id}")
            app.dependency_overrides.clear()

        # Assert
        assert response.status_code == status.HTTP_200_OK
        response_data = response.json()
        assert response_data["id"] == user_id
        assert response_data["email"] == sample_user_output.email
        mock_read_use_case.execute.assert_called_once_with(user_id=user_id)

    def test_create_user_success(self, sample_user_output):
        """Testa criação de usuário com sucesso"""
        # Arrange
        user_data = {
            "email": "novo@usuario.com",
            "password": "senha123",
            "name": "Novo Usuário",
            "cpf_cnpj": "123.456.789-00",
            "phone": "(11) 98765-4321",
            "role": "CLIENT",
        }
        mock_create_use_case = Mock()
        mock_create_use_case.execute.return_value = sample_user_output

        # Act
        with TestClient(app) as test_client:
            app.dependency_overrides[get_create_uc] = lambda: mock_create_use_case
            app.dependency_overrides[get_current_user] = lambda: sample_user_output
            response = test_client.post("/users/", json=user_data)
            app.dependency_overrides.clear()

        # Assert
        assert response.status_code == status.HTTP_200_OK
        response_data = response.json()
        assert response_data["email"] == sample_user_output.email
        mock_create_use_case.execute.assert_called_once()

    def test_create_user_already_exists_error(self, sample_user_output):
        """Testa criação de usuário que já existe"""
        # Arrange
        user_data = {
            "email": "existente@usuario.com",
            "password": "senha123",
            "name": "Usuário Existente",
            "cpf_cnpj": "123.456.789-00",
            "phone": "(11) 98765-4321",
            "role": "CLIENT",
        }
        mock_create_use_case = Mock()
        mock_create_use_case.execute.side_effect = UserAlreadyExistsError("Usuário já existe")

        # Act
        with TestClient(app) as test_client:
            app.dependency_overrides[get_create_uc] = lambda: mock_create_use_case
            app.dependency_overrides[get_current_user] = lambda: sample_user_output
            response = test_client.post("/users/", json=user_data)
            app.dependency_overrides.clear()

        # Assert
        assert response.status_code == status.HTTP_409_CONFLICT
        assert response.json()["detail"] == "Usuário já existe"

    def test_create_user_invalid_cpf_error(self, sample_user_output):
        """Testa criação de usuário com CPF inválido"""
        # Arrange
        user_data = {
            "email": "usuario@teste.com",
            "password": "senha123",
            "name": "Usuário Teste",
            "cpf_cnpj": "123.456.789-99",  # CPF inválido
            "phone": "(11) 98765-4321",
            "role": "CLIENT",
        }
        mock_create_use_case = Mock()
        mock_create_use_case.execute.side_effect = InvalidCpfCnpjError("CPF inválido")

        # Act
        with TestClient(app) as test_client:
            app.dependency_overrides[get_create_uc] = lambda: mock_create_use_case
            app.dependency_overrides[get_current_user] = lambda: sample_user_output
            response = test_client.post("/users/", json=user_data)
            app.dependency_overrides.clear()

        # Assert
        assert response.status_code == status.HTTP_400_BAD_REQUEST
        assert response.json()["detail"] == "CPF inválido"

    def test_update_user_success(self, sample_user_output):
        """Testa atualização de usuário com sucesso"""
        # Arrange
        user_id = "123e4567-e89b-12d3-a456-426614174000"
        update_data = {"name": "Nome Atualizado", "phone": "(11) 99999-8888"}
        mock_update_use_case = Mock()
        mock_update_use_case.execute.return_value = sample_user_output

        # Act
        with TestClient(app) as test_client:
            app.dependency_overrides[get_update_uc] = lambda: mock_update_use_case
            app.dependency_overrides[get_current_user] = lambda: sample_user_output
            response = test_client.put(f"/users/{user_id}", json=update_data)
            app.dependency_overrides.clear()

        # Assert
        assert response.status_code == status.HTTP_200_OK
        response_data = response.json()
        assert response_data["email"] == sample_user_output.email
        mock_update_use_case.execute.assert_called_once()

    def test_update_user_not_found_error(self, sample_user_output):
        """Testa atualização de usuário que não existe"""
        # Arrange
        user_id = "inexistente-id"
        update_data = {"name": "Nome Atualizado"}
        mock_update_use_case = Mock()
        mock_update_use_case.execute.side_effect = UserNotFoundError("Usuário não encontrado")

        # Act
        with TestClient(app) as test_client:
            app.dependency_overrides[get_update_uc] = lambda: mock_update_use_case
            app.dependency_overrides[get_current_user] = lambda: sample_user_output
            response = test_client.put(f"/users/{user_id}", json=update_data)
            app.dependency_overrides.clear()

        # Assert
        assert response.status_code == status.HTTP_404_NOT_FOUND
        assert response.json()["detail"] == "Usuário não encontrado"

    def test_delete_user_success(self, sample_user_output):
        """Testa exclusão de usuário com sucesso"""
        # Arrange
        user_id = "123e4567-e89b-12d3-a456-426614174000"
        mock_delete_use_case = Mock()

        # Act
        with TestClient(app) as test_client:
            app.dependency_overrides[get_delete_uc] = lambda: mock_delete_use_case
            app.dependency_overrides[get_current_user] = lambda: sample_user_output
            response = test_client.delete(f"/users/{user_id}")
            app.dependency_overrides.clear()

        # Assert
        assert response.status_code == status.HTTP_204_NO_CONTENT
        mock_delete_use_case.execute.assert_called_once_with(user_id=user_id)

    def test_delete_user_not_found_error(self, sample_user_output):
        """Testa exclusão de usuário que não existe"""
        # Arrange
        user_id = "inexistente-id"
        mock_delete_use_case = Mock()
        mock_delete_use_case.execute.side_effect = UserNotFoundError("Usuário não encontrado")

        # Act
        with TestClient(app) as test_client:
            app.dependency_overrides[get_delete_uc] = lambda: mock_delete_use_case
            app.dependency_overrides[get_current_user] = lambda: sample_user_output
            response = test_client.delete(f"/users/{user_id}")
            app.dependency_overrides.clear()

        # Assert
        assert response.status_code == status.HTTP_404_NOT_FOUND
        assert response.json()["detail"] == "Usuário não encontrado"
