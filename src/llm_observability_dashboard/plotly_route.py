from fastapi import APIRouter
from fastapi.responses import HTMLResponse
import plotly.graph_objs as go
import plotly.offline as pyo

router = APIRouter()


@router.get("/plotly", response_class=HTMLResponse)
def plotly_example():
    # Dummy data points for P50/P95 latency, not measured from a real model.
    x = list(range(10))
    y_p50 = [20 + i * 1.5 + (i % 3) * 0.5 for i in x]
    y_p95 = [35 + i * 2.0 + (i % 3) * 1.0 for i in x]

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=x, y=y_p50, mode="lines+markers", name="P50 Latency (ms)"))
    fig.add_trace(go.Scatter(x=x, y=y_p95, mode="lines+markers", name="P95 Latency (ms)"))

    fig.update_layout(
        title="LLM Latency Metrics (Dummy Data)",
        xaxis_title="Time Interval",
        yaxis_title="Latency (ms)",
        hovermode="x unified",
    )

    html_div = pyo.plot(fig, output_type="div", include_plotlyjs=True)
    return HTMLResponse(content=html_div, status_code=200)
