from functools import lru_cache

from fastapi import APIRouter, Depends

from .metrics import MetricsCollector

router = APIRouter()


@lru_cache
def get_collector() -> MetricsCollector:
    return MetricsCollector()


@router.get("/latency")
def get_latency(collector: MetricsCollector = Depends(get_collector)):
    return {"latency": collector.get_latency()}


@router.get("/tokens")
def get_tokens(collector: MetricsCollector = Depends(get_collector)):
    return {"tokens_per_second": collector.get_tokens_per_second()}


@router.get("/vram")
def get_vram(collector: MetricsCollector = Depends(get_collector)):
    return {"vram_usage": collector.get_vram_usage()}


@router.get("/compare")
def get_compare(collector: MetricsCollector = Depends(get_collector)):
    return {"model_comparison": collector.compare_models()}
