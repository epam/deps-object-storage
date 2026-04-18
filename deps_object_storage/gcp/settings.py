from pydantic import Field
from pydantic_settings import BaseSettings

__all__ = ["Settings"]


class Settings(BaseSettings):
    bucket_name: str = Field(None, validation_alias="GCP_BLOB_STORAGE_BUCKET_NAME")
    auth_key: str = Field(None, validation_alias="GCP_BLOB_STORAGE_AUTH_KEY")
