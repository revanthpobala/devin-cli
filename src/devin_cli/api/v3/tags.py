from typing import List, Optional
from urllib.parse import quote
from devin_cli.api.client import client, require_org_id


def _org_tags_base(org_id: Optional[str] = None) -> str:
    return f"enterprise/organizations/{require_org_id(org_id)}/tags"


def get_org_tags(org_id: Optional[str] = None):
    """Get allowed session tags for an organization."""
    return client.get(_org_tags_base(org_id))


def append_org_tags(tags: List[str], org_id: Optional[str] = None):
    """Append tags to the allowed session tags for an organization."""
    return client.post(_org_tags_base(org_id), json={"tags": tags})


def replace_org_tags(tags: List[str], org_id: Optional[str] = None):
    """Replace all allowed session tags for an organization."""
    return client.put(_org_tags_base(org_id), json={"tags": tags})


def clear_org_tags(org_id: Optional[str] = None):
    """Clear all allowed session tags for an organization."""
    return client.delete(_org_tags_base(org_id))


def remove_org_tag(tag: str, org_id: Optional[str] = None):
    """Remove a single tag from allowed tags for an organization."""
    return client.delete(f"{_org_tags_base(org_id)}/{quote(tag, safe='')}")


def get_default_tag(org_id: Optional[str] = None):
    """Get default tag for an organization."""
    return client.get(f"{_org_tags_base(org_id)}/default")


def set_default_tag(tag: str, org_id: Optional[str] = None):
    """Set default tag for an organization."""
    return client.put(f"{_org_tags_base(org_id)}/default", json={"tag": tag})


def clear_default_tag(org_id: Optional[str] = None):
    """Clear default tag for an organization."""
    return client.delete(f"{_org_tags_base(org_id)}/default")
