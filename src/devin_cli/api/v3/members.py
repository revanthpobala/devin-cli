from typing import Any, Dict, List, Optional
from devin_cli.api.client import clean_params, client, require_org_id


def get_self():
    """Get current authenticated caller identity."""
    return client.get("self")


# --- Enterprise Users ---


def list_users(
    after: Optional[str] = None,
    first: Optional[int] = None,
    email: Optional[str] = None,
):
    """List enterprise users."""
    params = clean_params(after=after, first=first, email=email)
    return client.get("enterprise/members/users", params=params or None)


def list_idp_users(
    after: Optional[str] = None,
    first: Optional[int] = None,
    email: Optional[str] = None,
):
    """List enterprise IDP group users."""
    params = clean_params(after=after, first=first, email=email)
    return client.get("enterprise/members/idp-users", params=params or None)


def invite_users(emails: List[str], enterprise_role_id: str):
    """Invite users to the enterprise."""
    return client.post(
        "enterprise/members/users",
        json={"emails": emails, "enterprise_role_id": enterprise_role_id},
    )


def get_user(user_id: str):
    """Get info for a specific enterprise user."""
    return client.get(f"enterprise/members/users/{user_id}")


def update_user(user_id: str, role_id: str):
    """Update an enterprise user's role."""
    return client.patch(f"enterprise/members/users/{user_id}", json={"role_id": role_id})


def delete_user(user_id: str):
    """Remove a user from the enterprise."""
    return client.delete(f"enterprise/members/users/{user_id}")


def set_users_billing_orgs(assignments: List[Dict[str, Any]]):
    """Set users' billing organizations."""
    return client.put("enterprise/members/users/billing-orgs", json={"assignments": assignments})


# --- Organization Users (Enterprise API) ---


def list_org_users(
    org_id: Optional[str] = None,
    after: Optional[str] = None,
    first: Optional[int] = None,
    email: Optional[str] = None,
    beta: bool = False,
):
    """List users in an organization (enterprise or beta org-scoped)."""
    oid = require_org_id(org_id)
    params = clean_params(after=after, first=first, email=email)
    prefix = f"v3beta1/organizations/{oid}" if beta else f"enterprise/organizations/{oid}"
    return client.get(f"{prefix}/members/users", params=params or None)


def list_org_idp_users(
    org_id: Optional[str] = None,
    after: Optional[str] = None,
    first: Optional[int] = None,
    email: Optional[str] = None,
    beta: bool = False,
):
    """List IDP group users in an organization (enterprise or beta org-scoped)."""
    oid = require_org_id(org_id)
    params = clean_params(after=after, first=first, email=email)
    prefix = f"v3beta1/organizations/{oid}" if beta else f"enterprise/organizations/{oid}"
    return client.get(f"{prefix}/members/idp-users", params=params or None)


def get_org_user_beta(user_id: str, org_id: Optional[str] = None):
    """Get an organization user via the beta org-scoped endpoint."""
    oid = require_org_id(org_id)
    return client.get(f"v3beta1/organizations/{oid}/members/users/{user_id}")


def assign_org_user(user_id: str, role_id: str, org_id: Optional[str] = None):
    """Assign a user to an organization with a role."""
    oid = require_org_id(org_id)
    return client.post(
        f"enterprise/organizations/{oid}/members/users/{user_id}",
        json={"role_id": role_id},
    )


def update_org_user(user_id: str, role_id: str, org_id: Optional[str] = None):
    """Update a user's role in an organization."""
    oid = require_org_id(org_id)
    return client.patch(
        f"enterprise/organizations/{oid}/members/users/{user_id}",
        json={"role_id": role_id},
    )


def delete_org_user(user_id: str, org_id: Optional[str] = None):
    """Remove a user from an organization."""
    oid = require_org_id(org_id)
    return client.delete(f"enterprise/organizations/{oid}/members/users/{user_id}")
