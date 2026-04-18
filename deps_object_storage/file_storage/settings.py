from pydantic import Field
from pydantic_settings import BaseSettings

__all__ = ["Settings"]


class Settings(BaseSettings):
    file_storage_url: str = Field(..., validation_alias="FILE_STORAGE_URL")
