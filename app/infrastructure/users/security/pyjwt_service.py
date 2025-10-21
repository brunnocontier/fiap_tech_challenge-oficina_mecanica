import json
from datetime import datetime, timedelta, timezone

import jwt

from app.core.config import Settings
from app.domain.users.entities.user_entities import UserEntity
from app.domain.users.services.jwt_service import JWTService

SECRET = Settings().JWT_SECRET_KEY  # type: ignore
ALGORITHM = Settings().JWT_ALGORITHM  # type: ignore


class PyJWTService(JWTService):
    def encode(self, payload: UserEntity, expiration: int) -> str:
        exp = datetime.now(tz=timezone.utc) + timedelta(minutes=int(expiration))

        datetime_exp = {"sub": json.dumps(payload.to_dict()), "exp": exp}

        return jwt.encode(datetime_exp, key=SECRET, algorithm=ALGORITHM)

    def decode(self, token: str) -> UserEntity:
        decoded_token = jwt.decode(token, key=SECRET, algorithms=[ALGORITHM])

        return UserEntity(**json.loads(decoded_token["sub"]))
