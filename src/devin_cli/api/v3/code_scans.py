from typing import Any, Dict, List, Optional
from devin_cli.api.client import clean_params, client, require_org_id


def _scan_base(org_id: Optional[str] = None, enterprise_org: bool = False) -> str:
    if enterprise_org:
        oid = require_org_id(org_id)
        return f"enterprise/organizations/{oid}/code-scans"
    if org_id:
        return f"organizations/{org_id}/code-scans"
    return "code-scans"


def _enterprise_or_org_base(
    enterprise: bool = False,
    org_id: Optional[str] = None,
) -> str:
    if enterprise:
        return "enterprise/code-scans"
    if org_id:
        return f"organizations/{org_id}/code-scans"
    return "code-scans"


# --- Findings, Metrics, Profiles, Scans (Org & Enterprise) ---


def list_code_scan_findings(
    limit: int = 100,
    first: Optional[int] = None,
    after: Optional[str] = None,
    q: Optional[str] = None,
    scan_id: Optional[str] = None,
    repo_name: Optional[str] = None,
    severity: Optional[str] = None,
    status: Optional[str] = None,
    payoff: Optional[str] = None,
    created_after: Optional[str] = None,
    created_before: Optional[str] = None,
    updated_after: Optional[str] = None,
    updated_before: Optional[str] = None,
    org_ids: Optional[List[str]] = None,
    enterprise: bool = True,
    org_id: Optional[str] = None,
):
    """List code scan findings (enterprise or org scope)."""
    base = _enterprise_or_org_base(enterprise=enterprise and not org_id, org_id=org_id)
    params = clean_params(
        first=first if first is not None else limit,
        after=after,
        q=q,
        scan_id=scan_id,
        repo_name=repo_name,
        severity=severity,
        status=status,
        payoff=payoff,
        created_after=created_after,
        created_before=created_before,
        updated_after=updated_after,
        updated_before=updated_before,
        org_ids=org_ids if (enterprise and not org_id) else None,
    )
    return client.get(f"{base}/findings", params=params)


def get_code_scan_metrics(
    time_before: Optional[str] = None,
    time_after: Optional[str] = None,
    org_ids: Optional[List[str]] = None,
    enterprise: bool = True,
    org_id: Optional[str] = None,
):
    """Get code scan metrics (enterprise or org scope)."""
    base = _enterprise_or_org_base(enterprise=enterprise and not org_id, org_id=org_id)
    params = clean_params(
        time_before=time_before,
        time_after=time_after,
        org_ids=org_ids if (enterprise and not org_id) else None,
    )
    return client.get(f"{base}/metrics", params=params or None)


def list_code_scan_profiles(
    first: Optional[int] = None,
    after: Optional[str] = None,
    org_ids: Optional[List[str]] = None,
    enterprise: bool = False,
    org_id: Optional[str] = None,
):
    """List code scan profiles (org or enterprise scope)."""
    base = _enterprise_or_org_base(enterprise=enterprise, org_id=org_id)
    params = clean_params(
        first=first,
        after=after,
        org_ids=org_ids if enterprise else None,
    )
    return client.get(f"{base}/profiles", params=params or None)


def get_code_scan_profile(
    profile_id: str,
    enterprise: bool = False,
    org_id: Optional[str] = None,
):
    """Get a code scan profile by ID."""
    base = _enterprise_or_org_base(enterprise=enterprise, org_id=org_id)
    return client.get(f"{base}/profiles/{profile_id}")


def list_code_scans(
    time_before: Optional[str] = None,
    time_after: Optional[str] = None,
    after: Optional[str] = None,
    first: Optional[int] = None,
    scan_type: Optional[str] = None,
    repo_name: Optional[str] = None,
    org_ids: Optional[List[str]] = None,
    enterprise: bool = False,
    org_id: Optional[str] = None,
):
    """List code scans (org or enterprise scope)."""
    base = _enterprise_or_org_base(enterprise=enterprise, org_id=org_id)
    params = clean_params(
        time_before=time_before,
        time_after=time_after,
        after=after,
        first=first,
        scan_type=scan_type,
        repo_name=repo_name,
        org_ids=org_ids if enterprise else None,
    )
    return client.get(f"{base}/scans", params=params or None)


# --- Scan Lifecycle & Remediation (Org and Enterprise-Org Scoped) ---


