from .async_object_storage import AsyncObjectStorage
from .aws import make_aws_object_storage
from .azure import make_azure_object_storage
from .file_storage import make_file_storage_object_storage
from .gcp import make_gcp_object_storage
from .object_storage import ObjectStorage
from .settings import Settings

__all__ = ["make_object_storage"]


def make_object_storage() -> ObjectStorage | AsyncObjectStorage:
    settings = Settings()

    if settings.type == "aws":
        return make_aws_object_storage(settings.mode)
    elif settings.type == "azure":
        return make_azure_object_storage(settings.mode)
    elif settings.type == "gcp":
        return make_gcp_object_storage(settings.mode)
    elif settings.type == "file-storage":
        return make_file_storage_object_storage(settings.mode)
    else:
        raise ValueError(f"Invalid object storage type: {settings.type}")
