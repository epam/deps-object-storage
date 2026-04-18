from typing import Literal

from ..async_object_storage import AsyncObjectStorage
from ..object_storage import ObjectStorage
from .async_azure_object_storage import AsyncStorageService
from .azure_object_storage import StorageContainer

__all__ = ["make_azure_object_storage"]


def make_azure_object_storage(mode: Literal["sync", "async"]) -> ObjectStorage | AsyncObjectStorage:
    if mode == "sync":
        return StorageContainer()
    elif mode == "async":
        return AsyncStorageService()
