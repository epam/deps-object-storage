import json
import posixpath
from typing import Type

import aiohttp

from deps_object_storage.async_object_storage import AsyncObjectStorage
from deps_object_storage.exceptions import (
    FileAlreadyExists,
    FileNotFound,
    ObjectStorageException,
)
from deps_object_storage.extras.rest_client.async_rest_client import (
    AbstractRestClient,
    Methods,
)


class AsyncFileStorageObjectStorage(AbstractRestClient, AsyncObjectStorage):
    _FILE_INTERNAL_ENDPOINT_PATH = "/api-internal/storage/file"
    _HTTP_STATUS_EXCEPTION_TYPE_MAPPING: dict[int, Type[ObjectStorageException]] = {
        404: FileNotFound,
        409: FileAlreadyExists,
    }

    async def upload(self, path: str, content: bytes, replace_if_exists: bool) -> str:
        folder, filename = posixpath.split(path)
        if not filename:
            raise ObjectStorageException(f"Path must include filename, got only folder: {path}")

        url = f"{self._FILE_INTERNAL_ENDPOINT_PATH}"
        if folder:
            url = f"{url}/{folder}"

        form = aiohttp.FormData()
        form.add_field("replaceIfExists", str(replace_if_exists).lower())
        form.add_field("storage", "FILE_STORAGE")
        form.add_field(
            "file",
            content,
            filename=filename,
            content_type="application/octet-stream",
        )

        response = await self.request(method=Methods.POST, url=url, data=form())
        self._check_response(response["status_code"], path=path)
        response_body = json.loads(response["content"].decode())

        return response_body["path"]

    async def download(self, path: str) -> bytes:
        url = f"{self._FILE_INTERNAL_ENDPOINT_PATH}/{path}"

        response = await self.request(method=Methods.GET, url=url, params={"storage": "FILE_STORAGE"})
        self._check_response(response["status_code"], path=path)

        return response["content"]

    async def delete(self, path: str) -> None:
        url = f"{self._FILE_INTERNAL_ENDPOINT_PATH}/{path}"

        response = await self.request(method=Methods.DELETE, url=url, json={"storage": "FILE_STORAGE"})
        self._check_response(response["status_code"], path=path)

    @classmethod
    def _check_response(cls, status_code: int, path: str) -> None:
        if (exception_type := cls._HTTP_STATUS_EXCEPTION_TYPE_MAPPING.get(status_code)) is not None:
            raise exception_type(path)

        if status_code >= 400:
            raise ObjectStorageException(f"{status_code} HTTP code")
