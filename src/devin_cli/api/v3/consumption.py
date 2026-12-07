from typing import Optional
from devin_cli.api.client import clean_params, client


def _time_params(time_before: Optional[str] = None, time_after: Optional[str] = None, **extra):
    return clean_params(time_before=time_before, time_after=time_after, **extra) or None


# --- Enterprise Consumption ---


def list_consumption_cycles(after: Optional[str] = None, first: Optional[int] = None):
    """List enterprise consumption cycles."""
    params = clean_params(after=after, first=first)
    return client.get("enterprise/consumption/cycles", params=params or None)


def get_daily_consumption_breakdown(time_before: Optional[str] = None, time_after: Optional[str] = None):
    """Get enterprise daily ACU consumption breakdown."""
    return client.get("enterprise/consumption/daily", params=_time_params(time_before, time_after))


def get_org_daily_consumption(
    org_id: str,
    time_before: Optional[str] = None,
    time_after: Optional[str] = None,
):
    """Get daily ACU consumption for a specific organization."""
    return client.get(
        f"enterprise/consumption/daily/organizations/{org_id}",
        params=_time_params(time_before, time_after),
    )


def get_service_user_consumption(
    service_user_id: str,
    time_before: Optional[str] = None,
    time_after: Optional[str] = None,
):
    """Get daily ACU consumption for a service user (enterprise scope)."""
    return client.get(
        f"enterprise/consumption/daily/service-users/{service_user_id}",
        params=_time_params(time_before, time_after),
    )


def list_sessions_daily_consumption(
    time_before: str,
    time_after: str,
    after: Optional[str] = None,
    first: Optional[int] = None,
):
    """List daily ACU consumption across sessions (enterprise scope)."""
    params = clean_params(time_before=time_before, time_after=time_after, after=after, first=first)
    return client.get("enterprise/consumption/daily/sessions", params=params)


def get_session_consumption(
    session_id: str,
    time_before: Optional[str] = None,
    time_after: Optional[str] = None,
):
    """Get daily ACU consumption for a specific session (enterprise scope)."""
    return client.get(
        f"enterprise/consumption/daily/sessions/{session_id}",
        params=_time_params(time_before, time_after),
    )


def get_user_daily_consumption(
    user_id: str,
    time_before: Optional[str] = None,
    time_after: Optional[str] = None,
):
    """Get daily ACU consumption for a specific user (enterprise scope)."""
    return client.get(
        f"enterprise/consumption/daily/users/{user_id}",
        params=_time_params(time_before, time_after),
    )


# --- Organization-scoped Consumption ---


def get_org_scoped_daily_consumption(time_before: Optional[str] = None, time_after: Optional[str] = None):
    """Get daily ACU consumption for the configured organization."""
    return client.get("consumption/daily", params=_time_params(time_before, time_after))


def get_org_service_user_consumption(
    service_user_id: str,
    time_before: Optional[str] = None,
    time_after: Optional[str] = None,
):
    """Get daily ACU consumption for a service user within the configured organization."""
    return client.get(
        f"consumption/daily/service-users/{service_user_id}",
        params=_time_params(time_before, time_after),
    )


def get_org_session_consumption(
    session_id: str,
    time_before: Optional[str] = None,
    time_after: Optional[str] = None,
):
    """Get daily ACU consumption for a session within the configured organization."""
    return client.get(
        f"consumption/daily/sessions/{session_id}",
        params=_time_params(time_before, time_after),
    )


def get_org_user_daily_consumption(
    user_id: str,
    time_before: Optional[str] = None,
    time_after: Optional[str] = None,
):
    """Get daily ACU consumption for a user within the configured organization."""
    return client.get(
        f"consumption/daily/users/{user_id}",
        params=_time_params(time_before, time_after),
    )


# --- Devin ACU Limits ---


def get_acu_limits(after: Optional[str] = None, first: Optional[int] = None):
    """Get Devin ACU limits across the enterprise."""
    params = clean_params(after=after, first=first)
    return client.get("enterprise/consumption/acu-limits/devin", params=params or None)


def set_org_acu_limit(org_id: str, cycle_acu_limit: int):
    """Set org-level Devin cycle ACU limit."""
    return client.put(
        f"enterprise/consumption/acu-limits/devin/organizations/{org_id}",
        json={"cycle_acu_limit": cycle_acu_limit},
    )


def delete_org_acu_limit(org_id: str):
    """Delete org-level Devin ACU limit."""
    return client.delete(f"enterprise/consumption/acu-limits/devin/organizations/{org_id}")
