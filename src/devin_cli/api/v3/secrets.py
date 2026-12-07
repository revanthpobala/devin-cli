from typing import Optional
from devin_cli.api.client import clean_params, client


def list_secrets(after: Optional[str] = None, first: Optional[int] = None):
    """List organization-level secrets."""
    params = clean_params(after=after, first=first)
    return client.get("secrets", params=params or None)


def create_secret(
    name: Optional[str] = None,
    value: str = "",
    key: Optional[str] = None,
    secret_type: str = "key-value",
    is_sensitive: bool = True,
    note: Optional[str] = None,
):
    """Create an organization-level secret."""
    resolved_key = key or name
    data = clean_params(
        type=secret_type,
        key=resolved_key,
        value=value,
        is_sensitive=is_sensitive,
        note=note,
    )
    return client.post("secrets", json=data)


def delete_secret(secret_id: str):
    """Delete an organization-level secret."""
    return client.delete(f"secrets/{secret_id}")
