import json
from datetime import datetime, timedelta, timezone
from unittest.mock import MagicMock, patch

import pytest

from app.domain.users.entities.user_entities import UserEntity
from app.infrastructure.users.security.pyjwt_service import ALGORITHM, SECRET


class TestPyJWTService:
    @patch("app.infrastructure.users.security.pyjwt_service.jwt.encode")
    def test_encode_jwt(self, mock_encode, jwt_service, valid_user_entity):
        """Testa a codificação de um token JWT"""
        # Arrange
        expiration = 30
        mock_encode.return_value = "mocked_token"

        # Act
        result = jwt_service.encode(valid_user_entity, expiration)

        # Assert
        mock_encode.assert_called_once()
        # Verificar se o payload contém os dados corretos
        args, kwargs = mock_encode.call_args
        payload = args[0]
        assert "sub" in payload
        assert json.loads(payload["sub"])["id"] == valid_user_entity.id
        assert json.loads(payload["sub"])["email"] == valid_user_entity.email
        assert "exp" in payload
        # Verificar se os parâmetros de chave e algoritmo estão corretos
        assert kwargs["key"] == SECRET
        assert kwargs["algorithm"] == ALGORITHM
        assert result == "mocked_token"

    @patch("app.infrastructure.users.security.pyjwt_service.jwt.decode")
    def test_decode_jwt(self, mock_decode, jwt_service):
        """Testa a decodificação de um token JWT"""
        # Arrange
        token = "valid_token"
        user_dict = {
            "id": "123e4567-e89b-12d3-a456-426614174000",
            "email": "usuario@teste.com",
            "name": "Usuário de Teste",
            "is_active": True,
            "created_at": "2025-10-17T14:30:00",
            "updated_at": "2025-10-17T14:30:00",
        }

        mock_decoded = {"sub": json.dumps(user_dict)}
        mock_decode.return_value = mock_decoded

        # Act
        result = jwt_service.decode(token)

        # Assert
        mock_decode.assert_called_once_with(token, key=SECRET, algorithms=[ALGORITHM])
        assert isinstance(result, UserEntity)
        assert result.id == user_dict["id"]
        assert result.email == user_dict["email"]
        assert result.name == user_dict["name"]
        assert result.is_active == user_dict["is_active"]

    @patch("app.infrastructure.users.security.pyjwt_service.datetime")
    @patch("app.infrastructure.users.security.pyjwt_service.jwt.encode")
    def test_jwt_expiration(self, mock_encode, mock_datetime, jwt_service, valid_user_entity):
        """Testa se a expiração do token JWT é calculada corretamente"""
        # Arrange
        expiration = 30
        now = datetime.now(tz=timezone.utc)

        mock_datetime.now.return_value = now
        expected_exp = now + timedelta(minutes=expiration)

        # Act
        jwt_service.encode(valid_user_entity, expiration)

        # Assert
        args, _ = mock_encode.call_args
        payload = args[0]
        assert payload["exp"] == expected_exp
