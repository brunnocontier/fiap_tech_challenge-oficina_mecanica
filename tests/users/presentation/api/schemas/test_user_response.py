from datetime import datetime

import pytest

from app.application.users.dto import UserAuthenticateOutput, UserOutput
from app.application.users.dto.user_output import UserTokenOutput
from app.presentation.users.api.schemas.user_response import (
    UserAuthenticateSchema,
    UserSchema,
    UserTokenSchema,
)


class TestUserResponseSchemas:
    @pytest.fixture
    def sample_date(self):
        """Data de exemplo para testes"""
        return datetime(2025, 10, 17, 14, 30, 0)

    @pytest.fixture
    def user_output_dto(self, sample_date):
        """DTO de saída de usuário para testes"""
        return UserOutput(
            id="123e4567-e89b-12d3-a456-426614174000",
            email="usuario@teste.com",
            name="Usuário de Teste",
            cpf_cnpj="529.982.247-25",
            phone="11999999999",
            is_active=True,
            role="ADMIN",
            created_at=sample_date,
            updated_at=sample_date,
        )

    @pytest.fixture
    def user_auth_output_dto(self, user_output_dto):
        """DTO de autenticação de usuário para testes"""
        token_output = UserTokenOutput(access_token="jwt_token_example")
        return UserAuthenticateOutput(user=user_output_dto, token=token_output)

    def test_user_schema_from_dto(self, user_output_dto):
        """Testa conversão de DTO para schema de usuário"""
        # Act
        schema = UserSchema.from_dto(user_output_dto)

        # Assert
        assert schema.id == user_output_dto.id
        assert schema.email == user_output_dto.email
        assert schema.name == user_output_dto.name
        assert schema.cpf_cnpj == user_output_dto.cpf_cnpj
        assert schema.phone == user_output_dto.phone
        assert schema.is_active == user_output_dto.is_active
        assert schema.role == user_output_dto.role
        assert schema.created_at == user_output_dto.created_at
        assert schema.updated_at == user_output_dto.updated_at

    def test_user_schema_creation(self, sample_date):
        """Testa criação direta de schema de usuário"""
        # Arrange
        data = {
            "id": "123e4567-e89b-12d3-a456-426614174000",
            "email": "usuario@teste.com",
            "name": "Usuário de Teste",
            "cpf_cnpj": "529.982.247-25",
            "phone": "11999999999",
            "is_active": True,
            "role": "ADMIN",
            "created_at": sample_date,
            "updated_at": sample_date,
        }

        # Act
        schema = UserSchema(**data)

        # Assert
        assert schema.id == data["id"]
        assert schema.email == data["email"]
        assert schema.name == data["name"]
        assert schema.cpf_cnpj == data["cpf_cnpj"]
        assert schema.phone == data["phone"]
        assert schema.is_active == data["is_active"]
        assert schema.role == data["role"]
        assert schema.created_at == data["created_at"]
        assert schema.updated_at == data["updated_at"]

    def test_user_schema_partial_data(self):
        """Testa criação de schema de usuário com dados parciais"""
        # Arrange
        data = {
            "id": "123e4567-e89b-12d3-a456-426614174000",
            "email": "usuario@teste.com",
            "name": "Usuário de Teste",
            "is_active": True,
            "role": "ADMIN",
        }

        # Act
        schema = UserSchema(**data)

        # Assert
        assert schema.id == data["id"]
        assert schema.email == data["email"]
        assert schema.name == data["name"]
        assert schema.cpf_cnpj is None
        assert schema.phone is None
        assert schema.is_active == data["is_active"]
        assert schema.role == data["role"]
        assert schema.created_at is None
        assert schema.updated_at is None

    def test_user_token_schema(self):
        """Testa criação de schema de token"""
        # Arrange
        data = {
            "access_token": "jwt_token_example",
        }

        # Act
        schema = UserTokenSchema(**data)

        # Assert
        assert schema.access_token == data["access_token"]
        assert schema.token_type == "Bearer"  # Valor padrão

    def test_user_authenticate_schema_from_dto(self, user_auth_output_dto):
        """Testa conversão de DTO para schema de autenticação"""
        # Act
        schema = UserAuthenticateSchema.from_dto(user_auth_output_dto)

        # Assert
        assert schema.user.id == user_auth_output_dto.user.id
        assert schema.user.email == user_auth_output_dto.user.email
        assert schema.user.name == user_auth_output_dto.user.name
        assert schema.user.cpf_cnpj == user_auth_output_dto.user.cpf_cnpj
        assert schema.user.phone == user_auth_output_dto.user.phone
        assert schema.user.is_active == user_auth_output_dto.user.is_active
        assert schema.user.role == user_auth_output_dto.user.role
        assert schema.user.created_at == user_auth_output_dto.user.created_at
        assert schema.user.updated_at == user_auth_output_dto.user.updated_at
        assert schema.token.access_token == user_auth_output_dto.token.access_token
        assert schema.token.token_type == "Bearer"

    def test_user_authenticate_schema_direct_creation(self, sample_date):
        """Testa criação direta de schema de autenticação"""
        # Arrange
        user_data = {
            "id": "123e4567-e89b-12d3-a456-426614174000",
            "email": "usuario@teste.com",
            "name": "Usuário de Teste",
            "cpf_cnpj": "529.982.247-25",
            "phone": "11999999999",
            "is_active": True,
            "role": "ADMIN",
            "created_at": sample_date,
            "updated_at": sample_date,
        }
        token_data = {
            "access_token": "jwt_token_example",
        }

        # Act
        schema = UserAuthenticateSchema(
            user=UserSchema(**user_data),
            token=UserTokenSchema(**token_data),
        )

        # Assert
        assert schema.user.id == user_data["id"]
        assert schema.user.email == user_data["email"]
        assert schema.user.name == user_data["name"]
        assert schema.user.cpf_cnpj == user_data["cpf_cnpj"]
        assert schema.user.phone == user_data["phone"]
        assert schema.user.is_active == user_data["is_active"]
        assert schema.user.role == user_data["role"]
        assert schema.user.created_at == user_data["created_at"]
        assert schema.user.updated_at == user_data["updated_at"]
        assert schema.token.access_token == token_data["access_token"]
        assert schema.token.token_type == "Bearer"
