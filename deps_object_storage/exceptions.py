__all__ = ["ObjectStorageException", "StorageNotFound", "FileAlreadyExists", "FileNotFound"]


class ObjectStorageException(Exception):
    code = "object_storage_exception"


class StorageNotFound(ObjectStorageException):
    code = "storage_not_found"

    def __init__(self, storage_name: str) -> None:
        super().__init__(f"Storage {storage_name} not found")


class FileAlreadyExists(ObjectStorageException):
    code = "file_already_exists"

    def __init__(self, file_path: str) -> None:
        super().__init__(f"File {file_path} already exists")


class FileNotFound(ObjectStorageException):
    code = "file_not_found"

    def __init__(self, file_path: str) -> None:
        super().__init__(f"File {file_path} not found")
