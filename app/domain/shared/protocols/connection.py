from contextlib import contextmanager
from typing import Generator, Protocol, runtime_checkable


@runtime_checkable
class ConnectionProtocol(Protocol):
    @contextmanager
    def get_session(self) -> Generator: ...
