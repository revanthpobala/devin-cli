from typing import Any, Dict, List, Optional
from devin_cli.api.client import clean_params, client


def list_automations(
    after: Optional[str] = None,
    first: Optional[int] = None,
    search: Optional[str] = None,
    creator_id: Optional[str] = None,
    enabled: Optional[bool] = None,
    event_type: Optional[str] = None,
    agent_types: Optional[List[str]] = None,
):
    """List organization automations."""
    params = clean_params(
        after=after,
        first=first,
        search=search,
        creator_id=creator_id,
        enabled=enabled,
        event_type=event_type,
        agent_types=agent_types,
    )
    return client.get("automations", params=params or None)


def create_automation(
    name: str,
    triggers: List[Dict[str, Any]],
    actions: List[Dict[str, Any]],
    run_as: Dict[str, Any],
    enabled: Optional[bool] = None,
    notifications: Optional[Dict[str, Any]] = None,
    tools: Optional[Dict[str, Any]] = None,
    metadata: Optional[Dict[str, Any]] = None,
    limits: Optional[Dict[str, Any]] = None,
    concurrency: Optional[Dict[str, Any]] = None,
    session_settings: Optional[Dict[str, Any]] = None,
    security_profile: Optional[Dict[str, Any]] = None,
    slack_reply_access: Optional[Dict[str, Any]] = None,
    teams_reply_access: Optional[Dict[str, Any]] = None,
    template_id: Optional[str] = None,
    script_check: Optional[Dict[str, Any]] = None,
    llm_check: Optional[Dict[str, Any]] = None,
):
    """Create an automation."""
    data = clean_params(
        name=name,
        triggers=triggers,
        actions=actions,
        run_as=run_as,
        enabled=enabled,
        notifications=notifications,
        tools=tools,
        metadata=metadata,
        limits=limits,
        concurrency=concurrency,
        session_settings=session_settings,
        security_profile=security_profile,
        slack_reply_access=slack_reply_access,
        teams_reply_access=teams_reply_access,
        template_id=template_id,
        script_check=script_check,
        llm_check=llm_check,
    )
    return client.post("automations", json=data)


def get_automation_schemas(security_profile_id: Optional[str] = None):
    """Get automation event schemas."""
    params = clean_params(security_profile_id=security_profile_id)
    return client.get("automations/schemas", params=params or None)


def list_automation_templates():
    """List automation templates."""
    return client.get("automations/templates")


def get_automation(automation_id: str):
    """Get a single automation by ID."""
    return client.get(f"automations/{automation_id}")


def update_automation(
    automation_id: str,
    name: Optional[str] = None,
    triggers: Optional[List[Dict[str, Any]]] = None,
    actions: Optional[List[Dict[str, Any]]] = None,
    enabled: Optional[bool] = None,
    notifications: Optional[Dict[str, Any]] = None,
    tools: Optional[Dict[str, Any]] = None,
    metadata: Optional[Dict[str, Any]] = None,
    limits: Optional[Dict[str, Any]] = None,
    concurrency: Optional[Dict[str, Any]] = None,
    session_settings: Optional[Dict[str, Any]] = None,
    security_profile: Optional[Dict[str, Any]] = None,
    run_as: Optional[Dict[str, Any]] = None,
    slack_reply_access: Optional[Dict[str, Any]] = None,
    teams_reply_access: Optional[Dict[str, Any]] = None,
    script_check: Optional[Dict[str, Any]] = None,
    llm_check: Optional[Dict[str, Any]] = None,
):
    """Update an automation."""
    data = clean_params(
        name=name,
        triggers=triggers,
        actions=actions,
        enabled=enabled,
        notifications=notifications,
        tools=tools,
        metadata=metadata,
        limits=limits,
        concurrency=concurrency,
        session_settings=session_settings,
        security_profile=security_profile,
        run_as=run_as,
        slack_reply_access=slack_reply_access,
        teams_reply_access=teams_reply_access,
        script_check=script_check,
        llm_check=llm_check,
    )
    return client.patch(f"automations/{automation_id}", json=data)


def delete_automation(automation_id: str):
    """Delete an automation."""
    return client.delete(f"automations/{automation_id}")
