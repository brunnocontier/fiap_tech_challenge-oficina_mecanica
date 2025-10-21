import re
from dataclasses import dataclass

@dataclass(frozen=True)
class Placa:
    """Objeto de Valor para representar e validar a placa de um veículo."""
    value: str

    def __post_init__(self):
        """Executa validações após a inicialização do objeto."""
        if not self._is_valid(self.value):
            raise ValueError(f"Formato de placa inválido: '{self.value}'")

    @staticmethod
    def _is_valid(placa_str: str) -> bool:
        """
        Valida o formato da placa, aceitando o padrão antigo (ABC-1234)
        e o padrão Mercosul (ABC1D23).
        """
        if not isinstance(placa_str, str):
            return False

        # Normaliza a string: remove espaços e converte para maiúsculas
        placa_normalizada = placa_str.strip().upper()

        # Padrão antigo: 3 letras, hífen, 4 números
        padrao_antigo = re.compile(r"^[A-Z]{3}-\d{4}$")
        # Padrão Mercosul: 3 letras, 1 número, 1 letra, 2 números
        padrao_mercosul = re.compile(r"^[A-Z]{3}\d[A-Z]\d{2}$")

        return bool(padrao_antigo.match(placa_normalizada) or padrao_mercosul.match(placa_normalizada))

    def __str__(self) -> str:
        """Retorna a representação em string normalizada da placa."""
        return self.value.strip().upper()
