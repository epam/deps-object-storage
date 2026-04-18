from typing import Protocol

__all__ = ["AsyncObjectStorage"]


class AsyncObjectStorage(Protocol):
    async def upload(self, path: str, content: bytes, replace_if_exists: bool) -> str:
        pass

    async def download(self, path: str) -> bytes:
        pass

    async def delete(self, path: str) -> None:
        pass
