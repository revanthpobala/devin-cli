from typing import Any, Dict, Optional
from devin_cli.api.client import clean_params, client


def _sec_prefix(enterprise: bool = False) -> str:
    return "v3beta1/enterprise" if enterprise else "v3beta1"


def get_security_profile_settings(enterprise: bool = False):
    """Get default security profile settings (enterprise or organization)."""
    return client.get(f"{_sec_prefix(enterprise)}/security-profile-settings")


def update_security_profile_settings(
    default: Optional[str] = None,
    automations_default: Optional[str] = None,
    enterprise: bool = False,
):
    """Update default security profile settings (enterprise or organization)."""
    data = clean_params(
        default=default,
        automations_default=automations_default if not enterprise else None,
    )
    return client.patch(f"{_sec_prefix(enterprise)}/security-profile-settings", json=data)


def list_security_profiles(
    after: Optional[str] = None,
    first: Optional[int] = None,
    enterprise: bool = False,
):
    """List security profiles (enterprise or organization)."""
    params = clean_params(after=after, first=first)
    return client.get(f"{_sec_prefix(enterprise)}/security-profiles", params=params or None)


def create_security_profile(
    name: str,
    net_policy: Optional[Dict[str, Any]] = None,
    mcp_config: Optional[Dict[str, Any]] = None,
    git_access_level: Optional[str] = None,
    enforcement_level: Optional[str] = None,
    devin_mcp_read_only: Optional[bool] = None,
    remove_github_cli_token: Optional[bool] = None,
    slack_channel_access: Optional[str] = None,
    slack_dm_scope: Optional[str] = None,
    teams_channel_access: Optional[str] = None,
    teams_dm_scope: Optional[str] = None,
    teams_group_chat_scope: Optional[str] = None,
    enterprise: bool = False,
):
    """Create a security profile (enterprise or organization)."""
    data = clean_params(
        name=name,
        net_policy=net_policy,
        mcp_config=mcp_config,
        git_access_level=git_access_level,
        enforcement_level=enforcement_level,
        devin_mcp_read_only=devin_mcp_read_only,
        remove_github_cli_token=remove_github_cli_token,
        slack_channel_access=slack_channel_access,
        slack_dm_scope=slack_dm_scope,
        teams_channel_access=teams_channel_access,
        teams_dm_scope=teams_dm_scope,
        teams_group_chat_scope=teams_group_chat_scope,
    )
    return client.post(f"{_sec_prefix(enterprise)}/security-profiles", json=data)


def get_security_profile(profile_id: str, enterprise: bool = False):
    """Get a security profile by ID (enterprise or organization)."""
    return client.get(f"{_sec_prefix(enterprise)}/security-profiles/{profile_id}")


def update_security_profile(
    profile_id: str,
    name: Optional[str] = None,
    net_policy: Optional[Dict[str, Any]] = None,
    mcp_config: Optional[Dict[str, Any]] = None,
    git_access_level: Optional[str] = None,
    enforcement_level: Optional[str] = None,
    devin_mcp_read_only: Optional[bool] = None,
    remove_github_cli_token: Optional[bool] = None,
    slack_channel_access: Optional[str] = None,
    slack_dm_scope: Optional[str] = None,
    teams_channel_access: Optional[str] = None,
    teams_dm_scope: Optional[str] = None,
    teams_group_chat_scope: Optional[str] = None,
    enterprise: bool = False,
):
    """Update a security profile (enterprise or organization)."""
    data = clean_params(
        name=name,
        net_policy=net_policy,
        mcp_config=mcp_config,
        git_access_level=git_access_level,
        enforcement_level=enforcement_level,
        devin_mcp_read_only=devin_mcp_read_only,
        remove_github_cli_token=remove_github_cli_token,
        slack_channel_access=slack_channel_access,
        slack_dm_scope=slack_dm_scope,
        teams_channel_access=teams_channel_access,
        teams_dm_scope=teams_dm_scope,
        teams_group_chat_scope=teams_group_chat_scope,
    )
    return client.patch(f"{_sec_prefix(enterprise)}/security-profiles/{profile_id}", json=data)


def delete_security_profile(profile_id: str, enterprise: bool = False):
    """Delete a security profile (enterprise or organization)."""
    return client.delete(f"{_sec_prefix(enterprise)}/security-profiles/{profile_id}")
