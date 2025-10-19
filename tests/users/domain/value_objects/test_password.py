import dataclasses
from unittest.mock import Mock

import pytest

from app.domain.users.services.password_hasher_service import PasswordHasher
from app.domain.users.value_objects.password import Password


class TestPassword:
    def test_create_password_object(self):
        """Testa a criação de um objeto Password com valor hash predefinido"""
        # Arrange & Act
        password = Password(hashed_value="senha_hashed_123")

        # Assert
        assert password.hashed_value == "senha_hashed_123"

    def test_string_representation(self):
        """Testa se a representação em string esconde o valor real"""
        # Arrange
        password = Password(hashed_value="senha_secreta")

        # Act & Assert
        assert str(password) == "**********"
        assert len(str(password)) == 10
        assert str(password) != password.hashed_value

    def test_from_plain_method(self):
        """Testa o método de classe que cria um Password a partir de uma senha em texto plano"""
        # Arrange
        mock_hasher = Mock(spec=PasswordHasher)
        mock_hasher.hash.return_value = "hashed_value_123"
        plain_password = "senha123"

        # Act
        password = Password.from_plain(plain_password, mock_hasher)

        # Assert
        assert isinstance(password, Password)
        assert password.hashed_value == "hashed_value_123"
        mock_hasher.hash.assert_called_once_with(plain_password)

    def test_immutability(self):
        """Testa se o objeto Password é imutável (frozen=True)"""
        # Arrange
        password = Password(hashed_value="senha_hashed")

        # Act & Assert
        with pytest.raises(dataclasses.FrozenInstanceError):
            password.hashed_value = "nova_senha_hashed"

    def test_equality(self):
        """Testa se dois objetos Password com o mesmo valor hash são considerados iguais"""
        # Arrange
        password1 = Password(hashed_value="mesmo_hash")
        password2 = Password(hashed_value="mesmo_hash")
        password3 = Password(hashed_value="hash_diferente")

        # Act & Assert
        assert password1 == password2
        assert password1 != password3
