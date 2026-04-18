from typing import Literal

from ..async_object_storage import AsyncObjectStorage
from ..object_storage import ObjectStorage
from .aws_object_storage import S3

__all__ = ["make_aws_object_storage"]


def make_aws_object_storage(mode: Literal["sync", "async"]) -> ObjectStorage | AsyncObjectStorage:
    if mode == "sync":
        return S3()
    elif mode == "async":
        raise NotImplementedError("Async AWS object storage is not implemented")
