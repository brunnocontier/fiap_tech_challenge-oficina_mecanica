from dataclasses import dataclass

from app.users.domain.services.password_hasher_service import PasswordHasher


@dataclass(frozen=True)
class Password:
    hashed_value: str

    def __str__(self) -> str:
        return "*" * 10

    @classmethod
    def from_plain(cls, plain_password: str, hasher: PasswordHasher) -> "Password":
        hashed = hasher.hash(plain_password)
        return cls(hashed_value=hashed)
