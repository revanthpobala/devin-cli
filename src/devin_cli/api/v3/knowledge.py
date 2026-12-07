from typing import Optional
from devin_cli.api.client import clean_params, client


def _note_payload(
    name: Optional[str] = None,
    body: Optional[str] = None,
    trigger: Optional[str] = None,
    pinned_repo: Optional[str] = None,
    folder_id: Optional[str] = None,
    is_enabled: Optional[bool] = None,
):
    return clean_params(
        name=name,
        body=body,
        trigger=trigger,
        pinned_repo=pinned_repo,
        folder_id=folder_id,
        is_enabled=is_enabled,
    )


# --- Organization-scoped Knowledge ---


def list_knowledge_folders():
    """Get knowledge folder structure with note counts for the organization."""
    return client.get("knowledge/folders")


def list_knowledge(
    after: Optional[str] = None,
    first: Optional[int] = None,
    search: Optional[str] = None,
    folder_path: Optional[str] = None,
    pinned_repo: Optional[str] = None,
):
    """List organization-level knowledge notes."""
    params = clean_params(
        after=after,
        first=first,
        search=search,
        folder_path=folder_path,
        pinned_repo=pinned_repo,
    )
    return client.get("knowledge/notes", params=params or None)


def create_knowledge(
    title: Optional[str] = None,
    body: Optional[str] = None,
    name: Optional[str] = None,
    trigger: str = "",
    trigger_description: str = "",
    pinned_repo: Optional[str] = None,
    folder_id: Optional[str] = None,
    is_enabled: Optional[bool] = None,
    **kwargs,
):
    """Create an organization-level knowledge note."""
    data = _note_payload(
        name=name or title,
        body=body,
        trigger=trigger or trigger_description or "",
        pinned_repo=pinned_repo,
        folder_id=folder_id,
        is_enabled=is_enabled,
    )
    return client.post("knowledge/notes", json=data)


def get_knowledge(note_id: str):
    """Get an organization-level knowledge note by ID."""
    return client.get(f"knowledge/notes/{note_id}")


def update_knowledge(
    note_id: str,
    title: Optional[str] = None,
    body: Optional[str] = None,
    trigger: Optional[str] = None,
    name: Optional[str] = None,
    trigger_description: Optional[str] = None,
    pinned_repo: Optional[str] = None,
    folder_id: Optional[str] = None,
    is_enabled: Optional[bool] = None,
    **kwargs,
):
    """Update an organization-level knowledge note (PUT requires name, body, and trigger)."""
    resolved_name = name or title
    resolved_trigger = trigger if trigger is not None else trigger_description
    if resolved_name is None or body is None or resolved_trigger is None:
        existing = get_knowledge(note_id)
        if resolved_name is None:
            resolved_name = existing.get("name", "")
        if body is None:
            body = existing.get("body", "")
        if resolved_trigger is None:
            resolved_trigger = existing.get("trigger", "")
        if pinned_repo is None:
            pinned_repo = existing.get("pinned_repo")
        if folder_id is None:
            folder_id = existing.get("folder_id")
        if is_enabled is None:
            is_enabled = existing.get("is_enabled")

    data = _note_payload(
        name=resolved_name,
        body=body,
        trigger=resolved_trigger,
        pinned_repo=pinned_repo,
        folder_id=folder_id,
        is_enabled=is_enabled,
    )
    return client.put(f"knowledge/notes/{note_id}", json=data)


def delete_knowledge(note_id: str):
    """Delete an organization-level knowledge note."""
    return client.delete(f"knowledge/notes/{note_id}")


# --- Enterprise-scoped Knowledge ---


def list_enterprise_knowledge_folders():
    """Get enterprise knowledge folder structure with note counts."""
    return client.get("enterprise/knowledge/folders")


def list_enterprise_knowledge(
    after: Optional[str] = None,
    first: Optional[int] = None,
    access_type: Optional[str] = None,
    search: Optional[str] = None,
    folder_path: Optional[str] = None,
    pinned_repo: Optional[str] = None,
):
    """List enterprise-level knowledge notes."""
    params = clean_params(
        after=after,
        first=first,
        access_type=access_type,
        search=search,
        folder_path=folder_path,
        pinned_repo=pinned_repo,
    )
    return client.get("enterprise/knowledge/notes", params=params or None)


def create_enterprise_knowledge(
    name: str,
    body: str,
    trigger: str = "",
    pinned_repo: Optional[str] = None,
    folder_id: Optional[str] = None,
    is_enabled: Optional[bool] = None,
):
    """Create an enterprise-level knowledge note."""
    data = _note_payload(
        name=name,
        body=body,
        trigger=trigger,
        pinned_repo=pinned_repo,
        folder_id=folder_id,
        is_enabled=is_enabled,
    )
    return client.post("enterprise/knowledge/notes", json=data)


def get_enterprise_knowledge(note_id: str):
    """Get an enterprise knowledge note by ID."""
    return client.get(f"enterprise/knowledge/notes/{note_id}")


def update_enterprise_knowledge(
    note_id: str,
    name: Optional[str] = None,
    body: Optional[str] = None,
    trigger: Optional[str] = None,
    pinned_repo: Optional[str] = None,
    folder_id: Optional[str] = None,
    is_enabled: Optional[bool] = None,
):
    """Update an enterprise knowledge note (PUT requires name, body, and trigger)."""
    if name is None or body is None or trigger is None:
        existing = get_enterprise_knowledge(note_id)
        if name is None:
            name = existing.get("name", "")
        if body is None:
            body = existing.get("body", "")
        if trigger is None:
            trigger = existing.get("trigger", "")
        if pinned_repo is None:
            pinned_repo = existing.get("pinned_repo")
        if folder_id is None:
            folder_id = existing.get("folder_id")
        if is_enabled is None:
            is_enabled = existing.get("is_enabled")

    data = _note_payload(
        name=name,
        body=body,
        trigger=trigger,
        pinned_repo=pinned_repo,
        folder_id=folder_id,
        is_enabled=is_enabled,
    )
    return client.put(f"enterprise/knowledge/notes/{note_id}", json=data)


def delete_enterprise_knowledge(note_id: str):
    """Delete an enterprise knowledge note."""
    return client.delete(f"enterprise/knowledge/notes/{note_id}")
