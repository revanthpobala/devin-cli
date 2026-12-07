from typing import Any, Dict, Optional
from devin_cli.api.client import clean_params, client, require_org_id


def _service_users_base(org_id: Optional[str] = None) -> str:
    if org_id:
        return f"enterprise/organizations/{org_id}/members/service-users"
    return "enterprise/members/service-users"


# --- Enterprise & Organization Service Users ---


def list_service_users(
    limit: int = 100,
    first: Optional[int] = None,
    after: Optional[str] = None,
    include_inactive: Optional[bool] = None,
    org_id: Optional[str] = None,
):
    """List service users in the enterprise or an organization."""
    params = clean_params(
        first=first if first is not None else limit,
        after=after,
        include_inactive=include_inactive,
    )
    return client.get(_service_users_base(org_id), params=params)


def get_service_user(service_user_id: str):
    """Get enterprise service user details."""
    return client.get(f"enterprise/members/service-users/{service_user_id}")


def assign_service_user(
    service_user_id: str,
    role_id: str,
    org_id: Optional[str] = None,
):
    """Assign a service user to the enterprise or an organization."""
    return client.post(
        f"{_service_users_base(org_id)}/{service_user_id}",
        json={"role_id": role_id},
    )


def update_service_user(
    service_user_id: str,
    role_id: Optional[str] = None,
    preferences: Optional[Dict[str, Any]] = None,
    org_id: Optional[str] = None,
):
    """Update a service user's role or preferences (enterprise or organization)."""
    data = clean_params(role_id=role_id, preferences=preferences)
    return client.patch(f"{_service_users_base(org_id)}/{service_user_id}", json=data)


def delete_service_user(service_user_id: str, org_id: Optional[str] = None):
    """Remove a service user from the enterprise or an organization."""
    return client.delete(f"{_service_users_base(org_id)}/{service_user_id}")


def list_org_service_users(
    org_id: Optional[str] = None,
    first: Optional[int] = None,
    after: Optional[str] = None,
    include_inactive: Optional[bool] = None,
):
    """List service users assigned to an organization."""
    return list_service_users(
        first=first or 100,
        after=after,
        include_inactive=include_inactive,
        org_id=require_org_id(org_id),
    )


def assign_org_service_user(service_user_id: str, role_id: str, org_id: Optional[str] = None):
    """Assign a service user to an organization."""
    return assign_service_user(service_user_id, role_id, org_id=require_org_id(org_id))


def update_org_service_user(
    service_user_id: str,
    role_id: Optional[str] = None,
    preferences: Optional[Dict[str, Any]] = None,
    org_id: Optional[str] = None,
):
    """Update a service user's role or preferences in an organization."""
    return update_service_user(
        service_user_id,
        role_id=role_id,
        preferences=preferences,
        org_id=require_org_id(org_id),
    )


def delete_org_service_user(service_user_id: str, org_id: Optional[str] = None):
    """Remove a service user from an organization."""
    return delete_service_user(service_user_id, org_id=require_org_id(org_id))


# --- Service User API Keys (v3beta1) ---


def list_service_user_api_keys(service_user_id: str, status: Optional[str] = None):
    """List API keys for a service user."""
    params = clean_params(status=status)
    return client.get(
        f"v3beta1/enterprise/service-users/{service_user_id}/api-keys",
        params=params or None,
    )


def create_service_user_api_key(
    service_user_id: str,
    name: str,
    expires_at: Optional[str] = None,
):
    """Create a new API key for a service user."""
    data = clean_params(name=name, expires_at=expires_at)
    return client.post(
        f"v3beta1/enterprise/service-users/{service_user_id}/api-keys",
        json=data,
    )


def rotate_service_user_api_key(
    service_user_id: str,
    key_id: str,
    new_key_expires_at: Optional[str] = None,
    revoke_current: Optional[bool] = None,
):
    """Rotate an API key for a service user."""
    data = clean_params(
        new_key_expires_at=new_key_expires_at,
        revoke_current=revoke_current,
    )
    return client.post(
        f"v3beta1/enterprise/service-users/{service_user_id}/api-keys/{key_id}/rotate",
        json=data or None,
    )


def revoke_service_user_api_key(service_user_id: str, key_id: str):
    """Revoke an API key for a service user."""
    return client.delete(f"v3beta1/enterprise/service-users/{service_user_id}/api-keys/{key_id}")
