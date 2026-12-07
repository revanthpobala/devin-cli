from typing import Any, Dict, List, Optional, Union
from urllib.parse import quote
from devin_cli.api.client import clean_params, client, require_org_id


def list_repositories(
    limit: int = 100,
    first: Optional[int] = None,
    after: Optional[str] = None,
    filter_name: Optional[str] = None,
    only_repo_paths: Optional[List[str]] = None,
    exclude_repo_paths: Optional[List[str]] = None,
    provider_repository_id: Optional[str] = None,
    load_indexing_status: Optional[bool] = None,
):
    """List repositories available to the organization."""
    params = clean_params(
        first=first if first is not None else limit,
        after=after,
        filter_name=filter_name,
        only_repo_paths=only_repo_paths,
        exclude_repo_paths=exclude_repo_paths,
        provider_repository_id=provider_repository_id,
        load_indexing_status=load_indexing_status,
    )
    return client.get("repositories", params=params)


def list_indexed_repositories(
    after: Optional[str] = None,
    first: Optional[int] = None,
    filter_name: Optional[str] = None,
):
    """List indexed repositories for the organization."""
    params = clean_params(after=after, first=first, filter_name=filter_name)
    return client.get("repositories/indexing", params=params or None)


def get_indexing_status(repository_path: str):
    """Get indexing status for a repository (owner/repo)."""
    return client.get(f"repositories/{quote(repository_path, safe='/')}/indexing")


def index_repository(
    repository_path: str,
    branch_names: Optional[List[str]] = None,
    branch_name: Optional[str] = None,
):
    """Index a single repository and optional branches."""
    branches = branch_names or ([branch_name] if branch_name else None)
    data = clean_params(branch_names=branches)
    return client.put(f"repositories/{quote(repository_path, safe='/')}/indexing", json=data or None)


def index_repositories_bulk(repositories: List[Union[str, Dict[str, Any]]]):
    """Bulk index repositories."""
    formatted = [
        {"repository_path": r} if isinstance(r, str) else r
        for r in repositories
    ]
    return client.put("repositories/indexing", json={"repositories": formatted})


def remove_from_indexing(repository_path: str):
    """Remove a repository from indexing."""
    return client.delete(f"repositories/{quote(repository_path, safe='/')}/indexing")


def remove_branch_from_indexing(repository_path: str, branch_name: str):
    """Remove a single branch from repository indexing."""
    return client.delete(
        f"repositories/{quote(repository_path, safe='/')}/indexing/branches/{quote(branch_name, safe='')}"
    )


def remove_from_indexing_bulk(repository_paths: List[str]):
    """Bulk remove repositories from indexing."""
    return client.delete("repositories/indexing", json={"repository_paths": repository_paths})


# --- Enterprise Git Connections ---


def list_git_connections(after: Optional[str] = None, first: Optional[int] = None):
    """List enterprise git provider connections."""
    params = clean_params(after=after, first=first)
    return client.get("enterprise/git-providers/connections", params=params or None)


def list_git_connection_repositories(
    connection_id: str,
    after: Optional[str] = None,
    first: Optional[int] = None,
    filter_name: Optional[str] = None,
):
    """List repositories for a specific git connection."""
    params = clean_params(after=after, first=first, filter_name=filter_name)
    return client.get(
        f"enterprise/git-providers/connections/{connection_id}/repositories",
        params=params or None,
    )


# --- Enterprise Org Git Permissions ---


def _git_perms_base(org_id: Optional[str] = None) -> str:
    return f"enterprise/organizations/{require_org_id(org_id)}/git-providers/permissions"


def list_git_permissions(
    org_id: Optional[str] = None,
    after: Optional[str] = None,
    first: Optional[int] = None,
):
    """List git permissions for an organization."""
    params = clean_params(after=after, first=first)
    return client.get(_git_perms_base(org_id), params=params or None)


def create_git_permission(
    permissions: Union[List[Dict[str, Any]], Dict[str, Any]],
    org_id: Optional[str] = None,
):
    """Add git permissions to an organization."""
    payload = permissions if isinstance(permissions, list) else [permissions]
    return client.post(_git_perms_base(org_id), json={"permissions": payload})


def replace_git_permissions(
    permissions: List[Dict[str, Any]],
    org_id: Optional[str] = None,
):
    """Replace all git permissions for an organization."""
    return client.put(_git_perms_base(org_id), json={"permissions": permissions})


def clear_git_permissions(org_id: Optional[str] = None):
    """Clear all git permissions for an organization."""
    return client.delete(_git_perms_base(org_id))


def update_git_permission(
    git_permission_id: str,
    read_only: Optional[bool] = None,
    org_id: Optional[str] = None,
):
    """Update a single git permission."""
    data = clean_params(read_only=read_only)
    return client.patch(f"{_git_perms_base(org_id)}/{git_permission_id}", json=data)


def delete_git_permission(
    org_id: Optional[str] = None,
    git_permission_id: Optional[str] = None,
):
    """Delete a single git permission (or clear all if git_permission_id is omitted)."""
    base = _git_perms_base(org_id)
    if git_permission_id:
        return client.delete(f"{base}/{git_permission_id}")
    return client.delete(base)
