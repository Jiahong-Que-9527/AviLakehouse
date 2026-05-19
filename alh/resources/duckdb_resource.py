"""DuckDB resource for SQL analytics over Delta tables."""
from __future__ import annotations

import duckdb
from dagster import ConfigurableResource


class DuckDBResource(ConfigurableResource):
    """In-memory DuckDB connection with delta and httpfs extensions."""

    def get_connection(self) -> duckdb.DuckDBPyConnection:
        con = duckdb.connect(":memory:")
        con.execute("INSTALL delta; LOAD delta;")
        con.execute("INSTALL httpfs; LOAD httpfs;")
        return con


duckdb_resource = DuckDBResource()
