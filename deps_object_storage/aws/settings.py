from pydantic import Field
from pydantic_settings import BaseSettings

__all__ = ["Settings"]


class Settings(BaseSettings):
    aws_access_key_id: str = Field("", validation_alias="AWS_ACCESS_KEY_ID")
    aws_secret_access_key: str = Field("", validation_alias="AWS_SECRET_ACCESS_KEY")
    s3_endpoint_url: str = Field(None, validation_alias="S3_ENDPOINT_URL")
    s3_bucket_name: str = Field("", validation_alias="S3_BUCKET_NAME")

    @property
    def resource_params(self) -> dict[str, str]:
        resource_params = {"endpoint_url": self.s3_endpoint_url}

        if self.aws_access_key_id:
            resource_params["aws_access_key_id"] = self.aws_access_key_id
        if self.aws_secret_access_key:
            resource_params["aws_secret_access_key"] = self.aws_secret_access_key

        return resource_params
