from typing import Optional
from devin_cli.api.client import clean_params, client


def list_organizations(after: Optional[str] = None, first: Optional[int] = None):
    """List all organizations."""
    params = clean_params(after=after, first=first)
    return client.get("enterprise/organizations", params=params or None)


def create_organization(
    name: str,
    max_session_acu_limit: Optional[int] = None,
    max_cycle_acu_limit: Optional[int] = None,
):
    """Create a new organization in the enterprise."""
    data = clean_params(
        name=name,
        max_session_acu_limit=max_session_acu_limit,
        max_cycle_acu_limit=max_cycle_acu_limit,
    )
    return client.post("enterprise/organizations", json=data)


def get_organization(org_id: str):
    """Get details of a specific organization."""
    return client.get(f"enterprise/organizations/{org_id}")


def update_organization(
    org_id: str,
    name: Optional[str] = None,
    max_session_acu_limit: Optional[int] = None,
    max_cycle_acu_limit: Optional[int] = None,
):
    """Update an organization's settings."""
    data = clean_params(
        name=name,
        max_session_acu_limit=max_session_acu_limit,
        max_cycle_acu_limit=max_cycle_acu_limit,
    )
    return client.patch(f"enterprise/organizations/{org_id}", json=data)


def delete_organization(org_id: str):
    """Delete an organization."""
    return client.delete(f"enterprise/organizations/{org_id}")
