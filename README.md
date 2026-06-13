# evalharness

A small, dependency-light CLI for running **rubric-based evaluations** against
LLM outputs — like a unit-testing framework, but for non-deterministic model
responses. Define a dataset of test cases, point it at a model, score every
response with one or more pluggable scorers, and get a reproducible report.

## Quickstart (no API key needed)

```bash
pip install -e ".[dev]"
evalharness run examples/mock_demo.yaml
```

This uses the built-in `mock` provider, so it runs offline and is fully
reproducible — useful for trying the tool and for CI.

## Core concepts

- **TestCase** — one input plus an optional expected answer and metadata.
- **Provider** — an adapter to a model backend (`mock`, `anthropic`, ...), all
  behind one interface.
- **Scorer** — a strategy that turns (case, response) into a 0–1 score with a
  pass/fail and rationale. Pluggable via a registry.
- **Runner / Reporter** — the runner executes the dataset; the reporter renders
  a console table and writes JSON.

## Scorers

`exact_match`, `contains`, `regex_match`, and `llm_judge` (grades a response
against a rubric using a model, returning a score *and* a written rationale).

### A note on `llm_judge`

LLM-as-judge has known failure modes — position bias, verbosity bias, and
self-preference. This tool mitigates them by forcing structured JSON output, a
fixed rubric, and temperature 0, and it fails safe (score 0) when the judge
returns unparseable output. Treat judge scores as a strong signal, not ground
truth.

## Running against a real model

```bash
export ANTHROPIC_API_KEY=sk-ant-...
evalharness run examples/anthropic_demo.yaml
```

## Development

```bash
ruff check src tests   # lint
mypy src               # type-check
pytest -q              # test
```

## License

MIT