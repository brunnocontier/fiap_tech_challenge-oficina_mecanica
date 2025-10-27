import re
from dataclasses import dataclass


@dataclass(frozen=True)
class Placa:
    """
    Value Object para placa de veículo.
    
    Aceita dois formatos:
    - Padrão antigo: ABC-1234
    - Padrão Mercosul: ABC1D23
    """

    value: str

    def __post_init__(self):
        """Valida e normaliza o formato da placa após inicialização"""
        if not isinstance(self.value, str):
            raise ValueError("Formato de placa inválido")

        # Normalizar: remover espaços e converter para maiúsculas
        normalized_value = self.value.strip().upper()

        # Validar formato usando regex
        # Padrão antigo: 3 letras + hífen + 4 números (ABC-1234)
        # Padrão Mercosul: 3 letras + 1 número + 1 letra + 2 números (ABC1D23)
        pattern_antiga = r"^[A-Z]{3}-\d{4}$"
        pattern_mercosul = r"^[A-Z]{3}\d[A-Z]\d{2}$"

        if not (re.match(pattern_antiga, normalized_value) or re.match(pattern_mercosul, normalized_value)):
            raise ValueError(f"Formato de placa inválido: {self.value}")

        # Como o dataclass é frozen, precisamos usar object.__setattr__
        object.__setattr__(self, "value", normalized_value)

    def __str__(self) -> str:
        return self.value

    def __repr__(self) -> str:
        return f"Placa(value='{self.value}')"

    def __eq__(self, other) -> bool:
        """Compara duas placas pelo valor normalizado"""
        if not isinstance(other, Placa):
            return False
        return self.value == other.value

    def __hash__(self) -> int:
        """Permite usar Placa como chave em dicionários e sets"""
        return hash(self.value)
