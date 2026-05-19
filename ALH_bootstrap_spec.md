# ALH v0.1 Bootstrap Specification

**Project**: Aviation Lakehouse (ALH)
**Phase**: v0.1 — Scaffolding & Smoke Test
**Owner**: Jiahong Que (Bill)
**Spec Version**: 1.0
**Target Executor**: Code agent (Claude Code or equivalent)

---

## 1. Project Brief

ALH is a personal portfolio project: a lightweight, Delta-Lake–centered aviation
data platform demonstrating Platform Owner–level architectural judgment for
aviation industry data use cases.

**One-line positioning**:

> ALH is a Dagster-orchestrated, Delta-centered aviation analytics platform
> using SeaweedFS, Polars, and DuckDB — intentionally lightweight,
> Python-native, and independent from FLH/SLH.

**Stack (LOCKED — do not deviate)**:

| Layer | Choice |
|---|---|
| Object storage | SeaweedFS (S3-compatible) |
| Table format | Delta Lake (via Python `deltalake` / delta-rs) |
| Orchestration | Dagster (asset-based) |
| Transformation | Polars |
| SQL analytics | DuckDB |
| Dashboard | Streamlit |
| CLI | Typer |
| Metadata | YAML + Dagster asset metadata |

**Explicitly excluded (DO NOT introduce, even if the agent considers them helpful)**:

- Spark, PySpark, any JVM-based engine
- dbt, dlt
- OpenMetadata, Apache Ranger, Unity Catalog
- MinIO (replaced by SeaweedFS)
- Trino, Presto
- Kafka, Flink, any streaming engine
- MLflow (deferred to v0.2+)
- Kubernetes (Docker Compose is sufficient for v0.1)
- Airbyte, Fivetran
- Any other ETL/orchestration/governance tool not listed in the stack table above

---

## 2. Non-Goals for v0.1

The agent must NOT:

1. Fetch or ingest any real aviation data yet (flagship demo question not yet decided)
2. Build a full Streamlit dashboard (only a placeholder shell is permitted)
3. Add any tools from the excluded list above
4. Create CI/CD workflows beyond a single placeholder GitHub Actions file (optional)
5. Configure production deployment (single-VPS deployment is planned for v0.2)
6. Pin dependencies to exact versions (use compatible-release ranges like `>=X.Y`)
7. Create any files referencing FRA-UAS, Avistics, Benjamin Bierwirth, Bernardo, or any institutional names
8. Use any email domain other than the personal email supplied in Phase 0 for git config or documentation
9. Create more than one Dagster code location (single project only)
10. Pre-create real industry notes — only the folder `README.md` convention file

---

## 3. Phase 0 — IP Firewall (execute first, before any other phase)

This phase is non-negotiable and must complete before any subsequent phase.
It establishes authorship timestamp and IP independence boundary.

### 3.1 Initialize repository

```bash
mkdir aviation-lakehouse
cd aviation-lakehouse
git init -b main
```

### 3.2 Configure git identity — MANDATORY PAUSE POINT

The agent MUST pause here and request the personal email address from
the user. Do not proceed using any institutional or guessed email.

```bash
git config user.name "Jiahong Que"
git config user.email "<PERSONAL_EMAIL_REPLACE_ME>"
```

Verify:

```bash
git config --get user.name
git config --get user.email
```

### 3.3 Create `INDEPENDENCE.md` (verbatim content)

File path: `INDEPENDENCE.md` (repository root)

```markdown
# Project Independence Statement

The Aviation Lakehouse (ALH) project is a personal portfolio project
owned and operated solely by Jiahong Que (Bill).

## Authorship

All commits, architectural decisions, code, and documentation in this
repository represent the personal work and intellectual property of
Jiahong Que, developed in personal time on personal equipment using
personal accounts.

## Data Sources

This project uses exclusively public data sources, documented in
`alh/config/sources.yaml`. No proprietary, internal, or institutionally
restricted data is used in this project.

## Independence Boundary

This project is technically, organizationally, and legally independent
from:

- Any research project at Frankfurt University of Applied Sciences
- Any commercial collaboration with third parties
- Any institutional research group affiliations

The architecture, code, and decisions documented in this repository are
the sole intellectual property of the author and may not be claimed by
any institution or third party as institutional work product.

## Contact

For questions regarding this project, contact the author directly via
personal email. Do not use any institutional email address for
project-related correspondence.
```

### 3.4 First commit

```bash
git add INDEPENDENCE.md
git commit -m "chore: declare project independence and authorship boundary"
```

**Verification**:

```bash
git log --pretty=fuller
```

Output must show the personal name and personal email on the first commit.

