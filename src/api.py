from fastapi import APIRouter
from .metrics import MetricsCollector

router = APIRouter()
collector = MetricsCollector()

@router.get("/latency")
def get_latency():
    latency = collector.get_latency()
    return {"latency": latency}

@router.get("/tokens")
def get_tokens():
    tokens_per_second = collector.get_tokens_per_second()
    return {"tokens_per_second": tokens_per_second}

@router.get("/vram")
def get_vram():
    vram_usage = collector.get_vram_usage()
    return {"vram_usage": vram_usage}

@router.get("/compare")
def get_compare():
    comparison = collector.compare_models()
    return {"model_comparison": comparison}