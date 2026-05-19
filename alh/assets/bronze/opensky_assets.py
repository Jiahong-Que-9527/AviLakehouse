"""Bronze layer: OpenSky Network ADS-B event ingestion (placeholder).

Real ingestion logic will be added once the flagship demo question is
finalized. For v0.1 this asset writes a single placeholder row to
validate the SeaweedFS + Delta + Dagster pipeline.
"""
from __future__ import annotations

from datetime import datetime

import polars as pl
from dagster import asset

from alh.resources.delta_resource import DeltaResource
from alh.resources.s3_resource import SeaweedS3Resource


@asset(group_name="bronze", description="Placeholder for raw OpenSky ADS-B events.")
def bronze_opensky_adsb_events(
    context,
    s3: SeaweedS3Resource,
    delta: DeltaResource,
) -> None:
    df = pl.DataFrame(
        {
            "icao24": ["abc123"],
            "callsign": ["TEST001"],
            "timestamp": [datetime(2026, 1, 1, 0, 0, 0)],
            "latitude": [50.0],
            "longitude": [8.5],
            "altitude_m": [10000.0],
        }
    )
    uri = delta.write(
        df, layer="bronze", table="opensky_adsb_events", s3=s3, mode="overwrite"
    )
    context.add_output_metadata(
        {"table_uri": uri, "row_count": df.height, "status": "placeholder"}
    )
