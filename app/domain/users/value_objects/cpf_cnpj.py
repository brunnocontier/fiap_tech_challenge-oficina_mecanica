from dataclasses import dataclass

import validate_docbr

from app.domain.users.exceptions.exceptions import InvalidCpfCnpjError


@dataclass(frozen=True)
class CpfCnpj:
    value: str

    def _normalize(self, value: str) -> str:
        return "".join(filter(str.isdigit, value))

    def __post_init__(self):
        normalized = self._normalize(self.value)

        validator = validate_docbr.CPF() if len(normalized) == 11 else validate_docbr.CNPJ()
        if not validator.validate(normalized):
            raise InvalidCpfCnpjError(f"CPF/CNPJ inválido: {self.value}")

        self.__dict__["value"] = normalized

    def __str__(self) -> str:
        value = self._normalize(self.value)

        return validate_docbr.CPF().mask(value) if len(value) == 11 else validate_docbr.CNPJ().mask(value)
