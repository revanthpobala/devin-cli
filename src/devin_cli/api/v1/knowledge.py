from devin_cli.api.client import client
from devin_cli.config import APIError

def list_knowledge():
    return client.get("knowledge")

def create_knowledge(
    name: str = None,
    body: str = None,
    trigger_description: str = None,
    parent_folder_id: str = None,
    pinned_repo: str = None,
    macro: str = None,
    title: str = None, # v3 fallback
    trigger: str = None, # v3 fallback
    **kwargs
):
    data = {
        "name": name or title,
        "body": body,
        "trigger_description": trigger_description or trigger or ""
    }
    if parent_folder_id:
        data["parent_folder_id"] = parent_folder_id
    if pinned_repo:
        data["pinned_repo"] = pinned_repo
    if macro:
        data["macro"] = macro
        
    return client.post("knowledge", json=data)

def update_knowledge(
    knowledge_id: str,
    name: str = None,
    body: str = None,
    trigger_description: str = None,
    parent_folder_id: str = None,
    pinned_repo: str = None,
    macro: str = None,
    title: str = None, # v3 fallback
    trigger: str = None, # v3 fallback
    **kwargs
):
    data = {}
    if name or title:
        data["name"] = name or title
    if body:
        data["body"] = body
    if trigger_description or trigger:
        data["trigger_description"] = trigger_description or trigger
    if parent_folder_id:
        data["parent_folder_id"] = parent_folder_id
    if pinned_repo:
        data["pinned_repo"] = pinned_repo
    if macro:
        data["macro"] = macro
        
    return client.put(f"knowledge/{knowledge_id}", json=data)

def get_knowledge(knowledge_id: str):
    """Fetch a single v1 knowledge note by scanning GET /v1/knowledge."""
    resp = list_knowledge()
    notes = resp.get("knowledge", []) if isinstance(resp, dict) else []
    for note in notes:
        if isinstance(note, dict) and (note.get("id") == knowledge_id or note.get("note_id") == knowledge_id):
            return note
    raise APIError(f"Knowledge note '{knowledge_id}' not found.", 404)

def delete_knowledge(knowledge_id: str):
    return client.delete(f"knowledge/{knowledge_id}")