def start_code_scan(
    repo_name: Optional[str] = None,
    host: Optional[str] = None,
    repos: Optional[List[Dict[str, Any]]] = None,
    profile_id: Optional[str] = None,
    scan_type: Optional[str] = None,
    commit_sha: Optional[str] = None,
    effort: Optional[str] = None,
    interactive: Optional[bool] = None,
    devin_mode: Optional[str] = None,
    platform: Optional[str] = None,
    locale: Optional[str] = None,
    new_budget: Optional[Dict[str, Any]] = None,
    board_id: Optional[str] = None,
    org_id: Optional[str] = None,
    enterprise_org: bool = False,
):
    """Start a code scan."""
    base = _scan_base(org_id=org_id, enterprise_org=enterprise_org)
    data = clean_params(
        repo_name=repo_name,
        host=host,
        repos=repos,
        profile_id=profile_id,
        scan_type=scan_type,
        commit_sha=commit_sha,
        effort=effort,
        interactive=interactive,
        devin_mode=devin_mode,
        platform=platform,
        locale=locale,
        new_budget=new_budget if not enterprise_org else None,
        board_id=board_id if not enterprise_org else None,
    )
    return client.post(base, json=data)


def start_ingestion_scan(
    profile_id: str,
    repo_name: Optional[str] = None,
    host: Optional[str] = None,
    repos: Optional[List[Dict[str, Any]]] = None,
    effort: Optional[str] = None,
    attachment_urls: Optional[List[str]] = None,
    platform: Optional[str] = None,
    org_id: Optional[str] = None,
    enterprise_org: bool = False,
):
    """Start an ingestion code scan."""
    base = _scan_base(org_id=org_id, enterprise_org=enterprise_org)
    data = clean_params(
        profile_id=profile_id,
        repo_name=repo_name,
        host=host,
        repos=repos,
        effort=effort,
        attachment_urls=attachment_urls,
        platform=platform,
    )
    return client.post(f"{base}/ingestion", json=data)


def get_code_scan(scan_id: str, org_id: Optional[str] = None, enterprise_org: bool = False):
    """Get a code scan by ID."""
    base = _scan_base(org_id=org_id, enterprise_org=enterprise_org)
    return client.get(f"{base}/{scan_id}")


def cancel_code_scan(scan_id: str, org_id: Optional[str] = None, enterprise_org: bool = False):
    """Cancel a running code scan."""
    base = _scan_base(org_id=org_id, enterprise_org=enterprise_org)
    return client.post(f"{base}/{scan_id}/cancel")


def recover_code_scan(scan_id: str, org_id: Optional[str] = None, enterprise_org: bool = False):
    """Recover a code scan."""
    base = _scan_base(org_id=org_id, enterprise_org=enterprise_org)
    return client.post(f"{base}/{scan_id}/recover")


def scan_new_commits(scan_id: str, org_id: Optional[str] = None, enterprise_org: bool = False):
    """Scan new commits for an existing code scan."""
    base = _scan_base(org_id=org_id, enterprise_org=enterprise_org)
    return client.post(f"{base}/{scan_id}/scan-new-commits")


def update_code_scan_effort(
    scan_id: str,
    effort: str,
    org_id: Optional[str] = None,
    enterprise_org: bool = False,
):
    """Update code scan effort."""
    base = _scan_base(org_id=org_id, enterprise_org=enterprise_org)
    return client.put(f"{base}/{scan_id}/effort", json={"effort": effort})


def switch_code_scan_profile(
    scan_id: str,
    profile_id: str,
    org_id: Optional[str] = None,
    enterprise_org: bool = False,
):
    """Switch code scan profile."""
    base = _scan_base(org_id=org_id, enterprise_org=enterprise_org)
    return client.put(f"{base}/{scan_id}/profile", json={"profile_id": profile_id})


def create_auto_scan_schedule(
    scan_id: str,
    rrule: str,
    enabled: Optional[bool] = None,
    effort: Optional[str] = None,
    org_id: Optional[str] = None,
    enterprise_org: bool = False,
):
    """Create or update auto-scan schedule on a code scan."""
    base = _scan_base(org_id=org_id, enterprise_org=enterprise_org)
    data = clean_params(rrule=rrule, enabled=enabled, effort=effort)
    return client.post(f"{base}/{scan_id}/auto-scan", json=data)


def delete_auto_scan_schedule(scan_id: str, org_id: Optional[str] = None, enterprise_org: bool = False):
    """Delete auto-scan schedule on a code scan."""
    base = _scan_base(org_id=org_id, enterprise_org=enterprise_org)
    return client.delete(f"{base}/{scan_id}/auto-scan")


