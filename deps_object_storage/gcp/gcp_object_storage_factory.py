from typing import Literal

from ..async_object_storage import AsyncObjectStorage
from ..object_storage import ObjectStorage
from .async_gcp_object_storage import AsyncCloudStorage
from .gcp_object_storage import CloudStorage

__all__ = ["make_gcp_object_storage"]


def make_gcp_object_storage(mode: Literal["sync", "async"]) -> ObjectStorage | AsyncObjectStorage:
    if mode == "sync":
        return CloudStorage()
    elif mode == "async":
        return AsyncCloudStorage()
