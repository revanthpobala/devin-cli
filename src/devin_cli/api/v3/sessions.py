from typing import Any, Dict, List, Optional
from devin_cli.api.client import APIError, clean_params, client, parse_json_value


def _session_filters(
    first: Optional[int] = None,
    after: Optional[str] = None,
    session_ids: Optional[List[str]] = None,
    created_after: Optional[str] = None,
    created_before: Optional[str] = None,
    updated_after: Optional[str] = None,
    updated_before: Optional[str] = None,
    tags: Optional[List[str]] = None,
    playbook_id: Optional[str] = None,
    skills: Optional[List[str]] = None,
    origins: Optional[List[str]] = None,
    schedule_id: Optional[str] = None,
    user_ids: Optional[List[str]] = None,
    service_user_ids: Optional[List[str]] = None,
    repo_names: Optional[List[str]] = None,
    category: Optional[str] = None,
    is_archived: Optional[bool] = None,
    automation_ids: Optional[List[str]] = None,
    parent_session_id: Optional[str] = None,
    **extra: Any,
) -> Dict[str, Any]:
    return clean_params(
        first=first,
        after=after,
        session_ids=session_ids,
        created_after=created_after,
        created_before=created_before,
        updated_after=updated_after,
        updated_before=updated_before,
        tags=tags,
        playbook_id=playbook_id,
        skills=skills,
        origins=origins,
        schedule_id=schedule_id,
        user_ids=user_ids,
        service_user_ids=service_user_ids,
        repo_names=repo_names,
        category=category,
        is_archived=is_archived,
        automation_ids=automation_ids,
        parent_session_id=parent_session_id,
        **extra,
    )


def _enterprise_org_params(org_id: Optional[str] = None, **extra: Any) -> Dict[str, Any]:
    return clean_params(org_id=org_id, **extra)


# --- Organization-scoped sessions ---


def list_sessions(
    limit: int = 100,
    first: Optional[int] = None,
    after: Optional[str] = None,
    devin_id: Optional[str] = None,
    **filters: Any,
):
    """List organization sessions."""
    page_size = first if first is not None else limit
    params = _session_filters(first=page_size, after=after, devin_id=devin_id, **filters)
    return client.get("sessions", params=params)


def create_session(
    prompt: str,
    devin_mode: Optional[str] = None,
    advanced_mode: Optional[str] = None,
    platform: Optional[str] = None,
    resumable: Optional[bool] = None,
    structured_output_required: Optional[bool] = None,
    attachment_urls: Optional[List[str]] = None,
    bypass_approval: Optional[bool] = None,
    knowledge_ids: Optional[List[str]] = None,
    max_acu_limit: Optional[int] = None,
    playbook_id: Optional[str] = None,
    child_playbook_id: Optional[str] = None,
    repos: Optional[List[str]] = None,
    secret_ids: Optional[List[str]] = None,
    session_links: Optional[List[str]] = None,
    session_secrets: Optional[List[dict]] = None,
    tags: Optional[List[str]] = None,
    title: Optional[str] = None,
    create_as_user_id: Optional[str] = None,
    structured_output_schema: Optional[Any] = None,
    security_profile: Optional[Dict[str, Any]] = None,
    memory_enabled: Optional[bool] = None,
    devin_id: Optional[str] = None,
):
    """Create a new organization Devin session."""
    data = clean_params(
        prompt=prompt,
        title=title,
        tags=tags,
        max_acu_limit=max_acu_limit,
        playbook_id=playbook_id,
        knowledge_ids=knowledge_ids,
        secret_ids=secret_ids,
        session_secrets=session_secrets,
        repos=repos,
        attachment_urls=attachment_urls,
        create_as_user_id=create_as_user_id,
        child_playbook_id=child_playbook_id,
        session_links=session_links,
        bypass_approval=bypass_approval if bypass_approval else None,
        security_profile=security_profile,
        structured_output_schema=parse_json_value(structured_output_schema)
        if structured_output_schema is not None
        else None,
        structured_output_required=structured_output_required,
        resumable=resumable,
        memory_enabled=memory_enabled,
        platform=platform,
        devin_mode=devin_mode or advanced_mode,
    )
    params = clean_params(devin_id=devin_id)
    return client.post("sessions", json=data, params=params or None)


def get_session(session_id: str):
    """Get details for an organization session."""
    try:
        return client.get(f"sessions/{session_id}")
    except APIError as e:
        if e.status_code in (403, 404):
            res = client.get("sessions", params={"session_ids": [session_id]})
            items = res.get("items", [])
            if items:
                return items[0]
            raise
        raise


def get_session_messages(session_id: str, limit: int = 100, first: Optional[int] = None, after: Optional[str] = None):
    """List messages for an organization session."""
    params = clean_params(first=first if first is not None else limit, after=after)
    return client.get(f"sessions/{session_id}/messages", params=params)


def send_message(
    session_id: str,
    message: str,
    message_as_user_id: Optional[str] = None,
    attachment_urls: Optional[List[str]] = None,
):
    """Send a message to an organization session."""
    data = clean_params(
        message=message,
        message_as_user_id=message_as_user_id,
        attachment_urls=attachment_urls,
    )
    return client.post(f"sessions/{session_id}/messages", json=data)


def get_session_attachments(session_id: str):
    """List attachments for an organization session."""
    return client.get(f"sessions/{session_id}/attachments")


def get_session_tags(session_id: str):
    """Get tags for an organization session."""
    return client.get(f"sessions/{session_id}/tags")


