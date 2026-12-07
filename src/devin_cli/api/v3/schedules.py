from typing import List, Optional
from devin_cli.api.client import clean_params, client


def list_schedules(limit: int = 100, offset: int = 0):
    """List organization schedules."""
    params = clean_params(limit=limit, offset=offset)
    return client.get("schedules", params=params)


def create_schedule(
    prompt: str,
    cron: Optional[str] = None,
    title: Optional[str] = None,
    name: Optional[str] = None,
    advanced_mode: Optional[str] = None,
    playbook_id: Optional[str] = None,
    skill_ref: Optional[str] = None,
    frequency: Optional[str] = None,
    interval_count: Optional[int] = None,
    schedule_type: str = "recurring",
    scheduled_at: Optional[str] = None,
    notify_on: Optional[str] = None,
    agent: Optional[str] = None,
    bypass_approval: Optional[bool] = None,
    create_as_user_id: Optional[str] = None,
    slack_channel_id: Optional[str] = None,
    slack_team_id: Optional[str] = None,
    tags: Optional[List[str]] = None,
    target_devin_id: Optional[str] = None,
    platform: Optional[str] = None,
):
    """Create a schedule."""
    resolved_name = name or title or prompt[:60]
    resolved_agent = agent or ("advanced" if advanced_mode else "devin")
    data = clean_params(
        name=resolved_name,
        prompt=prompt,
        playbook_id=playbook_id,
        skill_ref=skill_ref,
        frequency=frequency or cron,
        interval_count=interval_count,
        schedule_type=schedule_type,
        scheduled_at=scheduled_at,
        notify_on=notify_on,
        agent=resolved_agent,
        bypass_approval=bypass_approval,
        create_as_user_id=create_as_user_id,
        slack_channel_id=slack_channel_id,
        slack_team_id=slack_team_id,
        tags=tags,
        target_devin_id=target_devin_id,
        platform=platform,
    )
    return client.post("schedules", json=data)


def get_schedule(schedule_id: str):
    """Get schedule details."""
    return client.get(f"schedules/{schedule_id}")


def update_schedule(
    schedule_id: str,
    prompt: Optional[str] = None,
    cron: Optional[str] = None,
    title: Optional[str] = None,
    name: Optional[str] = None,
    playbook_id: Optional[str] = None,
    skill_ref: Optional[str] = None,
    frequency: Optional[str] = None,
    interval_count: Optional[int] = None,
    schedule_type: Optional[str] = None,
    scheduled_at: Optional[str] = None,
    enabled: Optional[bool] = None,
    notify_on: Optional[str] = None,
    agent: Optional[str] = None,
    bypass_approval: Optional[bool] = None,
    run_as_user_id: Optional[str] = None,
    slack_channel_id: Optional[str] = None,
    slack_team_id: Optional[str] = None,
    tags: Optional[List[str]] = None,
    target_devin_id: Optional[str] = None,
    platform: Optional[str] = None,
):
    """Update a schedule."""
    data = clean_params(
        name=name or title,
        prompt=prompt,
        playbook_id=playbook_id,
        skill_ref=skill_ref,
        frequency=frequency or cron,
        interval_count=interval_count,
        schedule_type=schedule_type,
        scheduled_at=scheduled_at,
        enabled=enabled,
        notify_on=notify_on,
        agent=agent,
        bypass_approval=bypass_approval,
        run_as_user_id=run_as_user_id,
        slack_channel_id=slack_channel_id,
        slack_team_id=slack_team_id,
        tags=tags,
        target_devin_id=target_devin_id,
        platform=platform,
    )
    return client.patch(f"schedules/{schedule_id}", json=data)


def delete_schedule(schedule_id: str):
    """Delete a schedule."""
    return client.delete(f"schedules/{schedule_id}")
