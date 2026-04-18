from typing import Protocol

__all__ = ["ObjectStorage"]


class ObjectStorage(Protocol):
    def upload(self, path: str, content: bytes, replace_if_exists: bool) -> str:
        pass

    def download(self, path: str) -> bytes:
        pass

    def delete(self, path: str) -> None:
        pass
