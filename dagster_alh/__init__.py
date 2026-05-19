"""Dagster definitions for the Aviation Lakehouse (ALH)."""
from __future__ import annotations

from dagster import Definitions, load_assets_from_modules

from alh.assets.bronze import opensky_assets
from alh.assets.silver import flight_movement_assets
from alh.assets.gold import airport_ops_kpi_assets
from alh.resources.delta_resource import delta_resource
from alh.resources.duckdb_resource import duckdb_resource
from alh.resources.s3_resource import s3_resource

all_assets = load_assets_from_modules(
    [opensky_assets, flight_movement_assets, airport_ops_kpi_assets]
)

defs = Definitions(
    assets=all_assets,
    resources={
        "s3": s3_resource,
        "delta": delta_resource,
        "duckdb": duckdb_resource,
    },
)
