import pytest
from pydantic import ValidationError

from app.application.users.dto import UserCreateInput, UserUpdateInput
from app.presentation.users.api.schemas.user_request import (
    UserCreateSchema,
    UserLoginSchema,
    UserUpdateSchema,
    validate_cpf,
    validate_phone,
)


class TestUserRequestSchemas:
    def test_validate_cpf_valid_format(self):
        """Testa validação de CPF em formato válido"""
        # Arrange
        cpf_values = ["123.456.789-00", "12345678900", "123.456.789.00", "12.345.678/0001-00"]

        # Act & Assert
        for cpf in cpf_values:
            result = validate_cpf(cpf)
            assert result is not None
            assert result.isdigit()
            assert "." not in result
            assert "-" not in result
            assert "/" not in result

    def test_validate_cpf_invalid_format(self):
        """Testa validação de CPF em formato inválido"""
        # Arrange
        invalid_cpf = "123.456.ABC-00"

        # Act & Assert
        with pytest.raises(ValueError, match="Cpf/Cnpj must contain only numbers and formatting characters"):
            validate_cpf(invalid_cpf)

    def test_validate_cpf_none(self):
        """Testa validação de CPF com valor None"""
        # Act
        result = validate_cpf(None)

        # Assert
        assert result is None

    def test_validate_phone_valid_format(self):
        """Testa validação de telefone em formato válido"""
        # Arrange
        phone_values = ["(11) 98765-4321", "11987654321", "(11)98765-4321"]

        # Act & Assert
        for phone in phone_values:
            result = validate_phone(phone)
            assert result is not None
            assert result.isdigit()
            assert "(" not in result
            assert ")" not in result
            assert "-" not in result
            assert " " not in result

    def test_validate_phone_invalid_format(self):
        """Testa validação de telefone em formato inválido"""
        # Arrange
        invalid_phone = "(11) 9876A-4321"

        # Act & Assert
        with pytest.raises(ValueError, match="Phone must contain only numbers and formatting characters"):
            validate_phone(invalid_phone)

    def test_validate_phone_none(self):
        """Testa validação de telefone com valor None"""
        # Act
        result = validate_phone(None)

        # Assert
        assert result is None

    def test_user_create_schema_valid(self):
        """Testa criação de schema de usuário com dados válidos"""
        # Arrange
        data = {
            "email": "teste@exemplo.com",
            "password": "senha123",
            "name": "Usuário Teste",
            "cpf_cnpj": "123.456.789-00",
            "phone": "(11) 98765-4321",
        }

        # Act
        schema = UserCreateSchema(**data)

        # Assert
        assert schema.email == data["email"]
        assert schema.password == data["password"]
        assert schema.name == data["name"]
        assert schema.cpf_cnpj == "12345678900"  # CPF sem formatação
        assert schema.phone == "11987654321"  # Telefone sem formatação

    def test_user_create_schema_invalid_cpf(self):
        """Testa criação de schema de usuário com CPF inválido"""
        # Arrange
        data = {
            "email": "teste@exemplo.com",
            "password": "senha123",
            "name": "Usuário Teste",
            "cpf_cnpj": "123.456.ABC-00",  # CPF inválido
            "phone": "(11) 98765-4321",
        }

        # Act & Assert
        with pytest.raises(ValidationError):
            UserCreateSchema(**data)

    def test_user_create_schema_invalid_phone(self):
        """Testa criação de schema de usuário com telefone inválido"""
        # Arrange
        data = {
            "email": "teste@exemplo.com",
            "password": "senha123",
            "name": "Usuário Teste",
            "cpf_cnpj": "123.456.789-00",
            "phone": "(11) 9876A-4321",  # Telefone inválido
        }

        # Act & Assert
        with pytest.raises(ValidationError):
            UserCreateSchema(**data)

    def test_user_create_schema_to_dto(self):
        """Testa conversão de schema para DTO"""
        # Arrange
        data = {
            "email": "teste@exemplo.com",
            "password": "senha123",
            "name": "Usuário Teste",
            "cpf_cnpj": "123.456.789-00",
            "phone": "(11) 98765-4321",
        }
        schema = UserCreateSchema(**data)

        # Act
        dto = schema.to_dto()

        # Assert
        assert isinstance(dto, UserCreateInput)
        assert dto.email == data["email"]
        assert dto.password == data["password"]
        assert dto.name == data["name"]
        assert dto.cpf_cnpj == "12345678900"  # CPF sem formatação
        assert dto.phone == "11987654321"  # Telefone sem formatação

    def test_user_login_schema(self):
        """Testa schema de login de usuário"""
        # Arrange
        data = {
            "email": "teste@exemplo.com",
            "password": "senha123",
        }

        # Act
        schema = UserLoginSchema(**data)

        # Assert
        assert schema.email == data["email"]
        assert schema.password == data["password"]

    def test_user_update_schema_all_fields(self):
        """Testa schema de atualização de usuário com todos os campos"""
        # Arrange
        data = {
            "name": "Novo Nome",
            "phone": "(11) 99999-8888",
            "password": "nova_senha",
        }

        # Act
        schema = UserUpdateSchema(**data)

        # Assert
        assert schema.name == data["name"]
        assert schema.phone == "11999998888"  # Telefone sem formatação
        assert schema.password == data["password"]

    def test_user_update_schema_partial_fields(self):
        """Testa schema de atualização de usuário com campos parciais"""
        # Arrange
        data = {
            "name": "Novo Nome",
        }

        # Act
        schema = UserUpdateSchema(**data)

        # Assert
        assert schema.name == data["name"]
        assert schema.phone is None
        assert schema.password is None

    def test_user_update_schema_to_dto(self):
        """Testa conversão de schema de atualização para DTO"""
        # Arrange
        data = {
            "name": "Novo Nome",
            "phone": "(11) 99999-8888",
            "password": "nova_senha",
        }
        schema = UserUpdateSchema(**data)

        # Act
        dto = schema.to_dto()

        # Assert
        assert isinstance(dto, UserUpdateInput)
        assert dto.name == data["name"]
        assert dto.phone == "11999998888"  # Telefone sem formatação
        assert dto.password == data["password"]
