from pydantic import Field
from pydantic_settings import BaseSettings

__all__ = ["Settings"]


class Settings(BaseSettings):
    connection_string: str = Field("", validation_alias="AZURE_CONNECTION_STRING")
    container_name: str = Field("", validation_alias="AZURE_CONTAINER_NAME")
