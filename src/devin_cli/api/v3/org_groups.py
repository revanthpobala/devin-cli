from typing import Any, Dict, List
from devin_cli.api.client import client


def get_org_group_limits():
    """Get enterprise organization groups config and limits."""
    return client.get("enterprise/org-group-limits")


def update_org_group_limits(groups: List[Dict[str, Any]]):
    """Replace enterprise organization groups config and limits."""
    return client.put("enterprise/org-group-limits", json={"groups": groups})