def update_findings_status(
    scan_id: str,
    status: str,
    finding_ids: Optional[List[str]] = None,
    select_all: Optional[bool] = None,
    exclude_finding_ids: Optional[List[str]] = None,
    dismissal_reason: Optional[str] = None,
    dismissal_note: Optional[str] = None,
    resolution_note: Optional[str] = None,
    org_id: Optional[str] = None,
    enterprise_org: bool = False,
):
    """Bulk update status of code scan findings."""
    base = _scan_base(org_id=org_id, enterprise_org=enterprise_org)
    data = clean_params(
        finding_ids=finding_ids,
        select_all=select_all,
        exclude_finding_ids=exclude_finding_ids,
        status=status,
        dismissal_reason=dismissal_reason,
        dismissal_note=dismissal_note,
        resolution_note=resolution_note,
    )
    return client.patch(f"{base}/{scan_id}/findings", json=data)


def update_finding_status(
    scan_id: str,
    finding_id: str,
    status: str,
    dismissal_reason: Optional[str] = None,
    dismissal_note: Optional[str] = None,
    resolution_note: Optional[str] = None,
    org_id: Optional[str] = None,
    enterprise_org: bool = False,
):
    """Update status of a single code scan finding."""
    base = _scan_base(org_id=org_id, enterprise_org=enterprise_org)
    data = clean_params(
        status=status,
        dismissal_reason=dismissal_reason,
        dismissal_note=dismissal_note,
        resolution_note=resolution_note,
    )
    return client.patch(f"{base}/{scan_id}/findings/{finding_id}", json=data)


def link_findings_session(
    scan_id: str,
    session_id: str,
    finding_ids: List[str],
    org_id: Optional[str] = None,
    enterprise_org: bool = False,
):
    """Link multiple code scan findings to a Devin session."""
    base = _scan_base(org_id=org_id, enterprise_org=enterprise_org)
    return client.post(
        f"{base}/{scan_id}/findings/link-session",
        json={"session_id": session_id, "finding_ids": finding_ids},
    )


def unlink_findings_session(
    scan_id: str,
    finding_ids: List[str],
    org_id: Optional[str] = None,
    enterprise_org: bool = False,
):
    """Unlink multiple code scan findings from a session."""
    base = _scan_base(org_id=org_id, enterprise_org=enterprise_org)
    return client.post(f"{base}/{scan_id}/findings/unlink-session", json={"finding_ids": finding_ids})


def link_finding_session(
    scan_id: str,
    finding_id: str,
    session_id: str,
    org_id: Optional[str] = None,
    enterprise_org: bool = False,
):
    """Link a single code scan finding to a Devin session."""
    base = _scan_base(org_id=org_id, enterprise_org=enterprise_org)
    return client.post(
        f"{base}/{scan_id}/findings/{finding_id}/link-session",
        json={"session_id": session_id},
    )


def unlink_finding_session(
    scan_id: str,
    finding_id: str,
    org_id: Optional[str] = None,
    enterprise_org: bool = False,
):
    """Unlink a single code scan finding from a session."""
    base = _scan_base(org_id=org_id, enterprise_org=enterprise_org)
    return client.post(f"{base}/{scan_id}/findings/{finding_id}/unlink-session")


def remediate_code_scan_findings(
    scan_id: str,
    branch: Optional[str] = None,
    finding_ids: Optional[List[str]] = None,
    select_all: Optional[bool] = None,
    exclude_finding_ids: Optional[List[str]] = None,
    max_findings: Optional[int] = None,
    prompt: Optional[str] = None,
    org_id: Optional[str] = None,
    enterprise_org: bool = False,
):
    """Launch Devin remediation for multiple code scan findings."""
    base = _scan_base(org_id=org_id, enterprise_org=enterprise_org)
    data = clean_params(
        branch=branch,
        finding_ids=finding_ids,
        select_all=select_all,
        exclude_finding_ids=exclude_finding_ids,
        max_findings=max_findings,
        prompt=prompt,
    )
    return client.post(f"{base}/{scan_id}/findings/remediate", json=data)


def remediate_code_scan_finding(
    finding_id: str,
    scan_id: Optional[str] = None,
    branch: Optional[str] = None,
    org_id: Optional[str] = None,
    enterprise_org: bool = False,
):
    """Launch a Devin session to remediate a single code scan finding."""
    if not scan_id:
        raise ValueError("scan_id is required to remediate a code scan finding in Devin API v3.")
    base = _scan_base(org_id=org_id, enterprise_org=enterprise_org)
    data = clean_params(branch=branch)
    return client.post(f"{base}/{scan_id}/findings/{finding_id}/remediate", json=data)
