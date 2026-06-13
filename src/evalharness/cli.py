import typer

import evalharness.scorers  # noqa: F401  (triggers scorer registration)
from evalharness.config import load_config
from evalharness.dataset import load_dataset
from evalharness.registry import available_scorers
from evalharness.reporter import console_report, json_report
from evalharness.runner import run_eval

app = typer.Typer(help="Run rubric-based evaluations against LLM outputs.")


@app.command()
def run(config: str) -> None:
    """Run an evaluation defined by a YAML CONFIG file."""
    cfg, provider, scorers = load_config(config)
    dataset = load_dataset(cfg["dataset"])
    result = run_eval(dataset, provider, scorers)
    console_report(result)
    out = json_report(result, cfg.get("report", {}).get("out_dir", "runs"))
    typer.echo(f"Wrote {out}")


@app.command("list-scorers")
def list_scorers() -> None:
    """List all available scorers."""
    for name in available_scorers():
        typer.echo(name)