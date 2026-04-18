import posixpath
from typing import Type

from requests import Response  # type: ignore

from deps_object_storage.exceptions import (
    FileAlreadyExists,
    FileNotFound,
    ObjectStorageException,
)
from deps_object_storage.extras.rest_client import BaseRESTClient
from deps_object_storage.object_storage import ObjectStorage


class FileStorageObjectStorage(BaseRESTClient, ObjectStorage):
    _FILE_INTERNAL_ENDPOINT_PATH = "/api-internal/storage/file"
    _HTTP_STATUS_EXCEPTION_TYPE_MAPPING: dict[int, Type[ObjectStorageException]] = {
        404: FileNotFound,
        409: FileAlreadyExists,
    }

    def upload(self, path: str, content: bytes, replace_if_exists: bool) -> str:
        folder, filename = posixpath.split(path)
        if not filename:
            raise ObjectStorageException(f"Path must include filename, got only folder: {path}")

        url = f"{self._base_url}{self._FILE_INTERNAL_ENDPOINT_PATH}"
        if folder:
            url = f"{url}/{folder}"

        data = {"replaceIfExists": replace_if_exists, "storage": "FILE_STORAGE"}
        files = {"file": (filename, content, "application/octet-stream")}

        response = self._session.post(url=url, data=data, files=files)
        self._check_response(response, path=path)

        return response.json()["path"]

    def download(self, path: str) -> bytes:
        url = f"{self._base_url}{self._FILE_INTERNAL_ENDPOINT_PATH}/{path}"

        response = self._session.get(url=url, params={"storage": "FILE_STORAGE"})
        self._check_response(response, path=path)

        return response.content

    def delete(self, path: str) -> None:
        url = f"{self._base_url}{self._FILE_INTERNAL_ENDPOINT_PATH}/{path}"

        response = self._session.delete(url=url, json={"storage": "FILE_STORAGE"})
        self._check_response(response, path=path)

    @classmethod
    def _check_response(cls, response: Response, path: str) -> None:
        if (exception_type := cls._HTTP_STATUS_EXCEPTION_TYPE_MAPPING.get(response.status_code)) is not None:
            raise exception_type(path)

        if not response.ok:
            raise ObjectStorageException(response.content)
