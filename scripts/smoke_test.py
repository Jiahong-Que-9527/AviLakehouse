"""ALH v0.1 smoke test.

Validates the end-to-end data plane independently of Dagster:
- SeaweedFS S3 endpoint reachable
- Bucket creation works
- Polars writes a Delta table to SeaweedFS
- Polars reads it back
- DuckDB queries the same Delta table via delta_scan

If this passes, the core stack is verified.
"""
from __future__ import annotations

import os
import sys

import boto3
import duckdb
import polars as pl
from botocore.config import Config

BUCKET = os.getenv("ALH_BUCKET", "alh-lake")
ENDPOINT = os.getenv("AWS_ENDPOINT_URL", "http://localhost:8333")
ACCESS_KEY = os.getenv("AWS_ACCESS_KEY_ID", "alh_dev_access_key")
SECRET_KEY = os.getenv("AWS_SECRET_ACCESS_KEY", "alh_dev_secret_key")

STORAGE_OPTIONS = {
    "AWS_ENDPOINT_URL": ENDPOINT,
    "AWS_ACCESS_KEY_ID": ACCESS_KEY,
    "AWS_SECRET_ACCESS_KEY": SECRET_KEY,
    "AWS_REGION": "us-east-1",
    "AWS_ALLOW_HTTP": "true",
    "AWS_S3_ALLOW_UNSAFE_RENAME": "true",
}


def ensure_bucket() -> None:
    s3 = boto3.client(
        "s3",
        endpoint_url=ENDPOINT,
        aws_access_key_id=ACCESS_KEY,
        aws_secret_access_key=SECRET_KEY,
        region_name="us-east-1",
        config=Config(signature_version="s3v4"),
    )
    existing = [b["Name"] for b in s3.list_buckets().get("Buckets", [])]
    if BUCKET not in existing:
        s3.create_bucket(Bucket=BUCKET)
        print(f"[OK] Bucket created: {BUCKET}")
    else:
        print(f"[OK] Bucket already exists: {BUCKET}")


def write_read_delta() -> None:
    uri = f"s3://{BUCKET}/smoke_test/round_trip"
    df = pl.DataFrame(
        {"id": [1, 2, 3], "label": ["alpha", "beta", "gamma"], "value": [1.1, 2.2, 3.3]}
    )
    df.write_delta(uri, mode="overwrite", storage_options=STORAGE_OPTIONS)
    print(f"[OK] Wrote Delta table to {uri}")

    back = pl.read_delta(uri, storage_options=STORAGE_OPTIONS)
    assert back.height == 3, f"Expected 3 rows, got {back.height}"
    print(f"[OK] Read back {back.height} rows via Polars")


def query_with_duckdb() -> None:
    uri = f"s3://{BUCKET}/smoke_test/round_trip"
    host = ENDPOINT.replace("http://", "").replace("https://", "")
    con = duckdb.connect(":memory:")
    con.execute("INSTALL delta; LOAD delta;")
    con.execute("INSTALL httpfs; LOAD httpfs;")
    con.execute(
        f"""
        SET s3_endpoint='{host}';
        SET s3_access_key_id='{ACCESS_KEY}';
        SET s3_secret_access_key='{SECRET_KEY}';
        SET s3_use_ssl=false;
        SET s3_url_style='path';
        """
    )
    result = con.execute(f"SELECT COUNT(*) FROM delta_scan('{uri}')").fetchone()
    assert result and result[0] == 3, f"Expected 3 rows from DuckDB, got {result}"
    print(f"[OK] DuckDB delta_scan returned count = {result[0]}")


def main() -> int:
    try:
        ensure_bucket()
        write_read_delta()
        query_with_duckdb()
        print("\n[SUCCESS] ALH v0.1 smoke test passed.")
        return 0
    except Exception as e:
        print(f"\n[FAILED] Smoke test error: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