---

## 4. Phase 1 — Repo Structure & Dependencies

### 4.1 Directory structure

Create the following directories (with `.gitkeep` files in empty ones):

```
aviation-lakehouse/
├── alh/
│   ├── __init__.py
│   ├── cli.py
│   ├── config/
│   ├── assets/
│   │   ├── __init__.py
│   │   ├── bronze/
│   │   │   └── __init__.py
│   │   ├── silver/
│   │   │   └── __init__.py
│   │   └── gold/
│   │       └── __init__.py
│   ├── resources/
│   │   └── __init__.py
│   ├── ingest/
│   │   └── __init__.py
│   ├── transform/
│   │   └── __init__.py
│   ├── checks/
│   │   └── __init__.py
│   └── utils/
│       └── __init__.py
├── dagster_alh/
│   └── __init__.py
├── dashboards/
├── notebooks/
├── industry-notes/
├── infra/
│   └── seaweedfs/
├── docs/
│   └── adr/
├── scripts/
└── tests/
```

### 4.2 `pyproject.toml`

```toml
[project]
name = "aviation-lakehouse"
version = "0.1.0"
description = "Aviation Lakehouse: a lightweight Delta-centered aviation analytics platform"
authors = [{name = "Jiahong Que"}]
requires-python = ">=3.11"
dependencies = [
    "dagster>=1.9",
    "dagster-webserver>=1.9",
    "deltalake>=0.22",
    "polars>=1.15",
    "duckdb>=1.1",
    "pyarrow>=18.0",
    "httpx>=0.28",
    "pydantic>=2.10",
    "pyyaml>=6.0",
    "typer>=0.15",
    "streamlit>=1.40",
    "boto3>=1.35",
]

[project.optional-dependencies]
dev = [
    "pytest>=8.0",
    "ruff>=0.8",
    "mypy>=1.13",
    "ipykernel>=6.29",
]

[project.scripts]
alh = "alh.cli:app"

[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[tool.hatch.build.targets.wheel]
packages = ["alh", "dagster_alh"]

[tool.ruff]
line-length = 100
target-version = "py311"

[tool.dagster]
module_name = "dagster_alh"
```

### 4.3 `.gitignore`

```gitignore
# Python
__pycache__/
*.py[cod]
*$py.class
.venv/
.env
*.egg-info/
.pytest_cache/
.ruff_cache/
.mypy_cache/
dist/
build/

# Dagster
.dagster/
tmp_dagster_home_*/

# Data
data/
*.parquet

# Notebooks
.ipynb_checkpoints/

# IDE
.vscode/
.idea/
*.swp
.DS_Store

# Local infra data
seaweedfs-data/
postgres-data/
```

### 4.4 `.env.example`

```bash
# SeaweedFS S3 endpoint
AWS_ENDPOINT_URL=http://localhost:8333
AWS_ACCESS_KEY_ID=alh_dev_access_key
AWS_SECRET_ACCESS_KEY=alh_dev_secret_key
AWS_REGION=us-east-1
AWS_ALLOW_HTTP=true

# Dagster metadata postgres
DAGSTER_POSTGRES_USER=dagster
DAGSTER_POSTGRES_PASSWORD=dagster_dev_password
DAGSTER_POSTGRES_DB=dagster
DAGSTER_HOME=./.dagster

# ALH lakehouse bucket
ALH_BUCKET=alh-lake
```

### 4.5 `README.md`

```markdown
# Aviation Lakehouse (ALH)

A lightweight Delta-centered aviation analytics platform demonstrating
Platform Owner–level architectural judgment for aviation industry data
use cases.

> ALH is a Dagster-orchestrated, Delta-centered aviation analytics
> platform using SeaweedFS, Polars, and DuckDB — intentionally
> lightweight, Python-native, and independent from FLH/SLH.

## Stack

| Layer | Choice |
|---|---|
| Object storage | SeaweedFS (S3-compatible) |
| Table format | Delta Lake |
| Orchestration | Dagster (asset-based) |
| Transformation | Polars |
| SQL analytics | DuckDB |
| Dashboard | Streamlit |
| CLI | Typer |

See [`docs/adr/`](docs/adr/) for architectural decision records.

## Project Independence

This project is independent of any institutional research work.
See [`INDEPENDENCE.md`](INDEPENDENCE.md) for the full statement.

## Quickstart

```bash
# 1. Install dependencies
pip install -e ".[dev]"

# 2. Start infrastructure
docker compose -f infra/docker-compose.yml up -d

# 3. Run smoke test
python scripts/smoke_test.py

# 4. Launch Dagster
dagster dev

