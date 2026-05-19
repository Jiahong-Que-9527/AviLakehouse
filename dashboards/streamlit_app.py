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
