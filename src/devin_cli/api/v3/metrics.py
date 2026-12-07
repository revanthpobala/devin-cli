from typing import List, Optional
from devin_cli.api.client import clean_params, client, require_org_id


def _metrics_base(enterprise: bool = True) -> str:
    return "enterprise/metrics" if enterprise else "metrics"


def get_active_users(
    time_after: str,
    time_before: str,
    org_ids: Optional[List[str]] = None,
    min_sessions: Optional[int] = None,
    min_searches: Optional[int] = None,
    enterprise: bool = True,
):
    """Get active users for custom date range."""
    params = clean_params(
        time_after=time_after,
        time_before=time_before,
        org_ids=org_ids if enterprise else None,
        min_sessions=min_sessions,
        min_searches=min_searches,
    )
    return client.get(f"{_metrics_base(enterprise)}/active-users", params=params)


def get_dau(
    time_after: str,
    time_before: str,
    org_ids: Optional[List[str]] = None,
    min_sessions: Optional[int] = None,
    min_searches: Optional[int] = None,
    enterprise: bool = True,
):
    """Get daily active users."""
    params = clean_params(
        time_after=time_after,
        time_before=time_before,
        org_ids=org_ids if enterprise else None,
        min_sessions=min_sessions,
        min_searches=min_searches,
    )
    return client.get(f"{_metrics_base(enterprise)}/dau", params=params)


def get_wau(
    time_after: str,
    time_before: str,
    org_ids: Optional[List[str]] = None,
    min_sessions: Optional[int] = None,
    min_searches: Optional[int] = None,
    enterprise: bool = True,
):
    """Get weekly active users."""
    params = clean_params(
        time_after=time_after,
        time_before=time_before,
        org_ids=org_ids if enterprise else None,
        min_sessions=min_sessions,
        min_searches=min_searches,
    )
    return client.get(f"{_metrics_base(enterprise)}/wau", params=params)


def get_mau(
    time_after: str,
    time_before: str,
    org_ids: Optional[List[str]] = None,
    min_sessions: Optional[int] = None,
    min_searches: Optional[int] = None,
    enterprise: bool = True,
):
    """Get monthly active users."""
    params = clean_params(
        time_after=time_after,
        time_before=time_before,
        org_ids=org_ids if enterprise else None,
        min_sessions=min_sessions,
        min_searches=min_searches,
    )
    return client.get(f"{_metrics_base(enterprise)}/mau", params=params)


def get_pr_metrics(
    time_after: str,
    time_before: str,
    user_ids: Optional[List[str]] = None,
    service_user_ids: Optional[List[str]] = None,
    org_ids: Optional[List[str]] = None,
    playbook_id: Optional[str] = None,
    enterprise: bool = True,
):
    """Get PR metrics."""
    params = clean_params(
        time_after=time_after,
        time_before=time_before,
        user_ids=user_ids,
        service_user_ids=service_user_ids,
        org_ids=org_ids if enterprise else None,
        playbook_id=playbook_id,
    )
    return client.get(f"{_metrics_base(enterprise)}/prs", params=params)


def get_search_metrics(
    time_after: str,
    time_before: str,
    org_ids: Optional[List[str]] = None,
    enterprise: bool = True,
):
    """Get search metrics."""
    params = clean_params(
        time_after=time_after,
        time_before=time_before,
        org_ids=org_ids if enterprise else None,
    )
    return client.get(f"{_metrics_base(enterprise)}/searches", params=params)


def get_session_metrics(
    time_after: str,
    time_before: str,
    user_ids: Optional[List[str]] = None,
    service_user_ids: Optional[List[str]] = None,
    org_ids: Optional[List[str]] = None,
    playbook_id: Optional[str] = None,
    enterprise: bool = True,
):
    """Get session metrics."""
    params = clean_params(
        time_after=time_after,
        time_before=time_before,
        user_ids=user_ids,
        service_user_ids=service_user_ids,
        org_ids=org_ids if enterprise else None,
        playbook_id=playbook_id,
    )
    return client.get(f"{_metrics_base(enterprise)}/sessions", params=params)


def get_sessions_by_category(
    time_after: str,
    time_before: str,
    org_ids: Optional[List[str]] = None,
):
    """Get enterprise session metrics grouped by category."""
    params = clean_params(time_after=time_after, time_before=time_before, org_ids=org_ids)
    return client.get("enterprise/metrics/sessions-by-category", params=params)


def get_usage_metrics(
    time_after: Optional[str] = None,
    time_before: Optional[str] = None,
    enterprise: bool = True,
    org_id: Optional[str] = None,
    enterprise_org: bool = False,
):
    """Get usage metrics (enterprise, org, or enterprise-org scope)."""
    params = clean_params(time_after=time_after, time_before=time_before)
    if enterprise_org:
        oid = require_org_id(org_id)
        path = f"enterprise/organizations/{oid}/metrics/usage"
    elif enterprise:
        path = "enterprise/metrics/usage"
    else:
        path = "metrics/usage"
    return client.get(path, params=params or None)
