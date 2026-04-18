import json

from google.cloud import storage
from google.oauth2 import service_account

from ..exceptions import FileAlreadyExists, FileNotFound, StorageNotFound
from ..object_storage import ObjectStorage
from .settings import Settings

__all__ = ["CloudStorage"]


class CloudStorage(ObjectStorage):
    def __init__(self) -> None:
        self._settings = Settings()

        json_data = json.loads(self._settings.auth_key)
        project_id = json_data.get("project_id")
        credentials = service_account.Credentials.from_service_account_info(
            json_data,
        )
        self.bucket = storage.Client(
            project=project_id,
            credentials=credentials,
        ).bucket(self._settings.bucket_name)

        if not self.bucket.exists():
            raise StorageNotFound(self._settings.bucket_name)

    def upload(
        self,
        path: str,
        content: bytes,
        replace_if_exists: bool,
    ) -> str:
        if not replace_if_exists and self._exists(path):
            raise FileAlreadyExists(path)

        blob = self.bucket.blob(path)
        blob.upload_from_string(content)
        return path

    def download(self, path: str) -> bytes:
        blob = self._get_existing_blob(path)
        content = blob.download_as_bytes()
        return content

    def delete(self, path: str) -> None:
        blob = self._get_existing_blob(path)
        blob.delete()

    def _get_existing_blob(self, path: str) -> storage.Blob:
        blob = self.bucket.blob(path)
        if not blob.exists():
            raise FileNotFound(path)
        return blob

    def _exists(self, path: str) -> bool:
        blob = self.bucket.blob(path)
        return blob.exists()
