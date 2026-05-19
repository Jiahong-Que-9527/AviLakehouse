"""Silver layer: normalized flight movements (placeholder)."""
from __future__ import annotations

import polars as pl
from dagster import asset

from alh.resources.delta_resource import DeltaResource
from alh.resources.s3_resource import SeaweedS3Resource


@asset(
    group_name="silver",
    description="Placeholder for normalized flight movement records.",
    deps=["bronze_opensky_adsb_events"],
)
def silver_flight_movements(
    context,
    s3: SeaweedS3Resource,
    delta: DeltaResource,
) -> None:
    raw = delta.read(layer="bronze", table="opensky_adsb_events", s3=s3)
    normalized = raw.select(
        [
            pl.col("icao24"),
            pl.col("callsign").str.strip_chars(),
            pl.col("timestamp"),
            pl.col("latitude"),
            pl.col("longitude"),
        ]
    )
    uri = delta.write(
        normalized,
        layer="silver",
        table="flight_movements",
        s3=s3,
        mode="overwrite",
    )
    context.add_output_metadata(
        {"table_uri": uri, "row_count": normalized.height, "status": "placeholder"}
    )
