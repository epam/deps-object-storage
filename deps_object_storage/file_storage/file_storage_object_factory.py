from typing import Literal

from ..async_object_storage import AsyncObjectStorage
from ..object_storage import ObjectStorage
from .async_file_storage_object_storage import AsyncFileStorageObjectStorage
from .file_storage_object_storage import FileStorageObjectStorage
from .settings import Settings

__all__ = ["make_file_storage_object_storage"]


def make_file_storage_object_storage(mode: Literal["sync", "async"]) -> ObjectStorage | AsyncObjectStorage:
    settings = Settings()
    if mode == "sync":
        return FileStorageObjectStorage(base_url=settings.file_storage_url)
    elif mode == "async":
        return AsyncFileStorageObjectStorage(base_url=settings.file_storage_url)
