from typing import Optional
from devin_cli.api.client import clean_params, client, require_org_id


def _audit_params(
    first: int = 100,
    after: Optional[str] = None,
    order: Optional[str] = "desc",
    time_before: Optional[str] = None,
    time_after: Optional[str] = None,
    action: Optional[str] = None,
):
    return clean_params(
        first=first,
        after=after,
        order=order,
        time_before=time_before,
        time_after=time_after,
        action=action,
    )


def list_audit_logs(
    limit: int = 100,
    first: Optional[int] = None,
    after: Optional[str] = None,
    order: Optional[str] = "desc",
    time_before: Optional[str] = None,
    time_after: Optional[str] = None,
    action: Optional[str] = None,
):
    """List enterprise audit logs."""
    params = _audit_params(
        first=first if first is not None else limit,
        after=after,
        order=order,
        time_before=time_before,
        time_after=time_after,
        action=action,
    )
    return client.get("enterprise/audit-logs", params=params)


def list_org_audit_logs(
    org_id: Optional[str] = None,
    limit: int = 100,
    first: Optional[int] = None,
    after: Optional[str] = None,
    order: Optional[str] = "desc",
    time_before: Optional[str] = None,
    time_after: Optional[str] = None,
    action: Optional[str] = None,
):
    """List organization audit logs via enterprise API."""
    oid = require_org_id(org_id)
    params = _audit_params(
        first=first if first is not None else limit,
        after=after,
        order=order,
        time_before=time_before,
        time_after=time_after,
        action=action,
    )
    return client.get(f"enterprise/organizations/{oid}/audit-logs", params=params)
