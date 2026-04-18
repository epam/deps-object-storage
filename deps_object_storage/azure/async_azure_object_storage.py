from azure.core.exceptions import ResourceExistsError, ResourceNotFoundError
from azure.storage.blob.aio import ContainerClient

from ..async_object_storage import AsyncObjectStorage
from ..exceptions import FileAlreadyExists, FileNotFound
from .settings import Settings

__all__ = ["AsyncStorageService"]


class AsyncStorageService(AsyncObjectStorage):
    def __init__(self) -> None:
        self._settings = Settings()

        self._container_client = ContainerClient.from_connection_string(
            conn_str=self._settings.connection_string,
            container_name=self._settings.container_name,
        )

    async def upload(self, path: str, content: bytes, replace_if_exists: bool) -> str:
        try:
            blob_client = self._container_client.get_blob_client(path)
            await blob_client.upload_blob(content, overwrite=replace_if_exists)
        except ResourceExistsError:
            raise FileAlreadyExists(path)
        return path

    async def download(self, path: str) -> bytes:
        try:
            blob_client = self._container_client.get_blob_client(path)
            stream = await blob_client.download_blob()
            content = await stream.readall()
        except ResourceNotFoundError:
            raise FileNotFound(path)
        else:
            return content

    async def delete(self, path: str) -> None:
        try:
            blob_client = self._container_client.get_blob_client(path)
            await blob_client.delete_blob()
        except ResourceNotFoundError:
            raise FileNotFound(path)
