from fastapi import APIRouter, HTMLResponse
import plotly.graph_objs as go
import plotly.offline as pyo

router = APIRouter()

@router.get("/plotly", response_class=HTMLResponse)
def plotly_example():
    # Dati dummy per latenza P50 e P95
    x = list(range(10))  # 10 punti di tempo
    y_p50 = [20 + i*1.5 + (i%3)*0.5 for i in x]  # Latenza P50 simulata
    y_p95 = [35 + i*2.0 + (i%3)*1.0 for i in x]  # Latenza P95 simulata

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=x, y=y_p50, mode='lines+markers', name='P50 Latency (ms)'))
    fig.add_trace(go.Scatter(x=x, y=y_p95, mode='lines+markers', name='P95 Latency (ms)'))

    fig.update_layout(
        title='LLM Latency Metrics (Dummy Data)',
        xaxis_title='Time Interval',
        yaxis_title='Latency (ms)',
        hovermode='x unified'
    )

    # Genera HTML completo del grafico Plotly
    html_div = pyo.plot(fig, output_type='div', include_plotlyjs=True)
    return HTMLResponse(content=html_div, status_code=200)