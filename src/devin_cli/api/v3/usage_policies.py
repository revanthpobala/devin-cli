from typing import Optional
from urllib.parse import quote
from devin_cli.api.client import clean_params, client, require_org_id


# --- Budgets ---


def list_budgets(after: Optional[str] = None, first: Optional[int] = None):
    """List usage policy budgets."""
    params = clean_params(after=after, first=first)
    return client.get("enterprise/usage-policies/budgets", params=params or None)


def create_budget(
    name: str,
    parent_budget_id: Optional[str] = None,
    cycle_acu_limit: Optional[int] = None,
    copy_parent_grants: Optional[bool] = None,
):
    """Create a usage policy budget."""
    data = clean_params(
        name=name,
        parent_budget_id=parent_budget_id,
        cycle_acu_limit=cycle_acu_limit,
        copy_parent_grants=copy_parent_grants,
    )
    return client.post("enterprise/usage-policies/budgets", json=data)


def update_budget(
    budget_id: str,
    name: Optional[str] = None,
    parent_budget_id: Optional[str] = None,
    cycle_acu_limit: Optional[int] = None,
    temporary_cycle_acu_limit: Optional[int] = None,
):
    """Update a usage policy budget."""
    data = clean_params(
        name=name,
        parent_budget_id=parent_budget_id,
        cycle_acu_limit=cycle_acu_limit,
        temporary_cycle_acu_limit=temporary_cycle_acu_limit,
    )
    return client.patch(f"enterprise/usage-policies/budgets/{budget_id}", json=data)


def link_org_to_budget(budget_id: str, org_id: Optional[str] = None):
    """Link an organization to a usage policy budget."""
    oid = require_org_id(org_id)
    return client.put(f"enterprise/usage-policies/budgets/{budget_id}/organizations/{oid}")


# --- Tiers & Mappings ---


def list_tiers(budget_id: str, after: Optional[str] = None, first: Optional[int] = None):
    """List tiers in a usage policy budget."""
    params = clean_params(after=after, first=first)
    return client.get(f"enterprise/usage-policies/budgets/{budget_id}/tiers", params=params or None)


def create_tier(
    budget_id: str,
    name: str,
    cycle_acu_limit: int,
    policy: str,
    max_limit: Optional[int] = None,
    priority: Optional[int] = None,
    fallback_tier_id: Optional[str] = None,
    is_service_user_default: Optional[bool] = None,
):
    """Create a tier in a usage policy budget."""
    data = clean_params(
        name=name,
        cycle_acu_limit=cycle_acu_limit,
        policy=policy,
        max_limit=max_limit,
        priority=priority,
        fallback_tier_id=fallback_tier_id,
        is_service_user_default=is_service_user_default,
    )
    return client.post(f"enterprise/usage-policies/budgets/{budget_id}/tiers", json=data)


def get_tier(tier_id: str):
    """Get a tier by ID."""
    return client.get(f"enterprise/usage-policies/tiers/{tier_id}")


def update_tier(
    tier_id: str,
    name: Optional[str] = None,
    is_default: Optional[bool] = None,
    cycle_acu_limit: Optional[int] = None,
    policy: Optional[str] = None,
    max_limit: Optional[int] = None,
    priority: Optional[int] = None,
    fallback_tier_id: Optional[str] = None,
    is_service_user_default: Optional[bool] = None,
):
    """Update a tier."""
    data = clean_params(
        name=name,
        is_default=is_default,
        cycle_acu_limit=cycle_acu_limit,
        policy=policy,
        max_limit=max_limit,
        priority=priority,
        fallback_tier_id=fallback_tier_id,
        is_service_user_default=is_service_user_default,
    )
    return client.patch(f"enterprise/usage-policies/tiers/{tier_id}", json=data)


def delete_tier(tier_id: str):
    """Delete a tier."""
    return client.delete(f"enterprise/usage-policies/tiers/{tier_id}")


def list_tier_users(tier_id: str, after: Optional[str] = None, first: Optional[int] = None):
    """List users assigned to a tier."""
    params = clean_params(after=after, first=first)
    return client.get(f"enterprise/usage-policies/tiers/{tier_id}/users", params=params or None)


def assign_user_to_tier(tier_id: str, user_id: str):
    """Assign a user to a tier."""
    return client.put(f"enterprise/usage-policies/tiers/{tier_id}/users/{user_id}")


def remove_user_from_tier(tier_id: str, user_id: str):
    """Remove a user from a tier."""
    return client.delete(f"enterprise/usage-policies/tiers/{tier_id}/users/{user_id}")


def list_idp_group_tier_mappings(
    budget_id: str,
    after: Optional[str] = None,
    first: Optional[int] = None,
    tier_id: Optional[str] = None,
):
    """List IdP group tier mappings for a budget."""
    params = clean_params(after=after, first=first, tier_id=tier_id)
    return client.get(
        f"enterprise/usage-policies/budgets/{budget_id}/idp-groups",
        params=params or None,
    )


def get_idp_group_tier_mapping(budget_id: str, idp_group_name: str):
    """Get an IdP group's tier mapping for a budget."""
    return client.get(f"enterprise/usage-policies/budgets/{budget_id}/idp-groups/{quote(idp_group_name, safe='')}")


def map_idp_group_to_tier(budget_id: str, idp_group_name: str, tier_id: str):
    """Map an IdP group to a tier."""
    return client.put(
        f"enterprise/usage-policies/budgets/{budget_id}/idp-groups/{quote(idp_group_name, safe='')}",
        json={"tier_id": tier_id},
    )


def unmap_idp_group_from_tier(budget_id: str, idp_group_name: str):
    """Unmap an IdP group from its tier."""
    return client.delete(f"enterprise/usage-policies/budgets/{budget_id}/idp-groups/{quote(idp_group_name, safe='')}")


def get_user_usage_policy(budget_id: str, user_id: str):
    """Get a user's effective usage policy in a budget."""
    return client.get(f"enterprise/usage-policies/budgets/{budget_id}/users/{user_id}")


def set_user_usage_override(
    budget_id: str,
    user_id: str,
    cycle_acu_limit: Optional[int] = None,
    kind: Optional[str] = None,
):
    """Set or clear a user's usage policy override in a budget."""
    data = clean_params(cycle_acu_limit=cycle_acu_limit, kind=kind)
    return client.patch(f"enterprise/usage-policies/budgets/{budget_id}/users/{user_id}", json=data)


# --- Limit-increase Requests ---


def list_limit_requests(
    budget_id: str,
    after: Optional[str] = None,
    first: Optional[int] = None,
    status: Optional[str] = None,
    user_id: Optional[str] = None,
):
    """List limit-increase requests for a budget."""
    params = clean_params(after=after, first=first, status=status, user_id=user_id)
    return client.get(
        f"enterprise/usage-policies/budgets/{budget_id}/requests",
        params=params or None,
    )


def get_limit_request(request_id: str):
    """Get a limit-increase request by ID."""
    return client.get(f"enterprise/usage-policies/requests/{request_id}")


def approve_limit_request(request_id: str, cycle_acu_limit: Optional[int] = None):
    """Approve a limit-increase request."""
    data = clean_params(cycle_acu_limit=cycle_acu_limit)
    return client.post(
        f"enterprise/usage-policies/requests/{request_id}/approve",
        json=data or None,
    )


def deny_limit_request(request_id: str):
    """Deny a limit-increase request."""
    return client.post(f"enterprise/usage-policies/requests/{request_id}/deny")
