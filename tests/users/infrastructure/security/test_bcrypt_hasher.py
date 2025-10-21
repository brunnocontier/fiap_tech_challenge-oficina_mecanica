from unittest.mock import patch

import pytest

from app.infrastructure.users.security.bcrypt_hasher import BcryptPasswordHasher


class TestBcryptPasswordHasher:
    @pytest.fixture
    def hasher(self):
        """Cria uma instância do BcryptPasswordHasher para testes"""
        return BcryptPasswordHasher()

    @patch("app.infrastructure.users.security.bcrypt_hasher.hashpw")
    @patch("app.infrastructure.users.security.bcrypt_hasher.gensalt")
    def test_hash_password(self, mock_gensalt, mock_hashpw, hasher):
        """Testa o método de hash de senha"""
        # Arrange
        password = "senha123"
        mock_salt = b"salt_gerado"
        mock_gensalt.return_value = mock_salt
        mock_hashpw.return_value = b"senha_hasheada"

        # Act
        result = hasher.hash(password)

        # Assert
        mock_gensalt.assert_called_once()
        mock_hashpw.assert_called_once_with(password.encode("utf-8"), mock_salt)
        assert result == "senha_hasheada"

    @patch("app.infrastructure.users.security.bcrypt_hasher.checkpw")
    def test_verify_password_valid(self, mock_checkpw, hasher):
        """Testa a verificação de senha válida"""
        # Arrange
        plain_password = "senha123"
        hashed_password = "senha_hasheada"
        mock_checkpw.return_value = True

        # Act
        result = hasher.verify(plain_password, hashed_password)

        # Assert
        mock_checkpw.assert_called_once_with(plain_password.encode("utf-8"), hashed_password.encode("utf-8"))
        assert result is True

    @patch("app.infrastructure.users.security.bcrypt_hasher.checkpw")
    def test_verify_password_invalid(self, mock_checkpw, hasher):
        """Testa a verificação de senha inválida"""
        # Arrange
        plain_password = "senha_errada"
        hashed_password = "senha_hasheada"
        mock_checkpw.return_value = False

        # Act
        result = hasher.verify(plain_password, hashed_password)

        # Assert
        mock_checkpw.assert_called_once_with(plain_password.encode("utf-8"), hashed_password.encode("utf-8"))
        assert result is False