def update_session_tags(session_id: str, tags: List[str]):
    """Replace tags on an organization session."""
    return client.put(f"sessions/{session_id}/tags", json={"tags": tags})


def append_session_tags(session_id: str, tags: List[str]):
    """Append tags to an organization session."""
    return client.post(f"sessions/{session_id}/tags", json={"tags": tags})


def terminate_session(session_id: str, archive: Optional[bool] = None):
    """Terminate an organization session."""
    params = clean_params(archive=archive)
    return client.delete(f"sessions/{session_id}", params=params or None, timeout=15.0)


def sleep_session(session_id: str):
    """Put an active organization session to sleep."""
    return client.post(f"sessions/{session_id}/sleep")


def archive_session(session_id: str):
    """Archive an organization session."""
    return client.post(f"sessions/{session_id}/archive")


def unarchive_session(session_id: str):
    """Unarchive an organization session."""
    return client.post(f"sessions/{session_id}/unarchive")


def list_sessions_with_insights(
    limit: int = 100,
    first: Optional[int] = None,
    after: Optional[str] = None,
    devin_id: Optional[str] = None,
    **filters: Any,
):
    """List organization sessions with insights."""
    page_size = first if first is not None else limit
    params = _session_filters(first=page_size, after=after, devin_id=devin_id, **filters)
    return client.get("sessions/insights", params=params)


def get_session_insights(session_id: str):
    """Get insights for an organization session."""
    return client.get(f"sessions/{session_id}/insights")


def generate_session_insights(session_id: str):
    """Trigger insights generation for an organization session."""
    return client.post(f"sessions/{session_id}/insights/generate")


# --- Enterprise-scoped sessions ---


def list_enterprise_sessions(
    first: int = 100,
    after: Optional[str] = None,
    org_ids: Optional[List[str]] = None,
    include_deleted_orgs: Optional[bool] = None,
    **filters: Any,
):
    """List sessions across the enterprise account."""
    params = _session_filters(
        first=first,
        after=after,
        org_ids=org_ids,
        include_deleted_orgs=include_deleted_orgs,
        **filters,
    )
    return client.get("enterprise/sessions", params=params)


def list_enterprise_sessions_with_insights(
    first: int = 100,
    after: Optional[str] = None,
    org_ids: Optional[List[str]] = None,
    include_deleted_orgs: Optional[bool] = None,
    **filters: Any,
):
    """List enterprise sessions with insights."""
    params = _session_filters(
        first=first,
        after=after,
        org_ids=org_ids,
        include_deleted_orgs=include_deleted_orgs,
        **filters,
    )
    return client.get("enterprise/sessions/insights", params=params)


def get_enterprise_session(session_id: str, org_id: Optional[str] = None):
    """Get details for a session via the enterprise endpoint."""
    return client.get(f"enterprise/sessions/{session_id}", params=_enterprise_org_params(org_id) or None)


def get_enterprise_session_attachments(session_id: str, org_id: Optional[str] = None):
    """List attachments for a session via the enterprise endpoint."""
    return client.get(f"enterprise/sessions/{session_id}/attachments", params=_enterprise_org_params(org_id) or None)


def get_enterprise_session_insights(session_id: str, org_id: Optional[str] = None):
    """Get insights for a session via the enterprise endpoint."""
    return client.get(f"enterprise/sessions/{session_id}/insights", params=_enterprise_org_params(org_id) or None)


def generate_enterprise_session_insights(session_id: str, org_id: Optional[str] = None):
    """Generate insights for a session via the enterprise endpoint."""
    return client.post(f"enterprise/sessions/{session_id}/insights/generate", params=_enterprise_org_params(org_id) or None)


def get_enterprise_session_messages(
    session_id: str,
    first: int = 100,
    after: Optional[str] = None,
    org_id: Optional[str] = None,
):
    """List messages for a session via the enterprise endpoint."""
    params = _enterprise_org_params(org_id, first=first, after=after)
    return client.get(f"enterprise/sessions/{session_id}/messages", params=params)


def send_enterprise_message(
    session_id: str,
    message: str,
    message_as_user_id: Optional[str] = None,
    attachment_urls: Optional[List[str]] = None,
    org_id: Optional[str] = None,
):
    """Send a message to a session via the enterprise endpoint."""
    data = clean_params(
        message=message,
        message_as_user_id=message_as_user_id,
        attachment_urls=attachment_urls,
    )
    return client.post(
        f"enterprise/sessions/{session_id}/messages",
        json=data,
        params=_enterprise_org_params(org_id) or None,
    )


def get_enterprise_session_tags(session_id: str, org_id: Optional[str] = None):
    """Get tags for a session via the enterprise endpoint."""
    return client.get(f"enterprise/sessions/{session_id}/tags", params=_enterprise_org_params(org_id) or None)


def update_enterprise_session_tags(session_id: str, tags: List[str], org_id: Optional[str] = None):
    """Replace tags on a session via the enterprise endpoint."""
    return client.put(
        f"enterprise/sessions/{session_id}/tags",
        json={"tags": tags},
        params=_enterprise_org_params(org_id) or None,
    )


def append_enterprise_session_tags(session_id: str, tags: List[str], org_id: Optional[str] = None):
    """Append tags to a session via the enterprise endpoint."""
    return client.post(
        f"enterprise/sessions/{session_id}/tags",
        json={"tags": tags},
        params=_enterprise_org_params(org_id) or None,
    )