# 5. Launch Streamlit (in another terminal)
streamlit run dashboards/streamlit_app.py
```

## Status

ALH v0.1 — scaffolding and smoke test only. Flagship demo question
TBD; no real aviation data ingested yet.
```

### 4.6 Commit

```bash
git add .
git commit -m "feat: initialize repo structure and Python project metadata"
```

---

## 5. Phase 2 — Infrastructure (docker-compose)

### 5.1 `infra/docker-compose.yml`

```yaml
services:
  seaweedfs:
    image: chrislusf/seaweedfs:3.80
    container_name: alh-seaweedfs
    ports:
      - "9333:9333"   # master
      - "8080:8080"   # volume
      - "8888:8888"   # filer
      - "8333:8333"   # S3
    command: >
      server
      -dir=/data
      -master.volumeSizeLimitMB=1024
      -volume.max=10
      -s3
      -s3.config=/etc/seaweedfs/s3_config.json
      -filer
    volumes:
      - ../seaweedfs-data:/data
      - ./seaweedfs/s3_config.json:/etc/seaweedfs/s3_config.json:ro
    healthcheck:
      test: ["CMD", "wget", "-q", "--spider", "http://localhost:9333/cluster/status"]
      interval: 10s
      timeout: 5s
      retries: 5

  postgres:
    image: postgres:16-alpine
    container_name: alh-postgres
    ports:
      - "5432:5432"
    environment:
      POSTGRES_USER: ${DAGSTER_POSTGRES_USER:-dagster}
      POSTGRES_PASSWORD: ${DAGSTER_POSTGRES_PASSWORD:-dagster_dev_password}
      POSTGRES_DB: ${DAGSTER_POSTGRES_DB:-dagster}
    volumes:
      - ../postgres-data:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U ${DAGSTER_POSTGRES_USER:-dagster}"]
      interval: 5s
      timeout: 5s
      retries: 10
```

### 5.2 `infra/seaweedfs/s3_config.json`

```json
{
  "identities": [
    {
      "name": "alh_dev",
      "credentials": [
        {
          "accessKey": "alh_dev_access_key",
          "secretKey": "alh_dev_secret_key"
        }
      ],
      "actions": ["Admin", "Read", "Write", "List", "Tagging"]
    }
  ]
}
```

### 5.3 Verification

```bash
docker compose -f infra/docker-compose.yml up -d
sleep 10
docker compose -f infra/docker-compose.yml ps
# Both services should show "healthy" status
```

### 5.4 Commit

```bash
git add infra/
git commit -m "feat: add SeaweedFS and Postgres docker-compose infrastructure"
```

---

## 6. Phase 3 — Dagster Project Skeleton

### 6.1 `alh/resources/s3_resource.py`

```python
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
```

### 6.2 `alh/resources/delta_resource.py`

```python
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
```

### 6.3 `alh/resources/duckdb_resource.py`

```python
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
```

### 6.4 `alh/assets/bronze/opensky_assets.py`

```python
"""Bronze layer: OpenSky Network ADS-B event ingestion (placeholder).

Real ingestion logic will be added once the flagship demo question is
finalized. For v0.1 this asset writes a single placeholder row to
validate the SeaweedFS + Delta + Dagster pipeline.
"""
from __future__ import annotations

from datetime import datetime

import polars as pl
from dagster import AssetExecutionContext, asset

from alh.resources.delta_resource import DeltaResource
from alh.resources.s3_resource import SeaweedS3Resource


@asset(group_name="bronze", description="Placeholder for raw OpenSky ADS-B events.")
def bronze_opensky_adsb_events(
    context: AssetExecutionContext,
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
```

### 6.5 `alh/assets/silver/flight_movement_assets.py`

```python
"""Silver layer: normalized flight movements (placeholder)."""
from __future__ import annotations

import polars as pl
from dagster import AssetExecutionContext, asset

from alh.resources.delta_resource import DeltaResource
from alh.resources.s3_resource import SeaweedS3Resource


@asset(
    group_name="silver",
    description="Placeholder for normalized flight movement records.",
    deps=["bronze_opensky_adsb_events"],
)
def silver_flight_movements(
    context: AssetExecutionContext,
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
```

### 6.6 `alh/assets/gold/airport_ops_kpi_assets.py`

```python
"""Gold layer: airport operations KPIs (placeholder)."""
from __future__ import annotations

import polars as pl
from dagster import AssetExecutionContext, asset

from alh.resources.delta_resource import DeltaResource
from alh.resources.s3_resource import SeaweedS3Resource


@asset(
    group_name="gold",
    description="Placeholder KPI table aggregated from silver flight movements.",
    deps=["silver_flight_movements"],
)
def gold_airport_ops_kpis(
    context: AssetExecutionContext,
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
```

