from typing import Optional
from devin_cli.api.client import clean_params, client, require_org_id


def _violation_params(
    first: int = 100,
    after: Optional[str] = None,
    order: Optional[str] = None,
    time_before: Optional[str] = None,
    time_after: Optional[str] = None,
    session_id: Optional[str] = None,
    guardrail_id: Optional[str] = None,
):
    return clean_params(
        first=first,
        after=after,
        order=order,
        time_before=time_before,
        time_after=time_after,
        session_id=session_id,
        guardrail_id=guardrail_id,
    )


def list_guardrail_violations(
    limit: int = 100,
    first: Optional[int] = None,
    after: Optional[str] = None,
    order: Optional[str] = None,
    time_before: Optional[str] = None,
    time_after: Optional[str] = None,
    session_id: Optional[str] = None,
    guardrail_id: Optional[str] = None,
):
    """List enterprise guardrail violations."""
    params = _violation_params(
        first=first if first is not None else limit,
        after=after,
        order=order,
        time_before=time_before,
        time_after=time_after,
        session_id=session_id,
        guardrail_id=guardrail_id,
    )
    return client.get("v3beta1/enterprise/guardrail-violations", params=params)


def list_org_guardrail_violations(
    org_id: Optional[str] = None,
    limit: int = 100,
    first: Optional[int] = None,
    after: Optional[str] = None,
    order: Optional[str] = None,
    time_before: Optional[str] = None,
    time_after: Optional[str] = None,
    session_id: Optional[str] = None,
    guardrail_id: Optional[str] = None,
):
    """List organization guardrail violations."""
    oid = require_org_id(org_id)
    params = _violation_params(
        first=first if first is not None else limit,
        after=after,
        order=order,
        time_before=time_before,
        time_after=time_after,
        session_id=session_id,
        guardrail_id=guardrail_id,
    )
    return client.get(f"v3beta1/enterprise/organizations/{oid}/guardrail-violations", params=params)
