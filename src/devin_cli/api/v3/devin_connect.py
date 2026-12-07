from typing import Any, Dict, List, Optional
from devin_cli.api.client import clean_params, client


def list_gateways(after: Optional[str] = None, first: Optional[int] = None):
    """List Devin Connect gateways."""
    params = clean_params(after=after, first=first)
    return client.get("v3beta1/enterprise/devin-connect/gateways", params=params or None)


def replace_gateway_destinations(gateway_id: str, destinations: List[Dict[str, Any]]):
    """Replace a Devin Connect gateway's destinations."""
    return client.put(
        f"v3beta1/enterprise/devin-connect/gateways/{gateway_id}/destinations",
        json={"destinations": destinations},
    )


def add_gateway_destinations(gateway_id: str, destinations: List[Dict[str, Any]]):
    """Add destinations to a Devin Connect gateway."""
    return client.post(
        f"v3beta1/enterprise/devin-connect/gateways/{gateway_id}/destinations",
        json={"destinations": destinations},
    )


def remove_gateway_destinations(gateway_id: str, destinations: List[Dict[str, Any]]):
    """Remove destinations from a Devin Connect gateway."""
    return client.delete(
        f"v3beta1/enterprise/devin-connect/gateways/{gateway_id}/destinations",
        json={"destinations": destinations},
    )
