"""SeaweedFS S3 client resource for Dagster assets."""
from __future__ import annotations

import os

from dagster import ConfigurableResource
from pydantic import Field


class SeaweedS3Resource(ConfigurableResource):
    """Connection settings for the SeaweedFS S3-compatible endpoint."""

    endpoint_url: str = Field(
        default_factory=lambda: os.getenv("AWS_ENDPOINT_URL", "http://localhost:8333")
    )
    access_key: str = Field(
        default_factory=lambda: os.getenv("AWS_ACCESS_KEY_ID", "alh_dev_access_key")
    )
    secret_key: str = Field(
        default_factory=lambda: os.getenv("AWS_SECRET_ACCESS_KEY", "alh_dev_secret_key")
    )
    region: str = Field(default_factory=lambda: os.getenv("AWS_REGION", "us-east-1"))
    bucket: str = Field(default_factory=lambda: os.getenv("ALH_BUCKET", "alh-lake"))

    def storage_options(self) -> dict[str, str]:
        """Return a storage_options dict compatible with delta-rs and polars."""
        return {
            "AWS_ENDPOINT_URL": self.endpoint_url,
            "AWS_ACCESS_KEY_ID": self.access_key,
            "AWS_SECRET_ACCESS_KEY": self.secret_key,
            "AWS_REGION": self.region,
            "AWS_ALLOW_HTTP": "true",
            "AWS_S3_ALLOW_UNSAFE_RENAME": "true",
        }

    def table_uri(self, layer: str, table: str) -> str:
        """Build an s3:// URI for a Delta table at a given layer."""
        return f"s3://{self.bucket}/{layer}/{table}"


s3_resource = SeaweedS3Resource()
