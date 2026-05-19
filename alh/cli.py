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
