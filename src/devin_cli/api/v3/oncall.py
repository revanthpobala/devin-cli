from typing import Any, Dict, List, Optional
from devin_cli.api.client import clean_params, client


def list_responders(after: Optional[str] = None, first: Optional[int] = None):
    """List oncall responders."""
    params = clean_params(after=after, first=first)
    return client.get("oncall/responders", params=params or None)


def create_responder(
    name: str,
    triggers: List[Dict[str, Any]],
    triage_issue_type: str,
    team_id: Optional[str] = None,
    pagerduty_connection_id: Optional[str] = None,
    runbook: Optional[Dict[str, Any]] = None,
    enabled: Optional[bool] = None,
    tools: Optional[Dict[str, Any]] = None,
    metadata: Optional[Dict[str, Any]] = None,
    limits: Optional[Dict[str, Any]] = None,
    session_settings: Optional[Dict[str, Any]] = None,
    session: Optional[Dict[str, Any]] = None,
    run_as: Optional[Dict[str, Any]] = None,
    slack_reply_access: Optional[Dict[str, Any]] = None,
    teams_reply_access: Optional[Dict[str, Any]] = None,
):
    """Create an oncall responder."""
    data = clean_params(
        name=name,
        triggers=triggers,
        triage_issue_type=triage_issue_type,
        team_id=team_id,
        pagerduty_connection_id=pagerduty_connection_id,
        runbook=runbook,
        enabled=enabled,
        tools=tools,
        metadata=metadata,
        limits=limits,
        session_settings=session_settings,
        session=session,
        run_as=run_as,
        slack_reply_access=slack_reply_access,
        teams_reply_access=teams_reply_access,
    )
    return client.post("oncall/responders", json=data)


def get_responder(responder_id: str):
    """Get an oncall responder by ID."""
    return client.get(f"oncall/responders/{responder_id}")


def update_responder(
    responder_id: str,
    name: Optional[str] = None,
    triggers: Optional[List[Dict[str, Any]]] = None,
    team_id: Optional[str] = None,
    pagerduty_connection_id: Optional[str] = None,
    runbook: Optional[Dict[str, Any]] = None,
    enabled: Optional[bool] = None,
    tools: Optional[Dict[str, Any]] = None,
    metadata: Optional[Dict[str, Any]] = None,
    limits: Optional[Dict[str, Any]] = None,
    session_settings: Optional[Dict[str, Any]] = None,
    session: Optional[Dict[str, Any]] = None,
    run_as: Optional[Dict[str, Any]] = None,
    slack_reply_access: Optional[Dict[str, Any]] = None,
    teams_reply_access: Optional[Dict[str, Any]] = None,
):
    """Update an oncall responder."""
    data = clean_params(
        name=name,
        triggers=triggers,
        team_id=team_id,
        pagerduty_connection_id=pagerduty_connection_id,
        runbook=runbook,
        enabled=enabled,
        tools=tools,
        metadata=metadata,
        limits=limits,
        session_settings=session_settings,
        session=session,
        run_as=run_as,
        slack_reply_access=slack_reply_access,
        teams_reply_access=teams_reply_access,
    )
    return client.patch(f"oncall/responders/{responder_id}", json=data)


def delete_responder(responder_id: str):
    """Delete an oncall responder."""
    return client.delete(f"oncall/responders/{responder_id}")


def get_oncall_schemas():
    """Get oncall trigger schemas and defaults."""
    return client.get("oncall/schemas")
