from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from .api import router as api_router
from .plotly_route import router as plotly_router

app = FastAPI(title="LLM Observability Dashboard", version="0.1.0")


@app.get("/health")
def health():
    return {"status": "ok"}


app.include_router(api_router, prefix="/api")
app.include_router(plotly_router)

_static_dir = Path(__file__).resolve().parent / "static"
app.mount("/", StaticFiles(directory=_static_dir, html=True), name="static")


def run():
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)


if __name__ == "__main__":
    run()
