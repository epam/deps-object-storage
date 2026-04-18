from typing import Literal

from pydantic import Field
from pydantic_settings import BaseSettings

__all__ = ["Settings"]


class Settings(BaseSettings):
    mode: Literal["async", "sync"] = Field(None, validation_alias="OBJECT_STORAGE_MODE")
    type: Literal["aws", "azure", "gcp", "file-storage"] = Field(None, validation_alias="OBJECT_STORAGE_TYPE")
