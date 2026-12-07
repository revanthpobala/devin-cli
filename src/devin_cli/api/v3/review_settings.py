from typing import Any, Dict, List, Optional
from devin_cli.api.client import clean_params, client


# --- Organization Review Settings ---


def list_default_reviewer_triggers(
    after: Optional[str] = None,
    first: Optional[int] = None,
    kind: Optional[str] = None,
):
    """List default reviewer triggers for the organization."""
    params = clean_params(after=after, first=first, kind=kind)
    return client.get("v3beta1/review-settings/default-reviewer/triggers", params=params or None)


def update_default_reviewer_triggers(
    upserts: Optional[List[Dict[str, Any]]] = None,
    deletes: Optional[List[Dict[str, Any]]] = None,
):
    """Create, replace, or delete default reviewer triggers."""
    data = clean_params(upserts=upserts, deletes=deletes)
    return client.patch("v3beta1/review-settings/default-reviewer/triggers", json=data)


def list_trigger_scopes(
    after: Optional[str] = None,
    first: Optional[int] = None,
    search: Optional[str] = None,
):
    """List scopes the caller can attach Review triggers to."""
    params = clean_params(after=after, first=first, search=search)
    return client.get("v3beta1/review-settings/trigger-scopes", params=params or None)


# --- Enterprise & Org Review Billing Rules ---


def _billing_rules_base(org_id: Optional[str] = None) -> str:
    if org_id:
        return f"v3beta1/enterprise/organizations/{org_id}/review-settings/repo-billing-rules"
    return "v3beta1/enterprise/review-settings/repo-billing-rules"


def list_repo_billing_rules(
    after: Optional[str] = None,
    first: Optional[int] = None,
    org_id: Optional[str] = None,
):
    """List exact-repository Review billing rules (enterprise or org)."""
    params = clean_params(after=after, first=first)
    return client.get(_billing_rules_base(org_id), params=params or None)


def set_repo_billing_rule(
    repository: str,
    bill_to: str,
    org_id: Optional[str] = None,
):
    """Set a repository's Review billing rule (enterprise or org)."""
    return client.put(
        _billing_rules_base(org_id),
        json={"repository": repository, "bill_to": bill_to},
    )


def delete_repo_billing_rule(rule_id: str, org_id: Optional[str] = None):
    """Delete a repository's Review billing rule (enterprise or org)."""
    return client.delete(f"{_billing_rules_base(org_id)}/{rule_id}")
