from app.infrastructure.users.mappers.user_entity_model import to_entity, to_model


class TestUserEntityModel:
    def test_to_entity_with_valid_model(self, mock_user_model):
        """Testa conversão de UserModel para UserEntity"""
        # Act
        entity = to_entity(mock_user_model)

        # Assert
        assert entity is not None
        assert entity.id == mock_user_model.id
        assert entity.email == mock_user_model.email
        assert entity.password is not None
        assert entity.password.hashed_value == mock_user_model.password
        assert entity.name == mock_user_model.name
        assert entity.cpf_cnpj is not None
        assert str(entity.cpf_cnpj) == mock_user_model.cpf_cnpj
        assert entity.phone == mock_user_model.phone
        assert entity.is_active == mock_user_model.is_active
        assert entity.created_at == mock_user_model.created_at
        assert entity.updated_at == mock_user_model.updated_at

    def test_to_entity_with_none(self):
        """Testa conversão quando o modelo é None"""
        # Act
        entity = to_entity(None)

        # Assert
        assert entity is None

    def test_to_model_from_entity(self, valid_user_entity):
        """Testa conversão de UserEntity para UserModel"""
        # Act
        model = to_model(valid_user_entity)

        # Assert
        assert model is not None
        assert model.id == valid_user_entity.id
        assert model.email == valid_user_entity.email
        assert model.password == valid_user_entity.password.hashed_value
        assert model.name == valid_user_entity.name
        assert model.cpf_cnpj == valid_user_entity.cpf_cnpj.value
        assert model.phone == valid_user_entity.phone
        assert model.is_active == valid_user_entity.is_active
        assert model.created_at == valid_user_entity.created_at
        assert model.updated_at == valid_user_entity.updated_at

    def test_to_model_with_empty_values(self, valid_user_entity):
        """Testa conversão quando entidade tem valores vazios"""
        # Arrange
        entity = valid_user_entity
        entity.password = None
        entity.cpf_cnpj = None

        # Act
        model = to_model(entity)

        # Assert
        assert model is not None
        assert model.password == ""
        assert model.cpf_cnpj == ""
