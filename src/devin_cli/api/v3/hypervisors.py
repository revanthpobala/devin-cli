from typing import Optional
from devin_cli.api.client import clean_params, client


def list_hypervisors(
    after: Optional[str] = None,
    first: Optional[int] = None,
    status: Optional[str] = None,
):
    """List enterprise hypervisors."""
    params = clean_params(after=after, first=first, status=status)
    return client.get("enterprise/hypervisors", params=params or None)
