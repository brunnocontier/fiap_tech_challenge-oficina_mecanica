import pytest

from app.domain.users.entities.user_entities import UserEntity
from app.infrastructure.users.repositories.user_repository_impl import SqlAlchemyUserRepository


class TestSqlAlchemyUserRepository:
    @pytest.fixture
    def repository(self, mock_session):
        """Cria uma instância do repositório para testes"""
        return SqlAlchemyUserRepository(session=mock_session)

    def test_create_user(self, repository, valid_user_entity):
        """Testa o método de criação de usuário no repositório"""
        # Act
        repository.create(valid_user_entity)

        user_db = repository.read_by_id(valid_user_entity.id)

        assert user_db is not None
        assert user_db.id == valid_user_entity.id

    def test_read_all_users(self, repository, valid_list_user_entity):
        """Testa o método de leitura de todos os usuários"""
        for user in valid_list_user_entity:
            repository.create(user)

        # Act
        result = repository.read_all()

        # Assert
        assert len(result) == 2

        assert isinstance(result[0], UserEntity)
        assert isinstance(result[1], UserEntity)

        assert result[0].id == valid_list_user_entity[0].id
        assert result[1].id == valid_list_user_entity[1].id

    def test_read_by_id(self, repository, valid_user_entity):
        """Testa a busca de usuário por ID"""
        # Arrange
        repository.create(valid_user_entity)

        # Act
        result = repository.read_by_id(valid_user_entity.id)

        # Assert
        assert isinstance(result, UserEntity)
        assert result.id == valid_user_entity.id

    def test_read_by_id_not_found(self, repository):
        """Testa a busca de usuário por ID quando não encontra"""
        # Arrange
        user_id = "non-existent-id"

        # Act
        result = repository.read_by_id(user_id)

        # Assert
        assert result is None

    def test_read_by_cpf_cnpj(self, repository, valid_user_entity):
        """Testa a busca de usuário por CPF/CNPJ"""
        # Arrange
        repository.create(valid_user_entity)

        # Act
        result = repository.read_by_cpf_cnpj(valid_user_entity.cpf_cnpj.value)

        # Assert
        assert result is not None
        assert isinstance(result, UserEntity)
        assert str(result.cpf_cnpj) == str(valid_user_entity.cpf_cnpj)
        assert result.cpf_cnpj.value == valid_user_entity.cpf_cnpj.value

    def test_read_by_cpf_cnpj_not_found(self, repository):
        """Testa a busca de usuário por CPF/CNPJ quando não encontra"""
        # Arrange
        cpf_cnpj = "non-existent-cpf-cnpj"

        # Act
        result = repository.read_by_cpf_cnpj(cpf_cnpj)

        # Assert
        assert result is None

    def test_read_by_email(self, repository, mock_user_model, valid_user_entity):
        """Testa a busca de usuário por email"""
        # Arrange
        repository.create(valid_user_entity)

        # Act
        result = repository.read_by_email(valid_user_entity.email)

        # Assert
        assert isinstance(result, UserEntity)
        assert result.email == valid_user_entity.email

    def test_read_by_email_not_found(
        self,
        repository,
    ):
        """Testa a busca de usuário por email quando não encontra"""
        # Arrange
        email = "nao-existe@teste.com"

        # Act
        result = repository.read_by_email(email)

        # Assert
        assert result is None

    def test_update_name_user(self, repository, valid_user_entity):
        """Testa a atualização de usuário"""
        # Arrange
        repository.create(valid_user_entity)

        new_name = "Nome Atualizado"

        entity_updated = valid_user_entity
        entity_updated.name = new_name

        # Act
        repository.update(entity_updated)
        updated_user = repository.read_by_id(valid_user_entity.id)

        # Assert
        assert updated_user.name == new_name

    def test_update_phone_user(self, repository, valid_user_entity):
        """Testa a atualização de usuário"""
        # Arrange
        repository.create(valid_user_entity)

        new_phone = "123456789"

        entity_updated = valid_user_entity
        entity_updated.phone = new_phone

        # Act
        repository.update(entity_updated)
        updated_user = repository.read_by_id(valid_user_entity.id)

        # Assert
        assert updated_user.phone == new_phone

        entity_updated.name = "Nome Atualizado"

        # Act
        repository.update(entity_updated)
        updated_user = repository.read_by_id(valid_user_entity.id)

        # Assert
        assert updated_user.name == "Nome Atualizado"

    def test_update_user_not_found(self, repository, valid_user_entity):
        """Testa a atualização de usuário quando o usuário não existe"""
        # Arrange
        valid_user_entity.id = "non-existent-id"
        # Act
        repository.update(valid_user_entity)

        # Assert
        assert True  # Apenas verifica se não lança exceção

    def test_delete_user(self, repository, valid_user_entity):
        """Testa a exclusão de usuário"""
        # Arrange
        repository.create(valid_user_entity)
        user_id = valid_user_entity.id

        # Act
        repository.delete(user_id)
        mock_model = repository.read_by_id(user_id)

        # Assert
        assert mock_model is None

    def test_delete_user_not_found(self, repository):
        """Testa a exclusão de usuário quando o usuário não existe"""
        # Arrang
        user_id = "non-existent-id"

        # Act
        repository.delete(user_id)

        # Assert
        assert True  # Apenas verifica se não lança exceção
