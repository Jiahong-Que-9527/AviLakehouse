"""Delta table helper resource."""
from __future__ import annotations

import polars as pl
from dagster import ConfigurableResource

from alh.resources.s3_resource import SeaweedS3Resource


class DeltaResource(ConfigurableResource):
    """Helper for reading/writing Delta tables on SeaweedFS."""

    def write(
        self,
        df: pl.DataFrame,
        layer: str,
        table: str,
        s3: SeaweedS3Resource,
        mode: str = "append",
    ) -> str:
        uri = s3.table_uri(layer, table)
        df.write_delta(uri, mode=mode, storage_options=s3.storage_options())
        return uri

    def read(self, layer: str, table: str, s3: SeaweedS3Resource) -> pl.DataFrame:
        uri = s3.table_uri(layer, table)
        return pl.read_delta(uri, storage_options=s3.storage_options())


delta_resource = DeltaResource()
