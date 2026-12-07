from pathlib import Path
from typing import Optional
from devin_cli.api.client import clean_params, client


def _bp_prefix(enterprise: bool = False) -> str:
    return "enterprise/snapshot-setup/blueprints" if enterprise else "snapshot-setup/blueprints"


# --- Blueprints (Org & Enterprise) ---


def list_blueprints(repo_name: Optional[str] = None, enterprise: bool = False):
    """List org/repo-tier or enterprise-tier snapshot blueprints."""
    params = clean_params(repo_name=repo_name) if not enterprise else None
    return client.get(_bp_prefix(enterprise), params=params or None)


def create_blueprint(
    contents: Optional[str] = None,
    repo_name: Optional[str] = None,
    source: Optional[str] = None,
    enterprise: bool = False,
):
    """Create an org/repo-tier or enterprise-tier blueprint."""
    if enterprise:
        data = clean_params(contents=contents)
    else:
        data = clean_params(repo_name=repo_name, contents=contents, source=source)
    return client.post(_bp_prefix(enterprise), json=data)


def get_blueprint(blueprint_id: str, enterprise: bool = False):
    """Get a single blueprint by ID."""
    return client.get(f"{_bp_prefix(enterprise)}/{blueprint_id}")


def update_blueprint(
    blueprint_id: str,
    contents: Optional[str] = None,
    position: Optional[int] = None,
    source: Optional[str] = None,
    build_on_default_branch_commit: Optional[bool] = None,
    report_check_runs: Optional[bool] = None,
    enterprise: bool = False,
):
    """Update a blueprint (PUT for enterprise YAML replacement, PATCH for org blueprint)."""
    if enterprise:
        return client.put(f"{_bp_prefix(True)}/{blueprint_id}", json={"contents": contents})
    data = clean_params(
        contents=contents,
        position=position,
        source=source,
        build_on_default_branch_commit=build_on_default_branch_commit,
        report_check_runs=report_check_runs,
    )
    return client.patch(f"{_bp_prefix(False)}/{blueprint_id}", json=data)


def delete_blueprint(blueprint_id: str, enterprise: bool = False):
    """Soft-delete a blueprint."""
    return client.delete(f"{_bp_prefix(enterprise)}/{blueprint_id}")


def get_blueprint_contents(blueprint_id: str, enterprise: bool = False):
    """Get presigned URL for a blueprint's YAML contents."""
    return client.get(f"{_bp_prefix(enterprise)}/{blueprint_id}/contents")


def list_blueprint_files(blueprint_id: str, enterprise: bool = False):
    """List files attached to a blueprint."""
    return client.get(f"{_bp_prefix(enterprise)}/{blueprint_id}/files")


def upload_blueprint_file(blueprint_id: str, file_path: str, name: Optional[str] = None, enterprise: bool = False):
    """Upload a file to a blueprint."""
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")
    file_name = name or path.name
    with open(path, "rb") as f:
        return client.post(
            f"{_bp_prefix(enterprise)}/{blueprint_id}/files",
            params={"name": file_name},
            files={"file": (file_name, f)},
        )


def delete_blueprint_file(blueprint_id: str, file_id: str, enterprise: bool = False):
    """Delete a blueprint file."""
    return client.delete(f"{_bp_prefix(enterprise)}/{blueprint_id}/files/{file_id}")


def get_blueprint_file_contents(blueprint_id: str, file_id: str, enterprise: bool = False):
    """Get presigned URL for a blueprint file."""
    return client.get(f"{_bp_prefix(enterprise)}/{blueprint_id}/files/{file_id}/contents")


# Enterprise explicit wrappers


def list_enterprise_blueprints():
    return list_blueprints(enterprise=True)


def create_enterprise_blueprint(contents: Optional[str] = None):
    return create_blueprint(contents=contents, enterprise=True)


def get_enterprise_blueprint(blueprint_id: str):
    return get_blueprint(blueprint_id, enterprise=True)


def replace_enterprise_blueprint(blueprint_id: str, contents: str):
    return update_blueprint(blueprint_id, contents=contents, enterprise=True)


def delete_enterprise_blueprint(blueprint_id: str):
    return delete_blueprint(blueprint_id, enterprise=True)


def get_enterprise_blueprint_contents(blueprint_id: str):
    return get_blueprint_contents(blueprint_id, enterprise=True)


def list_enterprise_blueprint_files(blueprint_id: str):
    return list_blueprint_files(blueprint_id, enterprise=True)


def upload_enterprise_blueprint_file(blueprint_id: str, file_path: str, name: Optional[str] = None):
    return upload_blueprint_file(blueprint_id, file_path, name=name, enterprise=True)


def delete_enterprise_blueprint_file(blueprint_id: str, file_id: str):
    return delete_blueprint_file(blueprint_id, file_id, enterprise=True)


def get_enterprise_blueprint_file_contents(blueprint_id: str, file_id: str):
    return get_blueprint_file_contents(blueprint_id, file_id, enterprise=True)


# --- Snapshot Builds (Org) ---


def trigger_build():
    """Trigger a manual snapshot build for the organization."""
    return client.post("snapshot-setup/builds", json={})


def list_builds(
    after: Optional[str] = None,
    first: Optional[int] = None,
    status: Optional[str] = None,
    active: Optional[bool] = None,
):
    """List snapshot builds for the organization."""
    params = clean_params(after=after, first=first, status=status, active=active)
    return client.get("snapshot-setup/builds", params=params or None)


def get_build(build_id: str):
    """Get a single snapshot build by ID."""
    return client.get(f"snapshot-setup/builds/{build_id}")


def cancel_build(build_id: str):
    """Cancel an in-flight snapshot build."""
    return client.post(f"snapshot-setup/builds/{build_id}/cancel")


def get_build_logs(build_id: str):
    """Get presigned URL for a build's log file."""
    return client.get(f"snapshot-setup/builds/{build_id}/logs")


def pin_build(build_id: str):
    """Pin the organization to a specific successful build."""
    return client.post(f"snapshot-setup/builds/{build_id}/pin", json={})


def unpin_build(build_id: str):
    """Unpin a build."""
    return client.delete(f"snapshot-setup/builds/{build_id}/pin")
