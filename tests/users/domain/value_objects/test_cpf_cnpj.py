import dataclasses

import pytest

from app.domain.users.exceptions.exceptions import InvalidCpfCnpjError
from app.domain.users.value_objects.cpf_cnpj import CpfCnpj


class TestCpfCnpj:
    def test_create_valid_cpf(self):
        """Testa a criação de um objeto CpfCnpj com um CPF válido"""
        # CPF válido (gerado para testes)
        cpf = CpfCnpj(value="529.982.247-25")
        assert cpf.value == "52998224725"

    def test_create_with_normalized_cpf(self):
        """Testa a criação de um objeto CpfCnpj com um CPF sem formatação"""
        cpf = CpfCnpj(value="52998224725")
        assert cpf.value == "52998224725"

    def test_invalid_cpf(self):
        """Testa que uma exceção é lançada quando um CPF inválido é fornecido"""
        with pytest.raises(InvalidCpfCnpjError, match="CPF/CNPJ inválido:"):
            CpfCnpj(value="111.111.111-11")

    def test_create_valid_cnpj(self):
        """Testa a criação de um objeto CpfCnpj com um CNPJ válido"""
        # CNPJ válido (gerado para testes)
        cnpj = CpfCnpj(value="28.550.523/0001-20")
        assert cnpj.value == "28550523000120"

    def test_create_with_normalized_cnpj(self):
        """Testa a criação de um objeto CpfCnpj com um CNPJ sem formatação"""
        cnpj = CpfCnpj(value="28550523000120")
        assert cnpj.value == "28550523000120"

    def test_invalid_cnpj(self):
        """Testa que uma exceção é lançada quando um CNPJ inválido é fornecido"""
        with pytest.raises(InvalidCpfCnpjError, match="CPF/CNPJ inválido:"):
            CpfCnpj(value="11.111.111/0001-11")

    def test_normalize_removes_non_digits(self):
        """Testa que o método _normalize remove caracteres não numéricos"""
        # Usamos um CPF válido com caracteres extras
        cpf = CpfCnpj(value="529.982.247-25")
        normalized = cpf._normalize("abc529.982.247-25xyz")
        assert normalized == "52998224725"

    def test_string_representation_cpf(self):
        """Testa se a representação em string de um CPF está formatada corretamente"""
        cpf = CpfCnpj(value="52998224725")
        assert str(cpf) == "529.982.247-25"

    def test_string_representation_cnpj(self):
        """Testa se a representação em string de um CNPJ está formatada corretamente"""
        cnpj = CpfCnpj(value="28550523000120")
        assert str(cnpj) == "28.550.523/0001-20"

    def test_immutability(self):
        """Testa se o objeto CpfCnpj é imutável (frozen=True)"""
        cpf = CpfCnpj(value="28.550.523/0001-20")

        with pytest.raises(dataclasses.FrozenInstanceError):
            cpf.value = "87481213000160"

    def test_equality(self):
        """Testa se dois objetos CpfCnpj com o mesmo valor são considerados iguais"""
        cpf1 = CpfCnpj(value="28.550.523/0001-20")
        cpf2 = CpfCnpj(value="28.550.523/0001-20")
        cpf3 = CpfCnpj(value="87.481.213/0001-60")

        assert cpf1 == cpf2
        assert cpf1 != cpf3
