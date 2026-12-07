from typing import Any, Dict, List, Optional
from urllib.parse import quote
from devin_cli.api.client import clean_params, client


def _plugins_prefix(enterprise: bool = False) -> str:
    return "v3beta1/enterprise" if enterprise else "v3beta1"


def list_bundles(
    after: Optional[str] = None,
    first: Optional[int] = None,
    enterprise: bool = False,
):
    """List uploaded managed plugin bundles."""
    params = clean_params(after=after, first=first)
    return client.get(f"{_plugins_prefix(enterprise)}/managed-plugins/bundles", params=params or None)


def list_bundle_skills(
    bundle_id: str,
    after: Optional[str] = None,
    first: Optional[int] = None,
    enterprise: bool = False,
):
    """List skills of an uploaded managed plugin bundle."""
    params = clean_params(after=after, first=first)
    return client.get(
        f"{_plugins_prefix(enterprise)}/managed-plugins/bundles/{bundle_id}/skills",
        params=params or None,
    )


def get_bundle_skill(bundle_id: str, skill_name: str, enterprise: bool = False):
    """Get a skill of an uploaded managed plugin bundle."""
    return client.get(
        f"{_plugins_prefix(enterprise)}/managed-plugins/bundles/{bundle_id}/skills/{quote(skill_name, safe='')}"
    )


def put_bundle_skill(
    bundle_id: str,
    skill_name: str,
    content: str,
    revision_token: Optional[str] = None,
    enterprise: bool = False,
):
    """Create or replace a skill of an uploaded managed plugin bundle."""
    data = clean_params(content=content, revision_token=revision_token)
    return client.put(
        f"{_plugins_prefix(enterprise)}/managed-plugins/bundles/{bundle_id}/skills/{quote(skill_name, safe='')}",
        json=data,
    )


def delete_bundle_skill(
    bundle_id: str,
    skill_name: str,
    revision_token: Optional[str] = None,
    enterprise: bool = False,
):
    """Delete a skill of an uploaded managed plugin bundle."""
    params = clean_params(revision_token=revision_token)
    return client.delete(
        f"{_plugins_prefix(enterprise)}/managed-plugins/bundles/{bundle_id}/skills/{quote(skill_name, safe='')}",
        params=params or None,
    )


def upload_plugin(
    files: List[Dict[str, Any]],
    revision_token: Optional[str] = None,
    enterprise: bool = False,
):
    """Upload or replace a managed plugin."""
    data = clean_params(files=files, revision_token=revision_token)
    return client.put(f"{_plugins_prefix(enterprise)}/plugins/uploads", json=data)
