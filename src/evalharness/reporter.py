from pathlib import Path

from rich.console import Console
from rich.table import Table

from evalharness.models import RunResult


def console_report(result: RunResult) -> None:
    console = Console()
    scorers = result.scorer_names()
    table = Table(title="LLM Eval Harness - Results")
    table.add_column("ID", style="bold")
    for name in scorers:
        table.add_column(name, justify="center")
    for record in result.records:
        by_name = {s.scorer: s for s in record.scores}
        row = [record.test_case.id]
        for name in scorers:
            s = by_name.get(name)
            row.append(f"{'PASS' if s and s.passed else 'FAIL'} {s.value:.2f}" if s else "-")
        table.add_row(*row)
    console.print(table)
    for name in scorers:
        console.print(
            f"{name}: pass rate {result.pass_rate(name) * 100:.0f}%  "
            f"| mean {result.mean_score(name):.2f}"
        )


def json_report(result: RunResult, out_dir: str = "runs") -> Path:
    Path(out_dir).mkdir(parents=True, exist_ok=True)
    out = Path(out_dir) / "result.json"
    out.write_text(result.model_dump_json(indent=2))
    return out