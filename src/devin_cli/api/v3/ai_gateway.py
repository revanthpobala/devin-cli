from typing import Optional
from devin_cli.api.client import clean_params, client


def query_ai_gateway_metrics(
    metric: str,
    time_after: str,
    time_before: str,
    interval_seconds: Optional[int] = None,
    model: Optional[str] = None,
    aggregation: Optional[str] = None,
):
    """Query AI Gateway metrics."""
    params = clean_params(
        metric=metric,
        time_after=time_after,
        time_before=time_before,
        interval_seconds=interval_seconds,
        model=model,
        aggregation=aggregation,
    )
    return client.get("v3beta1/ai-gateway/metrics", params=params)


def list_ai_gateway_models():
    """List AI Gateway model prices."""
    return client.get("v3beta1/ai-gateway/models")
