from typing import Optional
from devin_cli.api.client import clean_params, client


def get_default_platform():
    """Get organization default platform."""
    return client.get("v3beta1/default-platform")


def set_default_platform(
    platform: Optional[str] = None,
    outpost_pool_id: Optional[str] = None,
):
    """Set organization default platform."""
    data = clean_params(platform=platform, outpost_pool_id=outpost_pool_id)
    return client.put("v3beta1/default-platform", json=data)
