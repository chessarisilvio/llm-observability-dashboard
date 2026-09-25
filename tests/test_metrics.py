from llm_observability_dashboard.metrics import MetricsCollector


def test_collector_returns_fixed_placeholder_values():
    collector = MetricsCollector(":memory:")
    assert collector.get_latency() == 0.5
    assert collector.get_tokens_per_second() == 100.0
    assert collector.get_vram_usage() == 80.0
    assert collector.compare_models() == {"model1": 1.0, "model2": 2.0}


def test_save_metrics_inserts_a_row():
    collector = MetricsCollector(":memory:")
    collector.save_metrics(0.5, 100.0, 80.0, {"model1": 1.0})
    row_count = collector.cursor.execute("SELECT COUNT(*) FROM metrics").fetchone()[0]
    assert row_count == 1
