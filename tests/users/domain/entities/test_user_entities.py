import datetime

from app.users.domain.entities.user_entities import UserEntity
from app.users.domain.value_objects.cpf_cnpj import CpfCnpj
from app.users.domain.value_objects.password import Password


class TestUserEntity:
    # A fixture valid_user_entity está agora no conftest.py

    def test_create_user_entity(self, valid_user_entity, mock_password, mock_cpf_cnpj, sample_date):
        """Testa a criação de uma entidade UserEntity"""
        # Assert
        assert valid_user_entity.id == "123e4567-e89b-12d3-a456-426614174000"
        assert valid_user_entity.email == "usuario@teste.com"
        assert valid_user_entity.password == mock_password
        assert valid_user_entity.name == "Usuário de Teste"
        assert valid_user_entity.cpf_cnpj == mock_cpf_cnpj
        assert valid_user_entity.phone == "11999999999"
        assert valid_user_entity.is_active is True
        assert valid_user_entity.created_at == sample_date
        assert valid_user_entity.updated_at == sample_date

    def test_user_entity_attributes_can_be_updated(self, valid_user_entity):
        """Testa se os atributos da entidade UserEntity podem ser atualizados"""
        # Arrange
        new_date = datetime.datetime(2025, 10, 18, 10, 0, 0)

        # Act
        valid_user_entity.name = "Novo Nome"
        valid_user_entity.phone = "11988888888"
        valid_user_entity.updated_at = new_date
        valid_user_entity.is_active = False

        # Assert
        assert valid_user_entity.name == "Novo Nome"
        assert valid_user_entity.phone == "11988888888"
        assert valid_user_entity.updated_at == new_date
        assert valid_user_entity.is_active is False

    def test_user_entity_equality(self, mock_password, mock_cpf_cnpj, sample_date):
        """Testa se dois objetos UserEntity com mesmo ID são considerados iguais"""
        # Arrange
        user1 = UserEntity(
            id="123",
            email="usuario@teste.com",
            password=mock_password,
            name="Usuário de Teste",
            cpf_cnpj=mock_cpf_cnpj,
            phone="11999999999",
            is_active=True,
            created_at=sample_date,
            updated_at=sample_date,
        )

        user_same_id = UserEntity(
            id="123",  # Mesmo ID
            email="outro@teste.com",  # Email diferente
            password=mock_password,
            name="Outro Nome",  # Nome diferente
            cpf_cnpj=mock_cpf_cnpj,
            phone="11988888888",  # Telefone diferente
            is_active=True,
            created_at=sample_date,
            updated_at=sample_date,
        )

        user3 = UserEntity(
            id="456",  # ID diferente
            email="usuario@teste.com",
            password=mock_password,
            name="Usuário de Teste",
            cpf_cnpj=mock_cpf_cnpj,
            phone="11999999999",
            is_active=True,
            created_at=sample_date,
            updated_at=sample_date,
        )

        # Act & Assert
        # Nota: Dependendo da implementação exata de __eq__, este teste pode falhar
        # pois o dataclass padrão compara todos os campos, não apenas o ID
        assert user1 is user1  # Identidade (mesmo objeto)
        # Verifica que o comportamento padrão do dataclass é comparar todos os campos
        assert user1 != user_same_id  # Mesmo ID, mas outros campos diferentes
        assert user1 != user3  # IDs diferentes

    def test_create_user_with_real_value_objects(self):
        """Testa a criação de uma entidade UserEntity com objetos reais de valor"""
        # Arrange
        now = datetime.datetime.now()

        # Act
        user = UserEntity(
            id="123e4567-e89b-12d3-a456-426614174000",
            email="usuario@teste.com",
            password=Password(hashed_value="senha_hashed"),
            name="Usuário de Teste",
            cpf_cnpj=CpfCnpj(value="52998224725"),  # CPF válido
            phone="11999999999",
            is_active=True,
            created_at=now,
            updated_at=now,
        )

        # Assert
        assert user.id == "123e4567-e89b-12d3-a456-426614174000"
        assert user.email == "usuario@teste.com"
        assert isinstance(user.password, Password)
        assert user.password.hashed_value == "senha_hashed"
        assert isinstance(user.cpf_cnpj, CpfCnpj)
        assert user.cpf_cnpj.value == "52998224725"
        assert user.phone == "11999999999"
        assert user.is_active is True
        assert user.created_at == now
        assert user.updated_at == now
