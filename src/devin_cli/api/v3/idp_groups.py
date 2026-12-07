from typing import List, Optional
from urllib.parse import quote
from devin_cli.api.client import clean_params, client, require_org_id


def _members_idp_base(org_id: Optional[str] = None, org_scoped: bool = False) -> str:
    if org_scoped:
        return f"enterprise/organizations/{require_org_id(org_id)}/members/idp-groups"
    return "enterprise/members/idp-groups"


# --- Account-level IDP Group Registry ---


def list_account_idp_groups(after: Optional[str] = None, first: Optional[int] = None):
    """List registered account-level IDP groups."""
    params = clean_params(after=after, first=first)
    return client.get("enterprise/idp-groups", params=params or None)


def register_account_idp_groups(idp_group_names: List[str]):
    """Register account-level IDP groups."""
    return client.post("enterprise/idp-groups", json={"idp_group_names": idp_group_names})


def delete_account_idp_group(idp_group_name: str):
    """Delete an account-level IDP group."""
    return client.delete(f"enterprise/idp-groups/{quote(idp_group_name, safe='')}")


# --- Enterprise & Org IDP Group Role Assignments ---


def list_idp_groups(
    after: Optional[str] = None,
    first: Optional[int] = None,
    org_id: Optional[str] = None,
    org_scoped: bool = False,
):
    """List IDP group role assignments (enterprise or organization)."""
    params = clean_params(after=after, first=first)
    return client.get(_members_idp_base(org_id, org_scoped), params=params or None)


def get_idp_group(
    idp_group_name: str,
    org_id: Optional[str] = None,
    org_scoped: bool = False,
):
    """Get an IDP group role assignment (enterprise or organization)."""
    return client.get(f"{_members_idp_base(org_id, org_scoped)}/{quote(idp_group_name, safe='')}")


def assign_idp_group(
    idp_group_name: str,
    role_id: str,
    org_id: Optional[str] = None,
    org_scoped: bool = False,
):
    """Assign an IDP group to a role (enterprise or organization)."""
    return client.post(
        f"{_members_idp_base(org_id, org_scoped)}/{quote(idp_group_name, safe='')}",
        json={"role_id": role_id},
    )


def update_idp_group(
    idp_group_name: str,
    role_id: str,
    org_id: Optional[str] = None,
    org_scoped: bool = False,
):
    """Update an IDP group's role assignment (enterprise or organization)."""
    return client.patch(
        f"{_members_idp_base(org_id, org_scoped)}/{quote(idp_group_name, safe='')}",
        json={"role_id": role_id},
    )


def delete_idp_group(
    idp_group_name: str,
    org_id: Optional[str] = None,
    org_scoped: bool = False,
):
    """Remove an IDP group role assignment (enterprise or organization)."""
    return client.delete(f"{_members_idp_base(org_id, org_scoped)}/{quote(idp_group_name, safe='')}")
