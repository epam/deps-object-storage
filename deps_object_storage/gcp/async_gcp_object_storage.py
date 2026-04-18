import json

import asyncer
from google.cloud import storage
from google.oauth2 import service_account

from ..async_object_storage import AsyncObjectStorage
from ..exceptions import FileAlreadyExists, FileNotFound, StorageNotFound
from .settings import Settings

__all__ = ["AsyncCloudStorage"]


class AsyncCloudStorage(AsyncObjectStorage):
    def __init__(self) -> None:
        self._settings = Settings()

        json_auth_key = json.loads(self._settings.auth_key)

        credentials = service_account.Credentials.from_service_account_info(json_auth_key)
        project_id = json_auth_key.get("project_id")

        self.bucket = storage.Client(
            project=project_id,
            credentials=credentials,
        ).bucket(self._settings.bucket_name)

        if not self.bucket.exists():
            raise StorageNotFound(self._settings.bucket_name)

    async def upload(self, path: str, content: bytes, replace_if_exists: bool) -> str:
        blob = self.bucket.blob(path)

        if await asyncer.asyncify(blob.exists)() and not replace_if_exists:
            raise FileAlreadyExists(path)

        await asyncer.asyncify(blob.upload_from_string)(content)

        return path

    async def download(self, path: str) -> bytes:
        blob = await self._get_existing_blob(path)
        content = await asyncer.asyncify(blob.download_as_bytes)()

        return content

    async def delete(self, path: str) -> None:
        blob = await self._get_existing_blob(path)
        await asyncer.asyncify(blob.delete)()

    async def _get_existing_blob(self, path: str) -> storage.Blob:
        blob = await asyncer.asyncify(self.bucket.get_blob)(path)

        if blob is None:
            raise FileNotFound(path)

        return blob
