from typing import Optional
from devin_cli.api.client import client, clean_params


def get_enterprise_consumption(
    start_date: Optional[str] = None,
    end_date: Optional[str] = None,
    start: Optional[str] = None,
    end: Optional[str] = None,
):
    """Get enterprise consumption in the v1 API."""
    params = clean_params(start_date=start_date, end_date=end_date, start=start, end=end)
    return client.get("enterprise/consumption", params=params)
