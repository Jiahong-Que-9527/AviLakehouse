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