### 6.7 `dagster_alh/__init__.py`

```python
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
```

### 6.8 Commit

```bash
git add alh/ dagster_alh/
git commit -m "feat: scaffold Dagster project with SeaweedFS, Delta, and DuckDB resources"
```

---

## 7. Phase 4 — Smoke Test (E2E validation)

### 7.1 `scripts/smoke_test.py`

```python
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
```

### 7.2 Verification

```bash
docker compose -f infra/docker-compose.yml up -d
sleep 10
pip install -e ".[dev]"
python scripts/smoke_test.py
# Expected: [OK] for each step, ending with [SUCCESS]
```

### 7.3 Commit

```bash
git add scripts/
git commit -m "test: add end-to-end smoke test for SeaweedFS + Delta + Polars + DuckDB"
```

---

## 8. Phase 5 — Documentation & Config Scaffolding

### 8.1 ADR template (apply to all 7 ADRs)

Template path: same for each ADR.

```markdown
# ADR-NNN: <Title>

- Status: Accepted
- Date: <YYYY-MM-DD>
- Author: Jiahong Que

## Context

<Why this decision needed to be made.>

## Decision

<What was decided.>

## Consequences

### Positive

- <...>

### Negative / Trade-offs

- <...>

### Strategic Rationale

<How this decision serves the long-term positioning of ALH.>

## Alternatives Considered

- <Alternative 1 and why rejected>
- <Alternative 2 and why rejected>

## Related Decisions

- <Links to other ADRs>
```

Create the following 7 files with the template (Title filled in, body
left as `<...>` placeholders for the human author to complete):

| File | Title |
|---|---|
| `docs/adr/ADR-001-delta-lake-as-table-format.md` | Delta Lake as Table Format |
| `docs/adr/ADR-002-seaweedfs-as-object-storage.md` | SeaweedFS as Object Storage |
| `docs/adr/ADR-003-dagster-as-orchestration-standard.md` | Dagster as Cross-Product-Line Orchestration Standard |
| `docs/adr/ADR-004-no-governance-tooling.md` | No Governance Tooling in ALH |
| `docs/adr/ADR-005-project-independence-from-lab-work.md` | Project Independence from Institutional Lab Work |
| `docs/adr/ADR-006-python-native-compute-no-spark.md` | Python-Native Compute (No Spark/JVM) |
| `docs/adr/ADR-007-no-dbt-no-dlt-in-alh.md` | No dbt or dlt in ALH |

### 8.2 `alh/config/sources.yaml`

```yaml
# ALH data source registry
# All sources must be public. Institutional or restricted data is not permitted.

sources:
  opensky_adsb:
    type: api
    domain: flight_tracking
    landing_table: bronze.opensky_adsb_events
    refresh: manual
    status: candidate
    ip_provenance: "Public via OpenSky Network terms of use"
    business_relevance: high
    interview_narrative: "Foundational ADS-B dataset for European airspace analysis"
    cost_to_maintain: low
    notes: "Placeholder entry; ingestion logic deferred until flagship question is decided"
```

### 8.3 `alh/config/tables.yaml`

```yaml
tables:
  bronze.opensky_adsb_events:
    format: delta
    grain: "One row per ADS-B state-vector observation"
    owner: Jiahong Que
    domain: flight_tracking
    source: opensky_adsb
    business_meaning: "Raw ADS-B aircraft state observations"

  silver.flight_movements:
    format: delta
    grain: "One row per normalized flight movement"
    owner: Jiahong Que
    domain: airport_operations
    source_tables:
      - bronze.opensky_adsb_events
    business_meaning: "Normalized flight movement records for analytics"

  gold.airport_ops_kpis:
    format: delta
    grain: "One row per airport per time window"
    owner: Jiahong Que
    domain: airport_operations
    source_tables:
      - silver.flight_movements
    business_meaning: "Airport operational KPIs derived from movement data"
```

### 8.4 `alh/config/glossary.yaml`

```yaml
glossary:
  ADS-B: "Automatic Dependent Surveillance–Broadcast; aircraft position broadcast standard"
  ICAO24: "24-bit ICAO aircraft address, unique per airframe"
  Callsign: "Operational identifier broadcast by an aircraft for a given flight"
  Bronze: "Raw ingested data with minimal transformation"
  Silver: "Normalized, validated data ready for analytical consumption"
  Gold: "Business-level aggregates and KPIs for reporting and ML"
```

### 8.5 `dashboards/streamlit_app.py`

