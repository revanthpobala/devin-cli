from typing import Any, Optional
from devin_cli.api.client import clean_params, client, parse_json_value


def _playbook_payload(
    title: str,
    body: str,
    macro: Optional[str] = None,
    structured_output_schema: Optional[Any] = None,
):
    return clean_params(
        title=title,
        body=body,
        macro=macro,
        structured_output_schema=parse_json_value(structured_output_schema)
        if structured_output_schema is not None
        else None,
    )


def _update_playbook_impl(
    prefix: str,
    playbook_id: str,
    title: Optional[str] = None,
    body: Optional[str] = None,
    macro: Optional[str] = None,
    structured_output_schema: Optional[Any] = None,
):
    if title is None or body is None:
        existing = client.get(f"{prefix}/{playbook_id}")
        if title is None:
            title = existing.get("title", "")
        if body is None:
            body = existing.get("body", "")
        if macro is None:
            macro = existing.get("macro")
        if structured_output_schema is None:
            structured_output_schema = existing.get("structured_output_schema")
    data = _playbook_payload(title=title, body=body, macro=macro, structured_output_schema=structured_output_schema)
    return client.put(f"{prefix}/{playbook_id}", json=data)


# --- Organization-scoped Playbooks ---


def list_playbooks(
    after: Optional[str] = None,
    first: Optional[int] = None,
    include_enterprise: Optional[bool] = None,
):
    """List organization-level playbooks."""
    params = clean_params(after=after, first=first, include_enterprise=include_enterprise)
    return client.get("playbooks", params=params or None)


def create_playbook(
    title: str,
    body: str,
    macro: Optional[str] = None,
    structured_output_schema: Optional[Any] = None,
):
    """Create an organization-level playbook."""
    data = _playbook_payload(title=title, body=body, macro=macro, structured_output_schema=structured_output_schema)
    return client.post("playbooks", json=data)


def get_playbook(playbook_id: str):
    """Get an organization- or enterprise-level playbook by ID."""
    return client.get(f"playbooks/{playbook_id}")


def update_playbook(
    playbook_id: str,
    title: Optional[str] = None,
    body: Optional[str] = None,
    macro: Optional[str] = None,
    structured_output_schema: Optional[Any] = None,
):
    """Update an organization-level playbook."""
    return _update_playbook_impl("playbooks", playbook_id, title, body, macro, structured_output_schema)


def delete_playbook(playbook_id: str):
    """Delete an organization-level playbook."""
    return client.delete(f"playbooks/{playbook_id}")


# --- Enterprise-scoped Playbooks ---


def list_enterprise_playbooks(after: Optional[str] = None, first: Optional[int] = None):
    """List all enterprise playbooks."""
    params = clean_params(after=after, first=first)
    return client.get("enterprise/playbooks", params=params or None)


def create_enterprise_playbook(
    title: str,
    body: str,
    macro: Optional[str] = None,
    structured_output_schema: Optional[Any] = None,
):
    """Create an enterprise-level playbook."""
    data = _playbook_payload(title=title, body=body, macro=macro, structured_output_schema=structured_output_schema)
    return client.post("enterprise/playbooks", json=data)


def get_enterprise_playbook(playbook_id: str):
    """Get an enterprise playbook by ID."""
    return client.get(f"enterprise/playbooks/{playbook_id}")


def update_enterprise_playbook(
    playbook_id: str,
    title: Optional[str] = None,
    body: Optional[str] = None,
    macro: Optional[str] = None,
    structured_output_schema: Optional[Any] = None,
):
    """Update an enterprise playbook."""
    return _update_playbook_impl("enterprise/playbooks", playbook_id, title, body, macro, structured_output_schema)


def delete_enterprise_playbook(playbook_id: str):
    """Delete an enterprise playbook."""
    return client.delete(f"enterprise/playbooks/{playbook_id}")
