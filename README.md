# LLM Observability Dashboard

A small FastAPI service that exposes an HTTP API and a Plotly chart endpoint
shaped like an LLM-inference observability dashboard (latency, tokens/s, VRAM
usage, model comparison).

**Important:** all metric values returned by the API are fixed placeholder
numbers hardcoded in `src/llm_observability_dashboard/metrics.py`. Nothing in
this repository reads a GPU, a running model, or any real inference process.
See [Limitations](#limitations) below before using this as anything other
than a FastAPI/Plotly scaffolding example.

## What's here

- `src/llm_observability_dashboard/main.py` — the single FastAPI app
  (entry point). It exposes `/health`, mounts the metrics API under `/api`,
  mounts the Plotly chart route, and serves a static demo page at `/`.
- `src/llm_observability_dashboard/api.py` — `/api/latency`, `/api/tokens`,
  `/api/vram`, `/api/compare`, backed by `MetricsCollector`.
- `src/llm_observability_dashboard/metrics.py` — `MetricsCollector`: returns
  fixed placeholder values and can persist a snapshot to a SQLite file via
  `save_metrics()` (not called by the API routes).
- `src/llm_observability_dashboard/plotly_route.py` — `/plotly`, a
  server-rendered Plotly chart built from dummy latency data generated on
  every request.
- `src/llm_observability_dashboard/static/` — a standalone static HTML/JS
  page with its own hardcoded chart data. It is served at `/` but does not
  call the API; it is not wired to `/api/*` or `/plotly`.

## Installation

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install .
```

Verified in a clean virtual environment: `pip install .` succeeds and pulls
in `fastapi`, `uvicorn`, and `plotly` as declared in `pyproject.toml`.

## Running

```bash
uvicorn llm_observability_dashboard.main:app --host 0.0.0.0 --port 8000
```

Then, with the server running:

```bash
curl http://127.0.0.1:8000/health
# {"status":"ok"}

curl http://127.0.0.1:8000/api/latency
# {"latency":0.5}

curl http://127.0.0.1:8000/api/vram
# {"vram_usage":80.0}
```

Open `http://127.0.0.1:8000/plotly` in a browser for the server-rendered
chart, or `http://127.0.0.1:8000/` for the static demo page.

## API endpoints

| Method | Path           | Returns                                          |
|--------|----------------|---------------------------------------------------|
| GET    | `/health`      | `{"status": "ok"}`                                 |
| GET    | `/api/latency` | `{"latency": 0.5}` — fixed value                   |
| GET    | `/api/tokens`  | `{"tokens_per_second": 100.0}` — fixed value       |
| GET    | `/api/vram`    | `{"vram_usage": 80.0}` — fixed value                |
| GET    | `/api/compare` | `{"model_comparison": {"model1": 1.0, "model2": 2.0}}` — fixed value |
| GET    | `/plotly`      | HTML page with a Plotly chart of dummy latency data, regenerated each request |
| GET    | `/`            | Static demo page (`static/index.html`), hardcoded client-side chart data |

## Testing

```bash
pip install ".[dev]"
pytest -v
```

Tests run against an in-memory SQLite database (`MetricsCollector(":memory:")`)
via a FastAPI dependency override, so `pytest` does not create any file on
disk. No GPU is required or used by any test.

CI (`.github/workflows/ci.yml`) runs `pip install ".[dev]"` and `pytest` on
every push and pull request.

## Limitations

This is a scaffolding/demo project, not a real observability tool:

- **No real metrics collection.** `MetricsCollector.get_latency()`,
  `get_tokens_per_second()`, `get_vram_usage()`, and `compare_models()` all
  return fixed numbers. There is no integration with any model runtime, GPU
  driver, or inference server.
- **`save_metrics()` is unused by the API.** It can write a row to a SQLite
  file (`metrics.db` by default), but none of the `/api/*` routes call it, so
  running the server does not persist anything by default.
- **The static page at `/` is disconnected from the backend.** It renders a
  Plotly chart from data hardcoded in `static/script.js`, not from `/api/*`
  or `/plotly`.
- **The `/plotly` chart uses dummy data**, generated deterministically from
  the loop index on every request, not from `MetricsCollector` or any stored
  metrics.

## License

MIT — see [LICENSE](LICENSE).
