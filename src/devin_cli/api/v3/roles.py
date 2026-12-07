from typing import Optional
from devin_cli.api.client import clean_params, client


def list_roles(after: Optional[str] = None, first: Optional[int] = None):
    """List enterprise RBAC roles."""
    params = clean_params(after=after, first=first)
    return client.get("enterprise/roles", params=params or None)


def get_role(role_id: str):
    """Get details for a specific enterprise RBAC role."""
    return client.get(f"enterprise/roles/{role_id}")
