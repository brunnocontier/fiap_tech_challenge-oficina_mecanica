from dataclasses import dataclass
import re


@dataclass(frozen=True)
class CodigoProduto:
    value: str

    def __post_init__(self):
        if not self.value or len(self.value.strip()) == 0:
            raise ValueError("Código do produto não pode ser vazio")
        
        if len(self.value) > 50:
            raise ValueError("Código do produto deve ter no máximo 50 caracteres")
        
        # Validação de formato (alfanumérico, hífens e underscores)
        if not re.match(r'^[A-Za-z0-9_-]+$', self.value):
            raise ValueError("Código do produto deve conter apenas letras, números, hífens e underscores")

    def __str__(self) -> str:
        return self.value