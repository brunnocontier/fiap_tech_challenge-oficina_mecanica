import pytest

from app.domain.veiculos.value_objects.placa import Placa


class TestPlaca:
    def test_create_valid_placa_antiga(self):
        """Testa criação de placa padrão antigo (ABC-1234)"""
        placa = Placa("ABC-1234")
        assert str(placa) == "ABC-1234"

    def test_create_valid_placa_mercosul(self):
        """Testa criação de placa padrão Mercosul (ABC1D23)"""
        placa = Placa("ABC1D23")
        assert str(placa) == "ABC1D23"

    def test_create_placa_with_lowercase(self):
        """Testa que placa em minúsculas é normalizada para maiúsculas"""
        placa = Placa("abc-1234")
        assert str(placa) == "ABC-1234"

    def test_create_placa_with_spaces(self):
        """Testa que espaços são removidos"""
        placa = Placa("  ABC-1234  ")
        assert str(placa) == "ABC-1234"

    def test_invalid_placa_format(self):
        """Testa que placa inválida lança exceção"""
        with pytest.raises(ValueError, match="Formato de placa inválido"):
            Placa("INVALID")

    def test_invalid_placa_too_short(self):
        """Testa placa muito curta"""
        with pytest.raises(ValueError, match="Formato de placa inválido"):
            Placa("AB-123")

    def test_invalid_placa_empty(self):
        """Testa placa vazia"""
        with pytest.raises(ValueError, match="Formato de placa inválido"):
            Placa("")

    def test_invalid_placa_none(self):
        """Testa placa None"""
        with pytest.raises(ValueError, match="Formato de placa inválido"):
            Placa(None)

    def test_placa_immutability(self):
        """Testa se a placa é imutável (dataclass frozen)"""
        placa = Placa("ABC-1234")
        
        # Tentar modificar o valor deve lançar exceção
        with pytest.raises(Exception):  # FrozenInstanceError ou AttributeError
            placa.value = "XYZ-5678"

    def test_equality(self):
        """Testa se duas placas com o mesmo valor são consideradas iguais"""
        placa1 = Placa("ABC-1234")
        placa2 = Placa("abc-1234")  # minúsculas
        placa3 = Placa("XYZ-5678")

        assert placa1 == placa2  # Normalizadas para maiúsculas
        assert placa1 != placa3

    def test_str_representation(self):
        """Testa se a representação em string da placa está correta"""
        placa = Placa("ABC-1234")
        assert str(placa) == "ABC-1234"

    def test_repr_representation(self):
        """Testa se a representação repr da placa está correta"""
        placa = Placa("ABC-1234")
        assert "ABC-1234" in repr(placa)

    def test_placa_with_special_characters(self):
        """Testa que placa com caracteres especiais inválidos lança exceção"""
        with pytest.raises(ValueError, match="Formato de placa inválido"):
            Placa("ABC@1234")

    def test_placa_with_only_numbers(self):
        """Testa que placa apenas com números é inválida"""
        with pytest.raises(ValueError, match="Formato de placa inválido"):
            Placa("1234567")

    def test_placa_with_only_letters(self):
        """Testa que placa apenas com letras é inválida"""
        with pytest.raises(ValueError, match="Formato de placa inválido"):
            Placa("ABCDEFG")