```python
"""ALH Streamlit dashboard (v0.1 placeholder).

Real dashboard content will be added after the flagship demo question
is decided.
"""
import streamlit as st

st.set_page_config(page_title="Aviation Lakehouse — ALH", layout="wide")

st.title("Aviation Lakehouse")
st.caption(
    "A Dagster-orchestrated, Delta-centered aviation analytics platform "
    "using SeaweedFS, Polars, and DuckDB."
)

st.info(
    "ALH v0.1 — scaffolding only. The flagship demo question is being "
    "selected; the dashboard content will appear here starting in v0.2."
)

st.markdown(
    """
    ### Stack

    - **Storage**: SeaweedFS (S3-compatible)
    - **Table format**: Delta Lake
    - **Orchestration**: Dagster
    - **Transformation**: Polars
    - **SQL analytics**: DuckDB
    - **Dashboard**: Streamlit (this page)

    ### Independence

    This project is independent of any institutional research work.
    See `INDEPENDENCE.md` in the repository root.
    """
)
```

### 8.6 `alh/cli.py`

```python
"""ALH command-line interface."""
from __future__ import annotations

import typer

app = typer.Typer(no_args_is_help=True, help="Aviation Lakehouse CLI")


@app.command()
def info() -> None:
    """Print ALH project info."""
    typer.echo("Aviation Lakehouse (ALH) v0.1")
    typer.echo("Run `dagster dev` to start the asset UI.")
    typer.echo("Run `streamlit run dashboards/streamlit_app.py` for the dashboard.")


@app.command()
def smoke() -> None:
    """Run the end-to-end smoke test."""
    import importlib.util
    spec = importlib.util.spec_from_file_location(
        "smoke_test", "scripts/smoke_test.py"
    )
    if spec is None or spec.loader is None:
        raise RuntimeError("Could not load scripts/smoke_test.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    raise typer.Exit(code=module.main())


if __name__ == "__main__":
    app()
```

### 8.7 `industry-notes/README.md`

```markdown
# Industry Notes

This folder is the knowledge sediment layer for ALH. Every aviation
industry conversation, research dive, or learning artifact should
produce a note here.

## Naming convention

- `YYYY-MM-DD-topic.md` for date-anchored notes (e.g. conversation summaries)
- `topic-deep-dive.md` for topical syntheses (e.g. `onerecord-deep-dive.md`)

## Principles

- Conversations with specific people are anonymized or recorded only
  with explicit consent
- Each note should produce at least one of: a follow-up action, a
  contact to add, or a content idea
- Notes are part of the portfolio narrative — write them as if a
  hiring manager will read them
```

### 8.8 Final commit

```bash
git add docs/ alh/config/ alh/cli.py dashboards/ industry-notes/
git commit -m "docs: scaffold ADRs, config registry, CLI, and Streamlit placeholder"
```

---

## 9. Acceptance Criteria

The bootstrap is complete when ALL of the following are true:

1. `git log --pretty=fuller` shows every commit authored by the personal
   name and personal email supplied in Phase 0
2. `INDEPENDENCE.md` is in the repo root and is the content of the first commit
3. `docker compose -f infra/docker-compose.yml up -d` brings up SeaweedFS
   and Postgres, both reporting "healthy"
4. `python scripts/smoke_test.py` completes with `[SUCCESS]`
5. `dagster dev` starts cleanly and the Dagster UI at
   `http://localhost:3000` shows the placeholder asset graph with three
   assets (bronze → silver → gold)
6. Materializing the full asset chain in the Dagster UI succeeds
7. `streamlit run dashboards/streamlit_app.py` shows the placeholder page
8. `alh info` runs successfully (after `pip install -e ".[dev]"`)
9. All 7 ADR files exist in `docs/adr/` (with the template applied; body
   may remain as `<...>` placeholders for the author to complete later)
10. No file in the repo contains references to FRA-UAS, Avistics,
    Benjamin Bierwirth, Bernardo, or any other institutional name
11. No tool from the excluded list (Section 1) has been installed or
    referenced in code or config

---

## 10. Handoff Notes (out of scope for this spec)

After bootstrap, the next decisions (NOT part of this spec) are:

1. Select the flagship demo question from candidate set
2. Implement real OpenSky data ingestion based on the flagship schema
3. Build the Streamlit dashboard around the flagship question
4. Fill in real content for each of the 7 ADRs
5. Write the first industry note based on the first aviation industry conversation
6. Add a public demo URL via Cloudflare Tunnel (v0.2)
7. Migrate from local SeaweedFS to Cloudflare R2 if a hosted demo is needed

---

End of spec.