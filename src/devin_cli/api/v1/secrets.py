from typing import Optional
from devin_cli.api.client import client, clean_params


def list_secrets():
    """List secrets in the v1 API."""
    return client.get("secrets")


def create_secret(
    name: Optional[str] = None,
    value: str = "",
    key: Optional[str] = None,
    secret_type: str = "key-value",
    sensitive: bool = True,
    note: str = "",
    scope: Optional[str] = None,
):
    """Create a secret in the v1 API."""
    resolved_key = key or name
    data = clean_params(
        type=secret_type,
        key=resolved_key,
        value=value,
        sensitive=sensitive,
        note=note,
        scope=scope,
    )
    return client.post("secrets", json=data)


def delete_secret(secret_id: str):
    """Delete a secret by ID in the v1 API."""
    return client.delete(f"secrets/{secret_id}")
