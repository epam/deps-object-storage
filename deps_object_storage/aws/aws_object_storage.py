from typing import Iterable

import boto3
from botocore.exceptions import ClientError

from ..exceptions import FileAlreadyExists, FileNotFound
from ..object_storage import ObjectStorage
from .settings import Settings

__all__ = ["S3"]


class S3(ObjectStorage):
    def __init__(self) -> None:
        self._settings = Settings()

        self._s3_resource = boto3.resource("s3", **self._settings.resource_params)
        self._bucket = self._settings.s3_bucket_name

    def upload(
        self,
        path: str,
        content: bytes,
        replace_if_exists: bool,
    ) -> str:
        if not replace_if_exists and self._exists(path):
            raise FileAlreadyExists(path)

        s3_object = self._s3_resource.Object(self._bucket, path)
        s3_object.put(Body=content)

        return path

    def download(self, path: str) -> bytes:
        try:
            file_obj = self._s3_resource.Object(self._bucket, path)
            content = file_obj.get()["Body"].read()
        except ClientError as e:
            if e.response["Error"]["Code"] == "404":
                raise FileNotFound(path)

        return content

    def delete(self, path: str) -> None:
        try:
            bucket = self._s3_resource.Bucket(self._bucket)
            bucket.objects.filter(Prefix=path).delete()
        except ClientError as e:
            if e.response["Error"]["Code"] == "404":
                raise FileNotFound(path)

    def _exists(self, path: str) -> bool:
        try:
            self._s3_resource.Object(self._bucket, path).load()
        except ClientError as e:
            if e.response["Error"]["Code"] == "404":
                return False
        return True
