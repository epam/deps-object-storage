from azure.core.exceptions import ResourceExistsError, ResourceNotFoundError
from azure.storage.blob import ContainerClient

from ..exceptions import FileAlreadyExists, FileNotFound, StorageNotFound
from ..object_storage import ObjectStorage
from .settings import Settings

__all__ = ["StorageContainer"]


class StorageContainer(ObjectStorage):
    def __init__(self) -> None:
        self._settings = Settings()

        self._container_client = ContainerClient.from_connection_string(
            conn_str=self._settings.connection_string,
            container_name=self._settings.container_name,
        )
        if not self._container_client.exists():
            raise StorageNotFound(self._settings.container_name)

    def upload(
        self,
        path: str,
        content: bytes,
        replace_if_exists: bool,
    ) -> str:
        try:
            blob_client = self._container_client.get_blob_client(path)
            blob_client.upload_blob(content, overwrite=replace_if_exists)
        except ResourceExistsError:
            raise FileAlreadyExists(path)

        return path

    def download(self, path: str) -> bytes:
        try:
            blob_client = self._container_client.get_blob_client(path)
            content = blob_client.download_blob().readall()
        except ResourceNotFoundError:
            raise FileNotFound(path)
        else:
            return content

    def delete(self, path: str) -> None:
        blob_client = self._container_client.get_blob_client(path)
        try:
            blob_client.delete_blob()
        except ResourceNotFoundError:
            raise FileNotFound(path)
