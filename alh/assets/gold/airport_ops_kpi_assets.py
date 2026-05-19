"""Gold layer: airport operations KPIs (placeholder)."""
from __future__ import annotations

import polars as pl
from dagster import asset

from alh.resources.delta_resource import DeltaResource
from alh.resources.s3_resource import SeaweedS3Resource


@asset(
    group_name="gold",
    description="Placeholder KPI table aggregated from silver flight movements.",
    deps=["silver_flight_movements"],
)
def gold_airport_ops_kpis(
    context,
    s3: SeaweedS3Resource,
    delta: DeltaResource,
) -> None:
    silver = delta.read(layer="silver", table="flight_movements", s3=s3)
    kpis = silver.group_by("icao24").agg(
        pl.col("timestamp").min().alias("first_seen"),
        pl.col("timestamp").max().alias("last_seen"),
        pl.len().alias("observation_count"),
    )
    uri = delta.write(
        kpis, layer="gold", table="airport_ops_kpis", s3=s3, mode="overwrite"
    )
    context.add_output_metadata(
        {"table_uri": uri, "row_count": kpis.height, "status": "placeholder"}
    )
