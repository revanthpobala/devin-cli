from typing import Optional
from devin_cli.api.client import clean_params, client


def trigger_pr_review(pr_url: str):
    """Trigger an organization-scoped Devin Review for a pull request."""
    return client.post("pr-reviews", json={"pr_url": pr_url})


def get_pr_review_status(pr_url: str, commit_sha: Optional[str] = None):
    """Get latest organization-scoped Devin Review status for a PR."""
    params = clean_params(pr_url=pr_url, commit_sha=commit_sha)
    return client.get("pr-reviews", params=params)


def trigger_enterprise_pr_review(pr_url: str):
    """Trigger an enterprise-scoped Devin Review for a pull request."""
    return client.post("enterprise/pr-reviews", json={"pr_url": pr_url})


def get_enterprise_pr_review_status(pr_url: str, commit_sha: Optional[str] = None):
    """Get latest enterprise-scoped Devin Review status for a PR."""
    params = clean_params(pr_url=pr_url, commit_sha=commit_sha)
    return client.get("enterprise/pr-reviews", params=params)
