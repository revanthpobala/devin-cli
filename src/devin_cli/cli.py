import warnings
import os
import sys

# Suppress urllib3 warnings early for clean JSON output
if "--json" in sys.argv or os.environ.get("DEVIN_OUTPUT_FORMAT") == "json":
    warnings.filterwarnings("ignore")

import typer
import time
import json
import re
import httpx
import functools
import yaml
from pathlib import Path
from typing import List, Optional
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.live import Live
from rich.text import Text
from devin_cli.config import config
from devin_cli.api import (
    sessions, knowledge, playbooks, secrets, attachments, repositories,
    schedules, organizations, members, consumption, pr_reviews, tags,
    blueprints, ip_access_list, guardrail_violations, code_scans, queue,
    audit_logs, service_users, automations, oncall, metrics, roles,
    idp_groups, org_groups, hypervisors, usage_policies, managed_plugins,
    security_profiles, review_settings, devin_connect, ai_gateway,
    organization_settings,
)
from devin_cli.api.client import APIError
import webbrowser
import hashlib
import importlib.metadata
from rich.prompt import Prompt

try:
    from devin_cli import __version__
except Exception:
    try:
        __version__ = importlib.metadata.version("devin-cli")
    except importlib.metadata.PackageNotFoundError:
        __version__ = "1.6.1"

# Early CLI flag detection for accurate menus, config loading, and mode setup
def _extract_cli_arg(flags: list, before_subcommand_only: bool = False) -> Optional[str]:
    argv = sys.argv[1:]
    if before_subcommand_only:
        prefix = []
        i = 0
        while i < len(argv):
            a = argv[i]
            if not a.startswith("-"):
                break
            prefix.append(a)
            if "=" not in a and i + 1 < len(argv) and not argv[i + 1].startswith("-"):
                prefix.append(argv[i + 1])
                i += 2
            else:
                i += 1
        argv = prefix

    for flag in flags:
        for idx, arg in enumerate(argv):
            if arg == flag:
                if idx + 1 < len(argv) and not argv[idx + 1].startswith("-"):
                    return argv[idx + 1]
            elif arg.startswith(f"{flag}="):
                return arg.split("=", 1)[1]
    return None

early_config_file = _extract_cli_arg(["--config-file"])
if early_config_file:
    config.set_config_file(early_config_file)
elif os.environ.get("DEVIN_CONFIG_FILE"):
    config.set_config_file(os.environ["DEVIN_CONFIG_FILE"])

early_profile = _extract_cli_arg(["--profile"]) or _extract_cli_arg(["-p"], before_subcommand_only=True)
if early_profile:
    config.active_profile = early_profile

early_token = _extract_cli_arg(["--token"])
if early_token:
    config.runtime.api_token = early_token

early_org = _extract_cli_arg(["--org"])
if early_org:
    config.runtime.org_id = early_org
    config.temporary_org_id = early_org

early_base_url = _extract_cli_arg(["--base-url"])
if early_base_url:
    config.runtime.base_url = early_base_url

early_api_version = _extract_cli_arg(["--api-version"])
if early_api_version:
    config.runtime.api_version = early_api_version

IS_V1 = config.api_version == "v1"
v1_tag = " [bold yellow](Legacy v1 API)[/bold yellow]" if IS_V1 else ""
v3_only = " [bold red](v3 Only)[/bold red]" if IS_V1 else ""

app = typer.Typer(
    help=f"Unofficial CLI for Devin AI{' (V1 Legacy Mode)' if IS_V1 else ' v3'}",
    no_args_is_help=True,
    rich_markup_mode="rich"
)
console = Console()

# --- Sub-Apps for Organization API ---
session_app = typer.Typer(help=f"Manage Devin sessions{v1_tag}", no_args_is_help=True)
knowledge_app = typer.Typer(help=f"Manage knowledge notes{v1_tag}", no_args_is_help=True)
playbook_app = typer.Typer(help=f"[Deprecated -> plugins/skills] Manage team playbooks{v1_tag}", no_args_is_help=True)
secret_app = typer.Typer(help=f"Manage organization secrets{v1_tag}", no_args_is_help=True)
schedule_app = typer.Typer(help=f"[Deprecated -> automations] Manage session schedules{v3_only}", no_args_is_help=True)
attachment_app = typer.Typer(help=f"Manage session attachments{v1_tag}", no_args_is_help=True)
repo_app = typer.Typer(help=f"Manage organization repositories{v3_only}", no_args_is_help=True)
pr_review_app = typer.Typer(help=f"Manage Devin PR reviews{v3_only}", no_args_is_help=True)
tag_app = typer.Typer(help=f"Manage organization session tags{v3_only}", no_args_is_help=True)
blueprint_app = typer.Typer(help=f"Manage snapshot setup and builds{v3_only}", no_args_is_help=True)
automation_app = typer.Typer(help=f"Manage organization automations{v3_only}", no_args_is_help=True)
oncall_app = typer.Typer(help=f"Manage oncall responders{v3_only}", no_args_is_help=True)
metrics_app = typer.Typer(help=f"View Devin usage and activity metrics{v3_only}", no_args_is_help=True)
consumption_app = typer.Typer(help=f"View ACU consumption and limits{v3_only}", no_args_is_help=True)
plugins_app = typer.Typer(help=f"Manage uploaded plugin bundles and skills{v3_only}", no_args_is_help=True)
security_profiles_app = typer.Typer(help=f"Manage security profiles{v3_only}", no_args_is_help=True)
review_settings_app = typer.Typer(help=f"Manage Devin Review settings{v3_only}", no_args_is_help=True)
ai_gateway_app = typer.Typer(help=f"Query AI Gateway metrics and model pricing{v3_only}", no_args_is_help=True)
org_settings_app = typer.Typer(help=f"Manage organization settings{v3_only}", no_args_is_help=True)
enterprise_app = typer.Typer(help=f"Enterprise-scoped operations{v3_only}", no_args_is_help=True)

app.add_typer(session_app, name="sessions", help="Manage Devin sessions")
app.add_typer(session_app, name="session", hidden=True)
app.add_typer(knowledge_app, name="knowledge", help="Manage knowledge notes")
app.add_typer(playbook_app, name="playbooks", help="[Deprecated -> plugins] Manage team playbooks")
app.add_typer(secret_app, name="secrets", help="Manage organization secrets")
app.add_typer(schedule_app, name="schedules", help="[Deprecated -> automations] Manage session schedules")
app.add_typer(attachment_app, name="attachments", help="Manage session attachments")
app.add_typer(repo_app, name="repos", help="Manage organization repositories")
app.add_typer(pr_review_app, name="pr-reviews", help="Manage Devin PR reviews")
app.add_typer(pr_review_app, name="pr", hidden=True)
app.add_typer(tag_app, name="tags", help="Manage organization session tags")
app.add_typer(blueprint_app, name="blueprints", help="Manage snapshot setup and builds")
app.add_typer(automation_app, name="automations", help="Manage organization automations")
app.add_typer(oncall_app, name="oncall", help="Manage oncall responders")
app.add_typer(metrics_app, name="metrics", help="View usage and activity metrics")
app.add_typer(consumption_app, name="consumption", help="View ACU consumption and limits")
app.add_typer(plugins_app, name="plugins", help="Manage uploaded plugin bundles")
app.add_typer(security_profiles_app, name="security-profiles", help="Manage security profiles")
app.add_typer(review_settings_app, name="review-settings", help="Manage Devin Review settings")
app.add_typer(ai_gateway_app, name="ai-gateway", help="Query AI Gateway metrics and models")
app.add_typer(org_settings_app, name="org-settings", help="Manage organization settings")
app.add_typer(enterprise_app, name="enterprise", help="Enterprise management")

ASCII_LOGO = r"""
[bold cyan]
    ____             _          _________    ____
   / __ \___ _   __(_)___     / ____/ /   /  _/
  / / / / _ \ | / / / __ \   / /   / /    / /  
 / /_/ /  __/ |/ / / / / /  / /___/ /____/ /   
/_____/\___/|___/_/_/ /_/   \____/_____/___/   
[/bold cyan]
"""

_JSON_SET_BY_CLI = False
_JSON_WRAPPER_DEPTH = 0


@app.callback(invoke_without_command=True)
def main(
    ctx: typer.Context,
    profile: Optional[str] = typer.Option(None, "--profile", "-p", help="Configuration profile to use (e.g., service, personal)"),
    token: Optional[str] = typer.Option(None, "--token", help="Devin API token (starts with apk_ or cog_). Fallback: DEVIN_API_TOKEN"),
    org: Optional[str] = typer.Option(None, "--org", help="Organization ID (org-...). Fallback: DEVIN_ORG_ID"),
    base_url: Optional[str] = typer.Option(None, "--base-url", help="Devin API base URL (default: https://api.devin.ai/v3). Fallback: DEVIN_BASE_URL"),
    api_version: Optional[str] = typer.Option(None, "--api-version", help="Devin API version: v3 or v1 (default: v3). Fallback: DEVIN_API_VERSION"),
    config_file: Optional[Path] = typer.Option(None, "--config-file", help="Custom path to config file. Fallback: DEVIN_CONFIG_FILE"),
    version: Optional[bool] = typer.Option(None, "--version", "-v", help="Show the application's version and exit."),
    json_format: bool = typer.Option(False, "--json", help="Output raw JSON (for AI agents & scripting)"),
):
    """
    Unofficial CLI for Devin AI v3.
    """
    global _JSON_SET_BY_CLI
    config.reset_runtime()

    eff_token = token or _extract_cli_arg(["--token"])
    eff_org = org or _extract_cli_arg(["--org"])
    eff_base_url = base_url or _extract_cli_arg(["--base-url"])
    eff_api_version = api_version or _extract_cli_arg(["--api-version"])
    eff_config_file = config_file or _extract_cli_arg(["--config-file"])

    if json_format:
        if os.environ.get("DEVIN_OUTPUT_FORMAT") != "json":
            _JSON_SET_BY_CLI = True
        os.environ["DEVIN_OUTPUT_FORMAT"] = "json"
    elif _JSON_SET_BY_CLI:
        os.environ.pop("DEVIN_OUTPUT_FORMAT", None)
        _JSON_SET_BY_CLI = False
        
    if version:
        if json_format or os.environ.get("DEVIN_OUTPUT_FORMAT") == "json":
            print(json.dumps({"version": __version__}, indent=2))
        else:
            console.print(f"devin CLI version: {__version__}")
        raise typer.Exit()
        
    if eff_config_file:
        config.set_config_file(eff_config_file)
    if profile:
        config.active_profile = profile
    if eff_token:
        config.runtime.api_token = eff_token
    if eff_org:
        config.runtime.org_id = eff_org
        config.temporary_org_id = eff_org
    if eff_base_url:
        config.runtime.base_url = eff_base_url
    if eff_api_version:
        config.runtime.api_version = eff_api_version
        
    if ctx.invoked_subcommand is None and not json_format:
        console.print(ASCII_LOGO)

def handle_api_error(func):
    """Decorator to handle API errors gracefully."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        global _JSON_WRAPPER_DEPTH
        is_json = os.environ.get("DEVIN_OUTPUT_FORMAT") == "json"
        is_outer = _JSON_WRAPPER_DEPTH == 0
        original_print = console.print
        original_quiet = console.quiet
        _JSON_WRAPPER_DEPTH += 1
        try:
            if is_json and is_outer:
                console.quiet = True
                console.print = lambda *a, **k: None

            result = func(*args, **kwargs)

            if is_json and is_outer:
                console.quiet = original_quiet
                console.print = original_print
                if result is not None:
                    print(json.dumps(result, indent=2))

            return result
        except BaseException as e:
            if is_json and is_outer:
                console.quiet = original_quiet
                console.print = original_print
            if not is_outer:
                raise
            if isinstance(e, typer.Exit):
                raise e
            elif isinstance(e, httpx.RequestError):
                if is_json:
                    print(json.dumps({"error": "Connection error", "details": str(e)}, indent=2))
                else:
                    console.print(f"[bold red]Connection Error:[/bold red] Failed to connect to {config.base_url}")
                    console.print(f"[dim]{str(e)}[/dim]")
                raise typer.Exit(1)
            elif isinstance(e, APIError) or hasattr(e, "response"): # Standard APIError handling
                if is_json:
                    try:
                        err_json = e.response.json() if hasattr(e, "response") else {"error": str(e)}
                    except Exception:
                        err_json = {"error": str(e)}
                    print(json.dumps(err_json, indent=2))
                else:
                    console.print(f"[bold red]API Error:[/bold red] {e}")
                raise typer.Exit(1)
            else:
                if is_json:
                    print(json.dumps({"error": str(e)}, indent=2))
                else:
                    console.print(f"[bold red]Error:[/bold red] {e}")
                raise typer.Exit(1)
        finally:
            _JSON_WRAPPER_DEPTH -= 1
            if is_json and is_outer:
                console.quiet = original_quiet
                console.print = original_print

    return wrapper

def get_current_session_id():
    sid = config.current_session_id
    if not sid:
        console.print("[bold red]Error:[/bold red] No active session. Create one with [bold cyan]create-session[/bold cyan] or use [bold cyan]use-session[/bold cyan].")
        raise typer.Exit(1)
    return sid


def _emit_output(resp, title: str, json_output: bool = False):
    """Render response as raw JSON or a rich Panel without mutating global env."""
    if os.environ.get("DEVIN_OUTPUT_FORMAT") == "json":
        return resp
    if json_output:
        print(json.dumps(resp, indent=2))
        return resp
    console.print(Panel(json.dumps(resp, indent=2), title=title))
    return resp


def _parse_json_arg(raw: Optional[str], field_name: str):
    """Parse a JSON CLI argument string or @filepath into a Python object."""
    if raw is None:
        return None
    text = Path(raw[1:]).read_text() if raw.startswith("@") else raw
    try:
        return json.loads(text)
    except json.JSONDecodeError as exc:
        console.print(f"[bold red]Error:[/bold red] Invalid JSON for {field_name}: {exc}")
        raise typer.Exit(1)


def _require_v3(feature: str):
    if config.api_version == "v1":
        console.print(f"[bold red]Error:[/bold red] {feature} is only supported in v3 API.")
        raise typer.Exit(1)

@app.command()
def configure(
    token: Optional[str] = typer.Option(None, "--token", "-t", help="Your Devin API Token (starts with apk_ or cog_)"),
    base_url: Optional[str] = typer.Option(None, "--base-url", "-b", help="Devin API Base URL (default: https://api.devin.ai/v3)"),
    org_id: Optional[str] = typer.Option(None, "--org", help="Default Organization ID"),
    api_version: Optional[str] = typer.Option(None, "--api-version", help="API Version (v3 or v1)"),
    profile: Optional[str] = typer.Option(None, "--profile", help="Profile to configure (overrides global --profile)"),
    yes: bool = typer.Option(False, "--yes", "-y", help="Non-interactive mode (never prompt for input)"),
):
    """
    Configure the CLI with your Devin API token and organization.
    """
    if profile:
        config.active_profile = profile
        
    is_ci = bool(
        os.environ.get("CI")
        or os.environ.get("GITHUB_ACTIONS")
        or os.environ.get("CONTINUOUS_INTEGRATION")
        or os.environ.get("TF_BUILD")
    )
    
    # Check if token was provided via argument, early CLI arg, or runtime
    token_val = token or _extract_cli_arg(["--token"]) or config.runtime.api_token
    
    # Prompt interactively ONLY when no token was provided, --yes is not passed, not in CI, and stdin is a TTY
    is_interactive = not yes and not is_ci and sys.stdin.isatty() and token_val is None

    if not is_interactive:
        final_token = token_val or config.api_token
        if not final_token:
            console.print("[bold red]Error:[/bold red] API token is required. Pass --token or set DEVIN_API_TOKEN.")
            raise typer.Exit(1)
        final_base_url = base_url or _extract_cli_arg(["--base-url"]) or config.base_url or "https://api.devin.ai/v3"
        final_api_version = (api_version or _extract_cli_arg(["--api-version"]) or config.api_version or "v3").lower()
        final_org = org_id if org_id is not None else (_extract_cli_arg(["--org"]) or config.org_id)
    else:
        try:
            final_token = Prompt.ask("Devin API Token (starts with apk_ or cog_)")
            if not final_token:
                console.print("[bold red]Error:[/bold red] Token cannot be empty.")
                raise typer.Exit(1)

            final_base_url = base_url or Prompt.ask("Devin API Base URL", default=config.base_url or "https://api.devin.ai/v3")

            if org_id is not None:
                final_org = org_id
            else:
                org_prompt = Prompt.ask("Organization ID (optional)", default=config.org_id or "")
                final_org = org_prompt if org_prompt else None

            if api_version is not None:
                final_api_version = api_version.lower()
            else:
                final_api_version = Prompt.ask(f"API Version for profile '{config.active_profile}' (v3/v1)", default=config.api_version or "v3").lower()
        except (EOFError, KeyboardInterrupt):
            console.print("[bold red]Aborted.[/bold red]")
            raise typer.Exit(1)

    if final_api_version not in ("v1", "v3"):
        console.print(f"[bold red]Error:[/bold red] Invalid API version '{final_api_version}'. Expected 'v3' or 'v1'.")
        raise typer.Exit(1)

    if not (final_token.startswith("apk_") or final_token.startswith("cog_")):
        console.print("[bold yellow]Warning:[/bold yellow] Token format might be outdated. v3 tokens usually start with 'apk_' or 'cog_'.")

    stripped_base = re.sub(r"/(?:v3beta1|v[123])$", "", final_base_url.rstrip("/"))
    final_base_url = f"{stripped_base}/{final_api_version}"

    config.api_token = final_token
    config.base_url = final_base_url
    config.api_version = final_api_version
    if final_org:
        config.org_id = final_org
    console.print(f"[green]Configuration saved to {config.config_file}[/green]")
    return None

def _extract_session_status(resp: dict):
    """Return (status, status_detail) supporting both v3 (`status`) and v1 (`status_enum`)."""
    if not isinstance(resp, dict):
        return None, None
    return resp.get("status_enum") or resp.get("status"), resp.get("status_detail")


def get_stable_terminal_state(status_enum: Optional[str], status_detail: Optional[str] = None) -> str:
    if not status_enum:
        return "running"
    status = status_enum.lower()
    detail = status_detail.lower() if isinstance(status_detail, str) else None
    if status in ("finished", "exit"):
        return "failed" if detail == "error" else "completed"
    elif status in ("failed", "error"):
        return "failed"
    elif status in ("stopped", "cancelled", "terminated"):
        return "terminated"
    elif status == "suspended":
        if detail == "finished":
            return "completed"
        if detail == "error":
            return "failed"
        return "terminated"
    elif status == "blocked":
        return "blocked"
    elif status == "running":
        if detail == "finished":
            return "completed"
        if detail in ("waiting_for_user", "waiting_for_approval"):
            return "blocked"
        return "running"
    else:
        return "running"

# --- Sessions ---
@session_app.command("create")
@handle_api_error
def create_session_cmd(
    prompt: Optional[str] = typer.Argument(None, help="The prompt for the session"),
    file: Optional[Path] = typer.Option(None, "--file", "-f", help="Read prompt from file"),
    title: Optional[str] = typer.Option(None, "--title", "-t", help="Custom session title"),
    devin_mode: Optional[str] = typer.Option(None, "--devin-mode", "--mode", "--model", help="Devin agent mode / model: normal | fast | lite | ultra | fusion (v3 only)"),
    platform: Optional[str] = typer.Option(None, "--platform", help="VM platform (e.g. windows) or outpost pool name (v3 only)"),
    resumable: Optional[bool] = typer.Option(None, "--resumable/--no-resumable", help="Preserve session VM state after stopping (v3 only)"),
    org: Optional[str] = typer.Option(None, "--org", help="Override organization ID"),
    max_acu: Optional[int] = typer.Option(None, "--max-acu", help="Maximum ACU limit"),
    advanced_mode: Optional[str] = typer.Option(None, "--advanced-mode", help="Advanced mode type: analyze | create_playbook | improve_playbook | batch | manage_knowledge"),
    playbook_id: Optional[str] = typer.Option(None, "--playbook-id", help="Playbook ID to apply (v3 only)"),
    child_playbook_id: Optional[str] = typer.Option(None, "--child-playbook-id", help="Playbook ID applied to each sub-session in batch mode (v3 only)"),
    tags: Optional[List[str]] = typer.Option(None, "--tag", help="Session tags (repeatable)"),
    repos: Optional[List[str]] = typer.Option(None, "--repo", help="Repository URLs to attach (v3 only, repeatable)"),
    knowledge_ids: Optional[List[str]] = typer.Option(None, "--knowledge-id", help="Knowledge IDs to attach (repeatable)"),
    secret_ids: Optional[List[str]] = typer.Option(None, "--secret-id", help="Secret IDs to inject (v3 only, repeatable)"),
    session_secrets_raw: Optional[List[str]] = typer.Option(None, "--session-secret", help="Temporary session secret KEY=VALUE format (v3 only, repeatable)"),
    session_links: Optional[List[str]] = typer.Option(None, "--session-link", help="Session URLs to link as context (v3 only, repeatable)"),
    attachment_urls: Optional[List[str]] = typer.Option(None, "--attachment-url", help="Attachment URLs to attach (v3 only, repeatable)"),
    create_as_user_id: Optional[str] = typer.Option(None, "--create-as-user-id", help="Enterprise: create session on behalf of this user ID (v3 only)"),
    bypass_approval: bool = typer.Option(False, "--bypass-approval", help="Skip UI approval step — child sessions start immediately (v3 only)"),
    structured_output_schema: Optional[str] = typer.Option(None, "--structured-output-schema", help="JSON schema string for structured response output (v3 only)"),
    structured_output_required: Optional[bool] = typer.Option(None, "--structured-output-required/--optional-structured-output", help="Require structured output tool call (v3 only)"),
    memory_enabled: Optional[bool] = typer.Option(None, "--memory-enabled/--no-memory-enabled", help="Enable or opt out of Devin memory for this session (v3 only)"),
    force: bool = typer.Option(False, "--force", help="Force creation even if duplicate prompt is detected"),
    wait: bool = typer.Option(False, "--wait", "-w", help="Block until the session reaches a terminal status"),
    interval: int = typer.Option(5, "--interval", help="Polling interval in seconds when --wait is used"),
):
    """Create a new Devin session."""
    if org: config.temporary_org_id = org

    api_ver = config.api_version
    console.print(f"[dim]Using profile: {config.active_profile or 'default'} ({api_ver})[/dim]")

    session_secrets = None
    if session_secrets_raw:
        session_secrets = []
        for s in session_secrets_raw:
            if "=" in s:
                k, v = s.split("=", 1)
                session_secrets.append({"key": k, "value": v, "sensitive": True})

    v3_only_used = [x for x, v in [
        ("--devin-mode", devin_mode),
        ("--platform", platform),
        ("--resumable", resumable),
        ("--advanced-mode", advanced_mode),
        ("--playbook-id", playbook_id),
        ("--child-playbook-id", child_playbook_id),
        ("--repos", repos),
        ("--secret-ids", secret_ids),
        ("--session-secret", session_secrets_raw),
        ("--session-links", session_links),
        ("--attachment-urls", attachment_urls),
        ("--create-as-user-id", create_as_user_id),
        ("--bypass-approval", bypass_approval or None),
        ("--structured-output-schema", structured_output_schema),
        ("--structured-output-required", structured_output_required),
        ("--memory-enabled", memory_enabled is not None),
    ] if v]
    if api_ver == "v1" and v3_only_used:
        console.print(f"[bold yellow]Warning:[/bold yellow] The following flags are v3-only and will be ignored on a v1 profile: {', '.join(v3_only_used)}")
        console.print("  Run [bold cyan]devin configure[/bold cyan] to switch to a v3 profile.")

    if file:
        prompt_text = file.read_text()
    elif prompt:
        prompt_text = prompt
    else:
        console.print("[bold red]Error:[/bold red] Must provide prompt or --file")
        raise typer.Exit(1)

    prompt_hash = hashlib.sha256(prompt_text.encode('utf-8')).hexdigest()
    existing_sid = config.get_session_by_prompt_hash(prompt_hash)

    if existing_sid and not force:
        console.print(f"[bold yellow]Duplicate Detected:[/bold yellow] You recently created a session with this exact prompt.")
        console.print(f"Existing Session ID: [bold cyan]{existing_sid}[/bold cyan]")
        if not typer.confirm("Are you sure you want to create a duplicate session?"):
            console.print("Session creation cancelled. Use the existing session ID above to resume.")
            raise typer.Exit()

    with console.status("[bold green]Creating session...[/bold green]"):
        common_kwargs = dict(
            prompt=prompt_text,
            title=title,
            max_acu_limit=max_acu,
            advanced_mode=advanced_mode,
            playbook_id=playbook_id,
            child_playbook_id=child_playbook_id,
            tags=tags or None,
            repos=repos or None,
            knowledge_ids=knowledge_ids or None,
            secret_ids=secret_ids or None,
            session_links=session_links or None,
            session_secrets=session_secrets,
            attachment_urls=attachment_urls or None,
            create_as_user_id=create_as_user_id,
            bypass_approval=bypass_approval,
            structured_output_schema=structured_output_schema,
        )
        if api_ver == "v1":
            resp = sessions.create_session(**common_kwargs)
        else:
            resp = sessions.create_session(
                **common_kwargs,
                devin_mode=devin_mode,
                platform=platform,
                resumable=resumable,
                structured_output_required=structured_output_required,
                memory_enabled=memory_enabled,
            )
        sid = resp.get("session_id")

        if "advanced_mode_url" in resp:
            adv_url = resp["advanced_mode_url"]
            console.print(f"[bold yellow]Advanced Mode Authorization Required![/bold yellow]")
            console.print(f"Please complete the advanced mode setup in your browser:")
            console.print(f"[bold cyan]{adv_url}[/bold cyan]")
            if typer.confirm("Open browser now?"):
                webbrowser.open(adv_url)

        if sid:
            config.current_session_id = sid
            config.save_prompt_hash(prompt_hash, sid)
            console.print(f"[green]Session created:[/green] {sid}")
            console.print(f"[bold cyan]URL:[/bold cyan] {resp.get('url')}")

            if wait:
                console.print(f"[dim]Waiting for session to complete (polling every {interval}s)...[/dim]")
                with console.status("[bold green]Running...[/bold green]") as s:
                    while True:
                        time.sleep(interval)
                        poll = sessions.get_session(sid)
                        current_status, status_detail = _extract_session_status(poll)
                        stable_state = get_stable_terminal_state(current_status, status_detail)
                        s.update(f"[bold green]Status: {current_status}[/bold green]")
                        if stable_state not in ("running", "blocked"):
                            console.print(f"[bold green]Session finished:[/bold green] {current_status}")
                            break
        else:
            console.print("[yellow]Session created, but no ID returned immediately (awaiting advanced mode setup).[/yellow]")
        
    return resp


@session_app.command("list")
@handle_api_error
def list_sessions_cmd(
    limit: int = 10,
    org: Optional[str] = typer.Option(None, "--org"),
    json_output: bool = typer.Option(False, "--json"),
    after: Optional[str] = typer.Option(None, "--after", help="Cursor for pagination (v3 only)"),
    all_pages: bool = typer.Option(False, "--all", help="Fetch all pages sequentially (v3 only)"),
):
    """List sessions."""
    if org: config.temporary_org_id = org

    if (after or all_pages) and config.api_version == "v1":
        console.print("[bold yellow]Warning:[/bold yellow] Pagination flags (--after, --all) are only supported in v3 API.")
        raise typer.Exit(1)

    items = []
    current_after = after
    current_offset = 0
    has_next = False
    next_cursor = None
    total = None

    while True:
        kwargs = {"limit": limit}
        if config.api_version == "v3" and current_after:
            kwargs["after"] = current_after
        elif config.api_version == "v1":
            kwargs["offset"] = current_offset
        
        resp = sessions.list_sessions(**kwargs)
        page_items = resp.get("items", resp.get("sessions", []))
        items.extend(page_items)
        
        if total is None:
            total = resp.get("total")

        if config.api_version == "v3":
            has_next = resp.get("has_next_page", False)
            next_cursor = resp.get("end_cursor")
        else:
            has_next = len(page_items) == limit
            current_offset += limit
            
        if not all_pages or not has_next or (config.api_version == "v3" and not next_cursor):
            break
            
        current_after = next_cursor

    for s in items:
        if isinstance(s, dict):
            st, sd = _extract_session_status(s)
            s["terminal_state"] = get_stable_terminal_state(st, sd)
            
    if not items and config.api_token and config.api_token.startswith("cog_"):
        console.print("[yellow]Warning: Service tokens (cog_) may only have visibility into sessions they explicitly created, not all organization sessions.[/yellow]")
        
    final_resp = {
        "items": items,
        "total": total if total is not None else len(items),
    }
    if not all_pages:
        final_resp["end_cursor"] = next_cursor
        final_resp["has_next_page"] = has_next

    if json_output or os.environ.get("DEVIN_OUTPUT_FORMAT") == "json":
        if os.environ.get("DEVIN_OUTPUT_FORMAT") != "json":
            print(json.dumps(final_resp, indent=2))
        return final_resp
    else:
        table = Table(title="Devin Sessions" + (f" ({total} total)" if total is not None else ""))
        table.add_column("ID", style="cyan")
        table.add_column("Status", style="magenta")
        table.add_column("Terminal State", style="blue")
        table.add_column("Title")
        for s in items:
            st, _ = _extract_session_status(s)
            table.add_row(
                s.get("session_id"),
                st,
                s.get("terminal_state"),
                s.get("title") or s.get("prompt", "")[:50]
            )
        console.print(table)
        
        if not all_pages and next_cursor:
            console.print(f"[dim]More sessions available. Next cursor: {next_cursor}[/dim]")
            console.print(f"[dim]Use --after {next_cursor} or --all to see them.[/dim]")
    
    return final_resp


@session_app.command("get")
@handle_api_error
def get_session_cmd(
    session_id: Optional[str] = typer.Argument(None),
    org: Optional[str] = typer.Option(None, "--org"),
    json_output: bool = typer.Option(False, "--json"),
):
    """Get detailed session info."""
    if org: config.temporary_org_id = org
    sid = session_id or get_current_session_id()
    resp = sessions.get_session(sid)
    if isinstance(resp, dict):
        st, sd = _extract_session_status(resp)
        resp["terminal_state"] = get_stable_terminal_state(st, sd)
    
    if json_output or os.environ.get("DEVIN_OUTPUT_FORMAT") == "json":
        if os.environ.get("DEVIN_OUTPUT_FORMAT") != "json":
            print(json.dumps(resp, indent=2))
        return resp
        
    console.print(Panel(json.dumps(resp, indent=2), title=f"Session {sid}"))
    
    return resp

@session_app.command("insights")
@handle_api_error
def session_insights_cmd(
    session_id: Optional[str] = typer.Argument(None),
    org: Optional[str] = typer.Option(None, "--org"),
    json_output: bool = typer.Option(False, "--json"),
):
    """Get technical insights for a session (ACUs, etc)."""
    if org: config.temporary_org_id = org
    sid = session_id or get_current_session_id()
    resp = sessions.get_session_insights(sid)
    
    if json_output or os.environ.get("DEVIN_OUTPUT_FORMAT") == "json":
        if os.environ.get("DEVIN_OUTPUT_FORMAT") != "json":
            print(json.dumps(resp, indent=2))
        return resp
        
    if isinstance(resp, dict) and "error" in resp:
        console.print(f"[bold yellow]Note:[/bold yellow] {resp['error']}")
        console.print("Tip: Switch to v3 with [bold cyan]devin configure[/bold cyan] or use [bold cyan]--profile [v3-profile][/bold cyan]")
    else:
        console.print(Panel(json.dumps(resp, indent=2), title=f"Insights for {sid}"))
        
    return resp

@session_app.command("cost")
@handle_api_error
def session_cost_cmd(
    session_id: Optional[str] = typer.Argument(None, help="Specific session ID to check cost for"),
    org: Optional[str] = typer.Option(None, "--org"),
    json_output: bool = typer.Option(False, "--json"),
):
    """View ACU consumption."""
    if org: config.temporary_org_id = org
    
    is_json = json_output or os.environ.get("DEVIN_OUTPUT_FORMAT") == "json"
    
    if session_id:
        if config.api_version == "v3":
            import concurrent.futures
            
            def fetch_session():
                return sessions.get_session(session_id)
                
            def fetch_consumption():
                try:
                    return consumption.get_session_consumption(session_id)
                except Exception:
                    return None
                    
            import contextvars
            with concurrent.futures.ThreadPoolExecutor(max_workers=2) as executor:
                f_session = executor.submit(contextvars.copy_context().run, fetch_session)
                f_cons = executor.submit(contextvars.copy_context().run, fetch_consumption)
                
                resp = f_session.result()
                cons_resp = f_cons.result()
        else:
            resp = sessions.get_session(session_id)
            cons_resp = None

        acus = resp.get("acus_consumed") or resp.get("acu_used")
        sess_status, _ = _extract_session_status(resp)
        cost_data = {
            "session_id": resp.get("session_id"),
            "status": sess_status,
            "acus_consumed": acus,
        }
        
        if cons_resp:
            cost_data["breakdown"] = cons_resp

        if is_json:
            if not os.environ.get("DEVIN_OUTPUT_FORMAT") == "json":
                print(json.dumps(cost_data, indent=2))
            return cost_data

        console.print(Panel(json.dumps(cost_data, indent=2), title=f"Session Cost: {session_id}"))
        if acus is None:
            console.print("[yellow]ACU data unavailable — this may be a v1 API session or a service token without cost visibility.[/yellow]")
        return cost_data
    else:
        resp = (
            consumption.get_enterprise_consumption()
            if config.api_version == "v1"
            else consumption.get_daily_consumption_breakdown()
        )
        if is_json:
            if not os.environ.get("DEVIN_OUTPUT_FORMAT") == "json":
                print(json.dumps(resp, indent=2))
            return resp
            
        console.print(Panel(json.dumps(resp, indent=2), title="Daily Consumption"))
        
    return resp

@session_app.command("message")
@handle_api_error
def send_message_cmd(
    text: Optional[str] = typer.Argument(None, help="Message text"),
    file: Optional[Path] = typer.Option(None, "--file", "-f", help="Read message from file"),
    session_id: Optional[str] = typer.Option(None, "--id"),
    org: Optional[str] = typer.Option(None, "--org"),
):
    """Send a message to a session."""
    if org: config.temporary_org_id = org
    sid = session_id or get_current_session_id()
    if file:
        if not file.exists():
            console.print(f"[bold red]Error:[/bold red] File not found: {file}")
            raise typer.Exit(1)
        msg_text = file.read_text()
    elif text:
        msg_text = text
    else:
        console.print("[bold red]Error:[/bold red] Provide message text or --file")
        raise typer.Exit(1)
    sessions.send_message(sid, msg_text)
    console.print(f"[green]Message sent to {sid}[/green]")
    return None

@session_app.command("messages")
@handle_api_error
def list_messages_cmd(
    session_id: Optional[str] = typer.Argument(None),
    org: Optional[str] = typer.Option(None, "--org"),
    json_output: bool = typer.Option(False, "--json"),
    limit: int = 100,
    after: Optional[str] = typer.Option(None, "--after", help="Cursor for pagination (v3 only)"),
    all_pages: bool = typer.Option(False, "--all", help="Fetch all pages sequentially"),
):
    """List messages in a session."""
    if org: config.temporary_org_id = org
    sid = session_id or get_current_session_id()
    
    if (after or all_pages) and config.api_version == "v1":
        console.print("[bold yellow]Warning:[/bold yellow] Pagination flags (--after, --all) for messages are limited in v1 API since it fetches the full session payload locally.")

    msgs = []
    current_after = after
    current_offset = 0
    has_next = False
    next_cursor = None
    
    while True:
        kwargs = {"limit": limit}
        if config.api_version == "v3" and current_after:
            kwargs["after"] = current_after
        elif config.api_version == "v1":
            kwargs["offset"] = current_offset
            
        resp = sessions.get_session_messages(sid, **kwargs)
        page_msgs = resp.get("items", resp.get("messages", []))
        msgs.extend(page_msgs)
        
        if config.api_version == "v3":
            has_next = resp.get("has_next_page", False)
            next_cursor = resp.get("end_cursor")
        else:
            has_next = len(page_msgs) == limit
            current_offset += limit
            
        if not all_pages or not has_next or (config.api_version == "v3" and not next_cursor):
            break
            
        current_after = next_cursor

    is_json = json_output or os.environ.get("DEVIN_OUTPUT_FORMAT") == "json"
    
    final_resp = {
        "messages": msgs,
    }
    if not all_pages and config.api_version == "v3":
        final_resp["end_cursor"] = next_cursor
        final_resp["has_next_page"] = has_next
        
    if is_json:
        if not os.environ.get("DEVIN_OUTPUT_FORMAT") == "json":
            print(json.dumps(final_resp if all_pages or next_cursor else msgs, indent=2))
        return final_resp if all_pages or next_cursor else resp
        
    for m in msgs:
        role = m.get("role") or m.get("source") or m.get("origin") or "unknown"
        content = m.get("message", "") or m.get("content", "")
        console.print(f"[bold cyan]{role}:[/bold cyan] {content}")
        console.print("---")
        
    if not all_pages and next_cursor:
        console.print(f"[dim]More messages available. Next cursor: {next_cursor}[/dim]")
        console.print(f"[dim]Use --after {next_cursor} or --all to see them.[/dim]")
        
    return final_resp if all_pages or next_cursor else resp

@session_app.command("terminate")
@handle_api_error
def terminate_session_cmd(
    session_id: Optional[str] = typer.Argument(None),
    archive: Optional[bool] = typer.Option(None, "--archive/--no-archive", help="Archive the session upon termination (v3 only)"),
    org: Optional[str] = typer.Option(None, "--org"),
):
    """Terminate an active session."""
    if org: config.temporary_org_id = org
    sid = session_id or get_current_session_id()
    if typer.confirm(f"Terminate session {sid}?"):
        if config.api_version == "v1":
            sessions.terminate_session(sid)
        else:
            sessions.terminate_session(sid, archive=archive)
        console.print(f"[green]Session {sid} terminated.[/green]")
    return None

@session_app.command("sleep")
@handle_api_error
def sleep_session_cmd(
    session_id: Optional[str] = typer.Argument(None),
    org: Optional[str] = typer.Option(None, "--org"),
):
    """Put an active session to sleep (v3 only)."""
    if org: config.temporary_org_id = org
    _require_v3("Sleep")
    sid = session_id or get_current_session_id()
    resp = sessions.sleep_session(sid)
    console.print(f"[green]Session {sid} put to sleep.[/green]")
    return resp

@session_app.command("archive")
@handle_api_error
def archive_session_cmd(
    session_id: Optional[str] = typer.Argument(None),
    org: Optional[str] = typer.Option(None, "--org"),
):
    """Archive a session (v3 only)."""
    if org: config.temporary_org_id = org
    sid = session_id or get_current_session_id()
    if typer.confirm(f"Archive session {sid}?"):
        if config.api_version == "v1":
            console.print("[bold red]Error:[/bold red] Archive is only supported in v3 API.")
            raise typer.Exit(1)
        sessions.archive_session(sid)
        console.print(f"[green]Session {sid} archived.[/green]")
    return None

@session_app.command("unarchive")
@handle_api_error
def unarchive_session_cmd(
    session_id: Optional[str] = typer.Argument(None),
    org: Optional[str] = typer.Option(None, "--org"),
):
    """Unarchive a session (v3 only)."""
    if org: config.temporary_org_id = org
    _require_v3("Unarchive")
    sid = session_id or get_current_session_id()
    resp = sessions.unarchive_session(sid)
    console.print(f"[green]Session {sid} unarchived.[/green]")
    return resp

@session_app.command("attachments")
@handle_api_error
def get_session_attachments_cmd(
    session_id: Optional[str] = typer.Argument(None),
    org: Optional[str] = typer.Option(None, "--org"),
    json_output: bool = typer.Option(False, "--json"),
):
    """Get session attachments."""
    if org: config.temporary_org_id = org
    sid = session_id or get_current_session_id()
    resp = sessions.get_session_attachments(sid)
    
    if json_output or os.environ.get("DEVIN_OUTPUT_FORMAT") == "json":
        if os.environ.get("DEVIN_OUTPUT_FORMAT") != "json":
            print(json.dumps(resp, indent=2))
        return resp
        
    console.print(Panel(json.dumps(resp, indent=2), title=f"Attachments for {sid}"))
    return resp

@session_app.command("tags")
@handle_api_error
def get_session_tags_cmd(
    session_id: Optional[str] = typer.Argument(None),
    org: Optional[str] = typer.Option(None, "--org"),
    json_output: bool = typer.Option(False, "--json"),
):
    """Get session tags (v3 only)."""
    if org: config.temporary_org_id = org
    sid = session_id or get_current_session_id()
    if config.api_version == "v1":
        console.print("[bold red]Error:[/bold red] Tags fetching is only supported in v3 API.")
        raise typer.Exit(1)
        
    resp = sessions.get_session_tags(sid)
    
    if json_output or os.environ.get("DEVIN_OUTPUT_FORMAT") == "json":
        if os.environ.get("DEVIN_OUTPUT_FORMAT") != "json":
            print(json.dumps(resp, indent=2))
        return resp
        
    console.print(Panel(json.dumps(resp, indent=2), title=f"Tags for {sid}"))
    return resp

def parse_duration(duration_str: str) -> float:
    if not duration_str:
        return 0.0
    duration_str = duration_str.strip().lower()
    val = 0.0
    if duration_str.endswith("s"):
        val = float(duration_str[:-1])
    elif duration_str.endswith("m"):
        val = float(duration_str[:-1]) * 60
    elif duration_str.endswith("h"):
        val = float(duration_str[:-1]) * 3600
    else:
        try:
            val = float(duration_str)
        except ValueError:
            raise ValueError(f"Invalid duration format: '{duration_str}'. Use format like 10s, 5m, 1h.")
    if val < 0:
        raise ValueError("Timeout duration cannot be negative.")
    return val


@session_app.command("wait")
@handle_api_error
def wait_session_cmd(
    session_id: Optional[str] = typer.Argument(None, help="Session ID to wait for (defaults to active session)"),
    until: str = typer.Option("completed", "--until", help="Terminal state to wait for (completed | terminal)"),
    timeout: str = typer.Option("1h", "--timeout", help="Timeout duration (e.g. 10s, 5m, 1h)"),
    interval: int = typer.Option(5, "--interval", help="Polling interval in seconds"),
    org: Optional[str] = typer.Option(None, "--org"),
):
    """Block until the session reaches a terminal state or the desired state."""
    if org: config.temporary_org_id = org
    sid = session_id or get_current_session_id()
    
    until = until.lower()
    if until not in ("completed", "terminal"):
        console.print(f"[bold red]Error:[/bold red] --until must be 'completed' or 'terminal'.")
        raise typer.Exit(1)
        
    try:
        timeout_seconds = parse_duration(timeout)
    except ValueError as e:
        console.print(f"[bold red]Error:[/bold red] {e}")
        raise typer.Exit(1)
        
    start_time = time.time()
    
    console.print(f"[dim]Waiting for session {sid} to reach '{until}' (timeout {timeout}, polling every {interval}s)...[/dim]")
    
    try:
        with console.status(f"[bold green]Waiting for session {sid}...[/bold green]") as status:
            while True:
                elapsed = time.time() - start_time
                if timeout_seconds > 0 and elapsed >= timeout_seconds:
                    console.print(f"\n[bold red]Timeout:[/bold red] Timed out waiting for session {sid} after {timeout}")
                    raise typer.Exit(1)
                    
                try:
                    resp = sessions.get_session(sid)
                except Exception as e:
                    console.print(f"\n[bold red]Error fetching session:[/bold red] {e}")
                    raise typer.Exit(1)
                    
                status_enum, status_detail = _extract_session_status(resp)
                term_state = get_stable_terminal_state(status_enum, status_detail)
                
                status.update(f"[bold green]Current Status: {status_enum} (Terminal State: {term_state})[/bold green]")
                
                if term_state != "running" and term_state != "blocked":
                    if until == "completed" and term_state == "completed":
                        console.print(f"\n[bold green]Success:[/bold green] Session {sid} completed successfully.")
                        raise typer.Exit(0)
                    elif until == "completed" and term_state != "completed":
                        console.print(f"\n[bold red]Failed:[/bold red] Session {sid} finished but reached non-completed terminal state '{term_state}'")
                        raise typer.Exit(1)
                    elif until == "terminal":
                        console.print(f"\n[bold green]Terminal State Reached:[/bold green] Session {sid} reached state '{term_state}'.")
                        if term_state == "completed":
                            raise typer.Exit(0)
                        else:
                            raise typer.Exit(1)
                
                time_to_wait = min(interval, timeout_seconds - elapsed) if timeout_seconds > 0 else interval
                if time_to_wait <= 0:
                    continue
                time.sleep(time_to_wait)
    except KeyboardInterrupt:
        console.print("\n[dim]Wait interrupted.[/dim]")
        raise typer.Exit(130)


# --- Knowledge ---
@knowledge_app.command("list")
@handle_api_error
def list_knowledge_cmd(org: Optional[str] = typer.Option(None, "--org")):
    """List knowledge notes."""
    if org: config.temporary_org_id = org
    resp = knowledge.list_knowledge()
    items = resp.get("items", resp.get("notes", resp.get("knowledge", [])))
    table = Table(title="Knowledge Base")
    table.add_column("ID", style="cyan")
    table.add_column("Name")
    for item in items:
        table.add_row(item.get("note_id") or item.get("id") or "", item.get("title") or item.get("name") or "")
    console.print(table)

    return resp
@knowledge_app.command("create")
@handle_api_error
def create_knowledge_cmd(
    title: str, 
    body: str, 
    trigger: str = typer.Option("", "--trigger", help="Trigger description"),
    org: Optional[str] = typer.Option(None, "--org"),
):
    """Create a knowledge note."""
    if org: config.temporary_org_id = org
    resp = knowledge.create_knowledge(title=title, body=body, trigger=trigger)
    console.print(f"[green]Created note:[/green] {resp.get('note_id') or resp.get('id')}")
    
    return resp
    
    
@knowledge_app.command("get")
@handle_api_error
def get_knowledge_cmd(
    knowledge_id: str,
    org: Optional[str] = typer.Option(None, "--org"),
):
    """Get detailed content of a knowledge note."""
    if org: config.temporary_org_id = org
    resp = knowledge.get_knowledge(knowledge_id)
    console.print(Panel(json.dumps(resp, indent=2), title=f"Knowledge: {knowledge_id}"))
    return resp

@knowledge_app.command("delete")
@handle_api_error
def delete_knowledge_cmd(
    knowledge_id: str,
    org: Optional[str] = typer.Option(None, "--org"),
):
    """Delete a knowledge note."""
    if org: config.temporary_org_id = org
    if typer.confirm(f"Delete knowledge {knowledge_id}?"):
        knowledge.delete_knowledge(knowledge_id)
        console.print(f"[green]Knowledge {knowledge_id} deleted.[/green]")
        
    return None

# --- Playbooks ---
@playbook_app.command("list")
@handle_api_error
def list_playbooks_cmd(
    org: Optional[str] = typer.Option(None, "--org"),
    json_output: bool = typer.Option(False, "--json", help="Output raw JSON"),
):
    """List team playbooks."""
    if org: config.temporary_org_id = org
    resp = playbooks.list_playbooks()
    items = resp.get("items", []) if isinstance(resp, dict) else resp
    
    if json_output:
        if os.environ.get("DEVIN_OUTPUT_FORMAT") != "json":
            print(json.dumps(items, indent=2))
            return None
        return resp

    table = Table(title="Playbooks")
    table.add_column("ID", style="cyan", no_wrap=True)
    table.add_column("Title")
    for item in items:
        if isinstance(item, dict):
            table.add_row(item.get("playbook_id", ""), item.get("title", ""))
    console.print(table)
    return resp

@playbook_app.command("update")
@handle_api_error
def update_playbook_cmd(
    playbook_id: str,
    title: str,
    body: Optional[str] = typer.Option(None, "--body"),
    macro: Optional[str] = typer.Option(None, "--macro"),
    org: Optional[str] = typer.Option(None, "--org"),
):
    """Update a team playbook."""
    body_bytes = len(body.encode('utf-8')) if body else 0
    if body_bytes > 500 * 1024:
        console.print(f"[bold yellow]Warning:[/bold yellow] Playbook body is {body_bytes / 1024:.1f}KB. Devin API may reject payloads > 500KB.")
        if not typer.confirm("Attempt to send anyway?"):
            raise typer.Exit()
            
    if org: config.temporary_org_id = org
    resp = playbooks.update_playbook(playbook_id, title=title, body=body, macro=macro)
    console.print(f"[green]Playbook updated:[/green] {playbook_id}")
    
    return resp

@playbook_app.command("create")
@handle_api_error
def create_playbook_cmd(
    title: str, 
    body: str, 
    macro: Optional[str] = None,
    org: Optional[str] = typer.Option(None, "--org"),
):
    """Create a new team playbook."""
    body_bytes = len(body.encode('utf-8')) if body else 0
    if body_bytes > 500 * 1024:
        console.print(f"[bold yellow]Warning:[/bold yellow] Playbook body is {body_bytes / 1024:.1f}KB. Devin API may reject payloads > 500KB.")
        if not typer.confirm("Attempt to send anyway?"):
            raise typer.Exit()
            
    if org: config.temporary_org_id = org
    resp = playbooks.create_playbook(title, body, macro)
    console.print(f"[green]Playbook created:[/green] {resp.get('playbook_id')}")
    
    return resp

@playbook_app.command("delete")
@handle_api_error
def delete_playbook_cmd(
    playbook_id: str,
    org: Optional[str] = typer.Option(None, "--org"),
):
    """Delete a team playbook."""
    if org: config.temporary_org_id = org
    if typer.confirm(f"Delete playbook {playbook_id}?"):
        playbooks.delete_playbook(playbook_id)
        console.print(f"[green]Playbook {playbook_id} deleted.[/green]")
    return None

# --- Secrets ---
@secret_app.command("list")
@handle_api_error
def list_secrets_cmd(
    org: Optional[str] = typer.Option(None, "--org"),
    json_output: bool = typer.Option(False, "--json"),
):
    """List organization secrets."""
    if org: config.temporary_org_id = org
    resp = secrets.list_secrets()
    if isinstance(resp, dict):
        items = resp.get("secrets", resp.get("items", []))
    elif isinstance(resp, list):
        items = resp
    else:
        console.print(f"[yellow]Unexpected response format: {type(resp).__name__}[/yellow]")
        items = []
    if json_output:
        if os.environ.get("DEVIN_OUTPUT_FORMAT") != "json":
            print(json.dumps(items, indent=2))
            return None
        return resp
    table = Table(title="Secrets")
    table.add_column("ID", style="cyan")
    table.add_column("Name")
    for item in items:
        if isinstance(item, dict):
            table.add_row(item.get("secret_id") or item.get("id", ""), item.get("key") or item.get("name", ""))
    console.print(table)
    return resp

@secret_app.command("delete")
@handle_api_error
def delete_secret_cmd(
    secret_id: str,
    org: Optional[str] = typer.Option(None, "--org"),
):
    """Delete an organization secret."""
    if org: config.temporary_org_id = org
    if typer.confirm(f"Delete secret {secret_id}?"):
        secrets.delete_secret(secret_id)
        console.print(f"[green]Secret {secret_id} deleted.[/green]")
    return None

@secret_app.command("create")
@handle_api_error
def create_secret_cmd(
    name: str,
    value: str,
    secret_type: str = typer.Option("key-value", "--type", help="Secret type (e.g. key-value, cookie)"),
    is_sensitive: bool = typer.Option(True, "--is-sensitive/--no-sensitive", help="Mask secret value in logs"),
    note: str = typer.Option("", "--note", help="Optional note describing the secret"),
    org: Optional[str] = typer.Option(None, "--org"),
):
    """Create an organization secret."""
    if org: config.temporary_org_id = org
    if config.api_version == "v1":
        secrets.create_secret(key=name, value=value, secret_type=secret_type, sensitive=is_sensitive, note=note)
    else:
        secrets.create_secret(key=name, value=value, secret_type=secret_type, is_sensitive=is_sensitive, note=note or None)
    console.print(f"[green]Secret '{name}' created.[/green]")
    return None

# --- Schedules ---
@schedule_app.command("list")
@handle_api_error
def list_schedules_cmd(
    limit: int = typer.Option(100, "--limit"),
    offset: int = typer.Option(0, "--offset"),
    org: Optional[str] = typer.Option(None, "--org"),
    json_output: bool = typer.Option(False, "--json"),
):
    """List recurring schedules."""
    if org: config.temporary_org_id = org
    resp = schedules.list_schedules(limit=limit, offset=offset)
    if json_output or os.environ.get("DEVIN_OUTPUT_FORMAT") == "json":
        if os.environ.get("DEVIN_OUTPUT_FORMAT") != "json":
            print(json.dumps(resp, indent=2))
        return resp
    items = resp.get("schedules", resp.get("items", []))
    table = Table(title="Schedules")
    table.add_column("ID", style="cyan")
    table.add_column("Title")
    table.add_column("Cron")
    for item in items:
        schedule_id = str(item.get("id") or item.get("scheduled_session_id") or "")
        title = str(item.get("name") or item.get("title") or "")
        cron = str(item.get("frequency") or item.get("cron") or "")
        table.add_row(schedule_id, title, cron)
    console.print(table)
    return resp

@schedule_app.command("create")
@handle_api_error
def create_schedule_cmd(
    prompt: str,
    cron: str,
    title: Optional[str] = typer.Argument(None),
    name: Optional[str] = typer.Option(None, "--name", "-n", help="Schedule name"),
    playbook_id: Optional[str] = typer.Option(None, "--playbook-id"),
    org: Optional[str] = typer.Option(None, "--org"),
):
    """Create a recurring schedule."""
    if org: config.temporary_org_id = org
    resp = schedules.create_schedule(prompt=prompt, cron=cron, title=name or title, playbook_id=playbook_id)
    schedule_id = resp.get('id') or resp.get('scheduled_session_id')
    console.print(f"[green]Created schedule:[/green] {schedule_id}")
    return resp

@schedule_app.command("get")
@handle_api_error
def get_schedule_cmd(
    schedule_id: str,
    org: Optional[str] = typer.Option(None, "--org"),
    json_output: bool = typer.Option(False, "--json"),
):
    """Get a schedule by ID."""
    if org: config.temporary_org_id = org
    return _emit_output(schedules.get_schedule(schedule_id), f"Schedule {schedule_id}", json_output)

@schedule_app.command("update")
@handle_api_error
def update_schedule_cmd(
    schedule_id: str,
    name: Optional[str] = typer.Option(None, "--name"),
    prompt: Optional[str] = typer.Option(None, "--prompt"),
    cron: Optional[str] = typer.Option(None, "--cron"),
    enabled: Optional[bool] = typer.Option(None, "--enabled/--disabled"),
    org: Optional[str] = typer.Option(None, "--org"),
    json_output: bool = typer.Option(False, "--json"),
):
    """Update a schedule."""
    if org: config.temporary_org_id = org
    resp = schedules.update_schedule(schedule_id, prompt=prompt, cron=cron, name=name, enabled=enabled)
    return _emit_output(resp, f"Updated Schedule {schedule_id}", json_output)

@schedule_app.command("delete")
@handle_api_error
def delete_schedule_cmd(
    schedule_id: str,
    org: Optional[str] = typer.Option(None, "--org"),
):
    """Delete a schedule."""
    if org: config.temporary_org_id = org
    if typer.confirm(f"Delete schedule {schedule_id}?"):
        schedules.delete_schedule(schedule_id)
        console.print(f"[green]Schedule {schedule_id} deleted.[/green]")
    return None

# --- Repositories ---
@repo_app.command("list")
@handle_api_error
def list_repos_cmd(
    org: Optional[str] = typer.Option(None, "--org"),
    json_output: bool = typer.Option(False, "--json"),
    after: Optional[str] = typer.Option(None, "--after", help="Cursor for pagination"),
    all_pages: bool = typer.Option(False, "--all", help="Fetch all pages sequentially"),
):
    """List repositories indexed for Devin."""
    if org: config.temporary_org_id = org
    
    items = []
    current_after = after
    has_next = False
    next_cursor = None
    
    while True:
        resp = repositories.list_repositories(after=current_after)
        page_items = []
        if isinstance(resp, list):
            page_items = resp
            has_next = False
            next_cursor = None
        elif isinstance(resp, dict):
            page_items = resp.get("repositories") or resp.get("items") or resp.get("data") or []
            has_next = resp.get("has_next_page", False)
            next_cursor = resp.get("end_cursor") or resp.get("next_cursor")
        else:
            page_items = []
            has_next = False
            next_cursor = None
            
        items.extend(page_items)
        
        if not all_pages or not has_next or not next_cursor:
            break
            
        current_after = next_cursor

    final_resp = {
        "repositories": items,
        "end_cursor": next_cursor if not all_pages else None,
        "has_next_page": has_next if not all_pages else False
    }

    if json_output or os.environ.get("DEVIN_OUTPUT_FORMAT") == "json":
        if os.environ.get("DEVIN_OUTPUT_FORMAT") != "json":
            print(json.dumps(final_resp, indent=2))
        return final_resp
        
    table = Table(title="Repositories")
    table.add_column("Path", style="cyan")
    table.add_column("Indexed", style="green")
    for item in items:
        path = (
            item.get("repo_path")
            or item.get("repository_path")
            or item.get("repo_name")
            or item.get("full_name")
            or item.get("path")
            or item.get("name")
            or ""
        )
        indexing_status = item.get("indexing_status") or {}
        indexed = (
            indexing_status.get("indexing_enabled")
            or item.get("is_indexed")
            or item.get("indexed")
        )
        table.add_row(path, "Yes" if indexed else "No")
    console.print(table)
    
    if has_next and not all_pages:
        console.print(f"[dim]More pages available. Use --after {next_cursor} to fetch next page, or --all to fetch all.[/dim]")
        
    return final_resp


@repo_app.command("status")
@handle_api_error
def status_repo_cmd(
    paths: List[str] = typer.Argument(..., help="Repository paths (owner/repo)"),
    org: Optional[str] = typer.Option(None, "--org"),
    json_output: bool = typer.Option(False, "--json"),
):
    """Get indexing status for one or more repositories."""
    if org:
        config.temporary_org_id = org
        config.runtime.org_id = org
    
    results = []
    exit_code = 0
    
    from concurrent.futures import ThreadPoolExecutor
    import contextvars

    def fetch_status(path):
        try:
            resp = repositories.get_indexing_status(path)
            if isinstance(resp, dict):
                if "repo_path" not in resp:
                    resp["repo_path"] = path
                indexing_enabled = resp.get("indexing_enabled", False)
                item_exit = 0 if indexing_enabled else 1
            else:
                resp = {"repo_path": path, "indexing_enabled": False, "raw": resp}
                item_exit = 1
            return (path, resp, item_exit, None)
        except Exception as e:
            return (path, None, None, e)

    results_map = {}
    errors_map = {}
    exit_codes_map = {}
    
    max_workers = min(10, len(paths))
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        futures = {executor.submit(contextvars.copy_context().run, fetch_status, path): path for path in paths}
        for future in futures:
            path = futures[future]
            try:
                p, resp, item_exit, err = future.result()
                if err:
                    errors_map[path] = err
                else:
                    results_map[path] = resp
                    exit_codes_map[path] = item_exit
            except Exception as ex:
                errors_map[path] = ex

    for path in paths:
        if path in errors_map:
            e = errors_map[path]
            if isinstance(e, APIError):
                if e.status_code == 404:
                    resp = {
                        "repo_path": path,
                        "indexing_enabled": False,
                        "error": "Not registered in Devin (404)"
                    }
                    results.append(resp)
                    if len(paths) == 1:
                        exit_code = 2
                else:
                    if len(paths) == 1:
                        is_json = os.environ.get("DEVIN_OUTPUT_FORMAT") == "json" or json_output
                        if is_json:
                            try:
                                err_json = e.response.json()
                            except Exception:
                                err_json = {"error": str(e)}
                            print(json.dumps(err_json, indent=2))
                        else:
                            console.print(f"[bold red]API Error:[/bold red] {e}")
                        raise typer.Exit(3)
                    else:
                        results.append({
                            "repo_path": path,
                            "indexing_enabled": False,
                            "error": str(e)
                        })
                        exit_code = 3
            else:
                if len(paths) == 1:
                    is_json = os.environ.get("DEVIN_OUTPUT_FORMAT") == "json" or json_output
                    if is_json:
                        print(json.dumps({"error": str(e)}, indent=2))
                    else:
                        console.print(f"[bold red]Error:[/bold red] {e}")
                    raise typer.Exit(3)
                else:
                    results.append({
                        "repo_path": path,
                        "indexing_enabled": False,
                        "error": str(e)
                    })
                    exit_code = 3
        else:
            resp = results_map[path]
            item_exit = exit_codes_map[path]
            results.append(resp)
            if len(paths) == 1:
                exit_code = item_exit
                    
    if len(paths) == 1:
        final_result = results[0]
    else:
        final_result = {"results": results}

    is_json = json_output or os.environ.get("DEVIN_OUTPUT_FORMAT") == "json"
    if is_json:
        if not os.environ.get("DEVIN_OUTPUT_FORMAT") == "json":
            print(json.dumps(final_result, indent=2))
        return final_result
            
    if len(paths) == 1:
        res = results[0]
        if "error" in res:
            console.print(f"[bold red]Error:[/bold red] {res['error']}")
        else:
            console.print(Panel(json.dumps(res, indent=2), title=f"Status for {paths[0]}"))
    else:
        table = Table(title="Repository Indexing Status")
        table.add_column("Path", style="cyan")
        table.add_column("Indexing Enabled", style="magenta")
        table.add_column("Status / Details")
        
        for res in results:
            path = res.get("repo_path", "")
            enabled = "Yes" if res.get("indexing_enabled") else "No"
            
            if "error" in res:
                details = f"[red]{res['error']}[/red]"
            else:
                latest = (
                    res.get("latest_index")
                    or (res.get("latest_indexes")[0] if res.get("latest_indexes") else None)
                    or res.get("latest_completed_search_index_job")
                    or {}
                )
                status = latest.get("status", "unknown") if latest else "N/A"
                branch = latest.get("branch_name") or latest.get("branch", "") if latest else ""
                details = f"Status: {status}" + (f" ({branch})" if branch else "")
                
            table.add_row(path, enabled, details)
        console.print(table)
        
    if len(paths) == 1:
        raise typer.Exit(exit_code)
    else:
        if exit_code >= 3:
            raise typer.Exit(exit_code)
        return final_result


@repo_app.command("index")
@handle_api_error
def index_repo_cmd(
    path: str,
    org: Optional[str] = typer.Option(None, "--org"),
):
    """Index a repository."""
    if org: config.temporary_org_id = org
    repositories.index_repository(path)
    console.print(f"[green]Indexing started for {path}[/green]")

    return None

# --- Attachments ---
@attachment_app.command("upload")
@handle_api_error
def upload_attachment_cmd(
    path: Path,
    org: Optional[str] = typer.Option(None, "--org"),
):
    """Upload a file to Devin."""
    if org: config.temporary_org_id = org
    resp = attachments.upload_file(str(path))
    console.print(f"[green]Uploaded:[/green] {resp}")
    return resp

@attachment_app.command("download")
@handle_api_error
def download_attachment_cmd(
    uuid: str, 
    name: str, 
    output: Optional[Path] = typer.Option(None, "--output", "-o"),
    org: Optional[str] = typer.Option(None, "--org"),
):
    """Download an attachment."""
    if org: config.temporary_org_id = org
    content = attachments.download_attachment(uuid, name)
    out_path = output or Path(name)
    if isinstance(content, str):
        out_path.write_text(content)
    else:
        out_path.write_bytes(content)
    console.print(f"[green]Downloaded to:[/green] {out_path}")

    return None

# --- Enterprise Discovery ---
@enterprise_app.command("whoami")
@handle_api_error
def whoami_cmd():
    """Show current identity details."""
    resp = members.get_self()
    console.print(Panel(json.dumps(resp, indent=2), title="Who Am I"))

    return resp
@enterprise_app.command("list-orgs")
@handle_api_error
def list_orgs_cmd():
    """List all accessible organizations."""
    resp = organizations.list_organizations()
    console.print(Panel(json.dumps(resp, indent=2), title="Organizations"))

    return resp
# --- Global Commands ---
@app.command("use")
def use_session_cmd(session_id: str):
    """Switch the current active session."""
    config.current_session_id = session_id
    console.print(f"[green]Switched to session {session_id}[/green]")
    return {"current_session_id": session_id}

@app.command("status")
@handle_api_error
def status_cmd():
    """Show the status of the current active session."""
    sid = get_current_session_id()
    resp = sessions.get_session(sid)
    status_val, _ = _extract_session_status(resp)
    status = status_val or "unknown"
    title  = resp.get("title") or resp.get("prompt", "")[:60]
    url    = resp.get("url", "")
    acus   = resp.get("acus_consumed") or resp.get("acu_used")

    color = {"running": "green", "stopped": "red", "paused": "yellow"}.get(status, "cyan")
    console.print(f"[bold]Session:[/bold] [cyan]{sid}[/cyan]")
    console.print(f"[bold]Status:[/bold]  [{color}]{status}[/{color}]")
    if title:
        console.print(f"[bold]Title:[/bold]   {title}")
    if acus is not None:
        console.print(f"[bold]ACUs:[/bold]    {acus}")
    if url:
        console.print(f"[bold]URL:[/bold]     [underline]{url}[/underline]")

    return resp
@app.command("open")
@handle_api_error
def open_cmd(
    session_id: Optional[str] = typer.Argument(None, help="Session ID to open (defaults to active session)"),
):
    """Open the active session in your browser."""
    sid = session_id or get_current_session_id()
    resp = sessions.get_session(sid)
    url = resp.get("url")
    if not url:
        console.print("[bold red]Error:[/bold red] No URL available for this session.")
        raise typer.Exit(1)
    webbrowser.open(url)
    console.print(f"[green]Opened:[/green] {url}")

    return resp

@session_app.command("watch")
@handle_api_error
def watch_session_cmd(
    session_id: Optional[str] = typer.Argument(None, help="Session ID to watch (defaults to active session)"),
    interval: int = typer.Option(3, "--interval", "-i", help="Polling interval in seconds"),
    org: Optional[str] = typer.Option(None, "--org"),
):
    """Live-watch a session — polls status and streams new messages."""
    if org: config.temporary_org_id = org
    sid = session_id or get_current_session_id()

    backoff = interval

    def build_status_panel(resp: dict) -> Panel:
        st, _ = _extract_session_status(resp)
        status_val = st or "unknown"
        title_val  = resp.get("title") or resp.get("prompt", "")[:60]
        acus       = resp.get("acus_consumed") or resp.get("acu_used", "n/a")
        color      = {"running": "green", "stopped": "red", "paused": "yellow", "suspended": "yellow",
                      "finished": "blue", "exit": "blue", "blocked": "red", "error": "red"}.get(status_val, "cyan")
        text = Text()
        text.append("Session: ", style="bold")
        text.append(f"{sid}\n", style="cyan")
        text.append("Status:  ", style="bold")
        text.append(f"{status_val}\n", style=color)
        if title_val:
            text.append(f"Title:   {title_val}\n")
        text.append(f"ACUs:    {acus}\n")
        so = resp.get("structured_output")
        if so:
            text.append("\nStructured Output:\n", style="bold")
            text.append(json.dumps(so, indent=2))
        text.append("\nPress Ctrl+C to stop watching.", style="dim")

    console.print(f"[bold cyan]Watching session {sid}[/bold cyan] (Ctrl+C to stop)")

    with Live(console=console, refresh_per_second=4) as live:
        try:
            while True:
                resp = sessions.get_session(sid)
                live.update(build_status_panel(resp))

                st_val, sd_val = _extract_session_status(resp)
                if get_stable_terminal_state(st_val, sd_val) not in ("running", "blocked"):
                    live.update(build_status_panel(resp))
                    break

                time.sleep(min(backoff, 30))
                backoff = min(backoff * 1.5, 30)
        except KeyboardInterrupt:
            console.print("\n[dim]Watch stopped.[/dim]")
            return

    final_st, _ = _extract_session_status(resp)
    console.print(f"[bold green]Session {final_st}![/bold green]")
    return resp

# --- Flat top-level aliases (backward compat with 0.1.x command structure) ---

@app.command("watch", hidden=True)
@handle_api_error
def watch_cmd(
    session_id: Optional[str] = typer.Argument(None),
    interval: int = typer.Option(3, "--interval", "-i"),
):
    """Alias for: devin sessions watch"""
    return watch_session_cmd(session_id=session_id, interval=interval, org=None)

@app.command("message")
@handle_api_error
def message_cmd(
    text: Optional[str] = typer.Argument(None, help="Message to send"),
    file: Optional[Path] = typer.Option(None, "--file", "-f", help="Read message from file"),
    session_id: Optional[str] = typer.Option(None, "--id"),
):
    """Send a message to the active session."""
    sid = session_id or get_current_session_id()
    if file:
        if not file.exists():
            console.print(f"[bold red]Error:[/bold red] File not found: {file}")
            raise typer.Exit(1)
        msg_text = file.read_text()
    elif text:
        msg_text = text
    else:
        console.print("[bold red]Error:[/bold red] Provide message text or --file")
        raise typer.Exit(1)
    sessions.send_message(sid, msg_text)
    console.print(f"[green]Message sent to {sid}[/green]")
    return None

@app.command("terminate")
@handle_api_error
def terminate_cmd(
    session_id: Optional[str] = typer.Argument(None),
):
    """Terminate the active session."""
    sid = session_id or get_current_session_id()
    if typer.confirm(f"Terminate session {sid}?"):
        sessions.terminate_session(sid)
        console.print(f"[green]Session {sid} terminated.[/green]")
    return None

@app.command("list-sessions")
@handle_api_error
def list_sessions_top_cmd(
    limit: int = typer.Option(10, "--limit", "-n"),
    json_output: bool = typer.Option(False, "--json"),
):
    """List recent sessions (alias for: devin sessions list)."""
    resp = sessions.list_sessions(limit=limit)
    sess_list = resp.get("items", resp.get("sessions", []))
    if json_output:
        if os.environ.get("DEVIN_OUTPUT_FORMAT") != "json":
            print(json.dumps(sess_list, indent=2))
            return None
        return resp
    table = Table(title="Devin Sessions")
    table.add_column("ID", style="cyan")
    table.add_column("Status", style="magenta")
    table.add_column("Title")
    for s in sess_list:
        st_val, _ = _extract_session_status(s)
        table.add_row(s.get("session_id"), st_val, s.get("title") or s.get("prompt", "")[:50])
    console.print(table)
    return resp

@app.command("create-session")
@handle_api_error
def create_session_top_cmd(
    prompt: str = typer.Argument(..., help="The prompt for the session"),
    title: Optional[str] = typer.Option(None, "--title", "-t"),
    devin_mode: Optional[str] = typer.Option(None, "--devin-mode", "--mode", "--model", help="Devin agent mode / model: normal | fast | lite | ultra | fusion (v3 only)"),
    platform: Optional[str] = typer.Option(None, "--platform", help="VM platform or outpost pool name (v3 only)"),
    resumable: Optional[bool] = typer.Option(None, "--resumable/--no-resumable", help="Preserve session VM state after stopping (v3 only)"),
    wait: bool = typer.Option(False, "--wait", "-w", help="Block until the session completes"),
    interval: int = typer.Option(5, "--interval"),
    force: bool = typer.Option(False, "--force"),
):
    """Create a new session (alias for: devin sessions create)."""
    return create_session_cmd(prompt=prompt, file=None, title=title, devin_mode=devin_mode, platform=platform,
                       resumable=resumable, org=None, max_acu=None,
                       advanced_mode=None, playbook_id=None, child_playbook_id=None,
                       tags=None, repos=None, knowledge_ids=None, secret_ids=None,
                       session_secrets_raw=None, session_links=None, attachment_urls=None, create_as_user_id=None,
                       bypass_approval=False, structured_output_schema=None,
                       structured_output_required=None, memory_enabled=None, force=force, wait=wait, interval=interval)

@app.command("upload")
@handle_api_error
def upload_cmd(path: Path = typer.Argument(..., help="File to upload")):
    """Upload a file to Devin."""
    resp = attachments.upload_file(str(path))
    console.print(f"[green]Uploaded:[/green] {resp}")

    return resp
@app.command("list-knowledge")
@handle_api_error
def list_knowledge_top_cmd():
    """List knowledge notes (alias for: devin knowledge list)."""
    resp = knowledge.list_knowledge()
    items = resp.get("items", resp.get("notes", resp.get("knowledge", [])))
    table = Table(title="Knowledge Base")
    table.add_column("ID", style="cyan")
    table.add_column("Title")
    for item in items:
        table.add_row(item.get("note_id") or item.get("id") or "", item.get("title") or item.get("name") or "")
    console.print(table)

    return resp
@app.command("attach")
@handle_api_error
def attach_cmd(
    file: Path = typer.Argument(..., help="Context file to upload and attach"),
    prompt: str = typer.Argument(..., help="Task prompt to include with the attachment"),
    title: Optional[str] = typer.Option(None, "--title", "-t"),
    wait: bool = typer.Option(False, "--wait", "-w"),
    interval: int = typer.Option(5, "--interval"),
    force: bool = typer.Option(False, "--force"),
):
    """Upload a context file and start a session using it."""
    with console.status("[bold green]Uploading file...[/bold green]"):
        upload_resp = attachments.upload_file(str(file))
    url = upload_resp.strip('"') if isinstance(upload_resp, str) else str(upload_resp)
    console.print(f"[green]Uploaded:[/green] {url}")
    full_prompt = f"{prompt}\n\nATTACHMENT: \"{url}\""
    return create_session_cmd(prompt=full_prompt, file=None, title=title, devin_mode=None, platform=None,
                       resumable=None, org=None, max_acu=None, advanced_mode=None, playbook_id=None,
                       child_playbook_id=None, tags=None, repos=None, knowledge_ids=None, secret_ids=None,
                       session_secrets_raw=None, session_links=None, attachment_urls=None, create_as_user_id=None,
                       bypass_approval=False, structured_output_schema=None,
                       structured_output_required=None, memory_enabled=None, force=force, wait=wait, interval=interval)

@app.command("update-tags")
@handle_api_error
def update_tags_cmd(
    session_id: Optional[str] = typer.Argument(None),
    tags: List[str] = typer.Option(..., "--tag", "-t", help="Tags to set (can repeat)"),
):
    """Update tags for a session."""
    sid = session_id or get_current_session_id()
    sessions.update_session_tags(sid, tags)
    console.print(f"[green]Tags updated for session {sid}.[/green]")

    return None

@app.command("history")
@handle_api_error
def history_cmd():
    """Show the locally cached current session ID."""
    sid = config.current_session_id
    if sid:
        console.print(f"Current local session: [cyan]{sid}[/cyan]")
    else:
        console.print("No current local session.")
    return {"current_session_id": sid}

@app.command("messages")
@handle_api_error
def messages_cmd(
    session_id: Optional[str] = typer.Argument(None),
):
    """Show conversation history for a session."""
    sid = session_id or get_current_session_id()
    resp = sessions.get_session_messages(sid)
    msgs = resp.get("items", resp.get("messages", []))
    console.print(f"[bold]Conversation for Session {sid}[/bold]")
    console.print("─" * 40)
    for m in msgs:
        role = m.get("role") or m.get("source") or m.get("origin") or "unknown"
        content = m.get("message", "") or m.get("content", "")
        console.print(f"[bold cyan]{role}:[/bold cyan] {content}")

    return resp

@app.command("get-session")
@handle_api_error
def get_session_top_cmd(
    session_id: Optional[str] = typer.Argument(None),
):
    """Get details for a session."""
    sid = session_id or get_current_session_id()
    resp = sessions.get_session(sid)
    st_val, _ = _extract_session_status(resp)
    console.print(Panel(
        f"[bold]Status:[/bold] {st_val}\n"
        f"[bold]URL:[/bold] {resp.get('url')}\n"
        f"Created: {resp.get('created_at')}",
        title=f"Session {sid}"
    ))
    if resp.get("structured_output"):
        console.print("[bold]Structured Output:[/bold]")
        console.print(json.dumps(resp["structured_output"], indent=2))
        
    return resp

@app.command("update-knowledge")
@handle_api_error
def update_knowledge_cmd(
    knowledge_id: str = typer.Argument(...),
    name: Optional[str] = typer.Option(None, "--name"),
    body: Optional[str] = typer.Option(None, "--body"),
    trigger: Optional[str] = typer.Option(None, "--trigger"),
):
    """Update an existing knowledge entry."""
    knowledge.update_knowledge(knowledge_id, title=name, body=body, trigger=trigger)
    console.print(f"[green]Knowledge {knowledge_id} updated.[/green]")
    return None

@app.command("get-knowledge")
@handle_api_error
def get_knowledge_top_cmd(knowledge_id: str = typer.Argument(...)):
    """Get content of a knowledge note (alias for: devin knowledge get)."""
    resp = knowledge.get_knowledge(knowledge_id)
    console.print(Panel(json.dumps(resp, indent=2), title=f"Knowledge: {knowledge_id}"))
    return resp

@app.command("update-playbook")
@handle_api_error
def update_playbook_top_cmd(
    playbook_id: str = typer.Argument(...),
    title: Optional[str] = typer.Option(None, "--title"),
    body: Optional[str] = typer.Option(None, "--body"),
    macro: Optional[str] = typer.Option(None, "--macro"),
):
    """[Deprecated -> plugins] Update an existing playbook."""
    data: dict = {}
    if title is not None:
        data["title"] = title
    if body is not None:
        data["body"] = body
    if macro is not None:
        data["macro"] = macro
    if not data:
        console.print("[yellow]Nothing to update. Pass --title, --body, or --macro.[/yellow]")
        return
    playbooks.update_playbook(playbook_id, title=title, body=body, macro=macro)
    console.print(f"[green]Playbook {playbook_id} updated.[/green]")
    return None

@app.command("delete-playbook")
@handle_api_error
def delete_playbook_top_cmd(playbook_id: str = typer.Argument(...)):
    """[Deprecated -> plugins] Delete a playbook."""
    if typer.confirm(f"Delete playbook {playbook_id}?"):
        playbooks.delete_playbook(playbook_id)
        console.print(f"[green]Playbook {playbook_id} deleted.[/green]")
    return None

@app.command("list-secrets")
@handle_api_error
def list_secrets_top_cmd():
    """List all organization secrets."""
    resp = secrets.list_secrets()
    items = resp if isinstance(resp, list) else resp.get("secrets", resp.get("items", []))
    table = Table(title="Organization Secrets")
    table.add_column("ID", style="cyan")
    table.add_column("Name")
    for item in items:
        if isinstance(item, dict):
            table.add_row(item.get("secret_id") or item.get("id", ""), item.get("key") or item.get("name", ""))
    console.print(table)

    return resp
@app.command("delete-secret")
@handle_api_error
def delete_secret_top_cmd(secret_id: str = typer.Argument(...)):
    """Delete an organization secret."""
    if typer.confirm(f"Delete secret {secret_id}?"):
        secrets.delete_secret(secret_id)
        console.print(f"[green]Secret {secret_id} deleted.[/green]")
    return None

@app.command("chain")
@handle_api_error
def chain_cmd(
    prompt: Optional[str] = typer.Argument(None, help="Initial prompt"),
    playbooks_arg: Optional[str] = typer.Option(None, "--playbooks", help="Comma-separated playbook IDs"),
    file: Optional[Path] = typer.Option(None, "--file", help="Workflow YAML file"),
):
    """(Beta) Orchestrate a sequential chain of playbooks.

    Method 1 \u2014 Inline:
        devin chain "Refactor utils.py" --playbooks "lint_check,unit_tests"

    Method 2 \u2014 YAML workflow file:
        devin chain --file workflow.yml
    """
    steps = []

    if file:
        if not file.exists():
            console.print(f"[bold red]Error:[/bold red] File not found: {file}")
            raise typer.Exit(1)
        try:
            workflow = yaml.safe_load(file.read_text())
            steps = workflow.get("steps", [])
        except Exception as e:
            console.print(f"[bold red]Error parsing YAML:[/bold red] {e}")
            raise typer.Exit(1)
    elif prompt and playbooks_arg:
        pb_list = [p.strip() for p in playbooks_arg.split(",")]
        for i, pb in enumerate(pb_list):
            step_prompt = prompt if i == 0 else f"Execute playbook: {pb}"
            steps.append({"prompt": step_prompt, "playbook": pb})
    else:
        console.print("[bold red]Error:[/bold red] Provide --file OR (prompt + --playbooks)")
        raise typer.Exit(1)

    current_sid = None
    for i, step in enumerate(steps):
        step_prompt = step.get("prompt", "")
        step_pb = step.get("playbook")
        console.print(f"[bold cyan]Step {i+1}/{len(steps)}:[/bold cyan] Playbook={step_pb}")

        if i == 0:
            with console.status("Starting session..."):
                resp = sessions.create_session(prompt=step_prompt, playbook_id=step_pb)
                current_sid = resp.get("session_id")
                if not current_sid:
                    console.print("[bold red]Error:[/bold red] No session ID returned from API.")
                    raise typer.Exit(1)
                config.current_session_id = current_sid
                console.print(f"[green]Session started:[/green] {current_sid}")
        else:
            sessions.send_message(current_sid, f"{step_prompt} (Playbook: {step_pb})")

        backoff = 2
        while True:
            resp = sessions.get_session(current_sid)
            st_val, sd_val = _extract_session_status(resp)
            if get_stable_terminal_state(st_val, sd_val) not in ("running", "blocked"):
                console.print(f"Step {i+1} done (status: {st_val}).")
                break
            time.sleep(min(backoff, 10))
            backoff = min(backoff * 1.5, 10)

    console.print("[bold green]Chain completed![/bold green]")
    return resp

# --- New v3 Commands & Sub-Apps ---

# Session Insights
@session_app.command("generate-insights")
@handle_api_error
def generate_session_insights_cmd(
    session_id: Optional[str] = typer.Argument(None, help="Session ID"),
    org: Optional[str] = typer.Option(None, "--org"),
):
    """Trigger on-demand generation of session insights (v3 only)."""
    if org: config.temporary_org_id = org
    sid = session_id or get_current_session_id()
    if config.api_version == "v1":
        console.print("[bold red]Error:[/bold red] Session insights are only supported in v3 API.")
        raise typer.Exit(1)
    resp = sessions.generate_session_insights(sid)
    console.print(f"[green]Session insights generation triggered for {sid}.[/green]")
    return resp

# PR Reviews
@pr_review_app.command("trigger")
@handle_api_error
def trigger_pr_review_cmd(
    pr_url: str = typer.Option(..., "--pr-url", "-u", help="Pull request URL to review"),
    enterprise: bool = typer.Option(False, "--enterprise", help="Use enterprise scope"),
    org: Optional[str] = typer.Option(None, "--org"),
    json_output: bool = typer.Option(False, "--json", help="Output raw JSON"),
):
    """Trigger a Devin Review for a pull/merge request (v3 only)."""
    if org: config.temporary_org_id = org
    _require_v3("PR reviews")
    resp = (
        pr_reviews.trigger_enterprise_pr_review(pr_url)
        if enterprise
        else pr_reviews.trigger_pr_review(pr_url)
    )
    return _emit_output(resp, "Devin PR Review Triggered", json_output)

@pr_review_app.command("get")
@handle_api_error
def get_pr_review_cmd(
    pr_url: str = typer.Option(..., "--pr-url", "-u", help="Pull request URL"),
    commit_sha: Optional[str] = typer.Option(None, "--commit-sha", help="Optional commit SHA"),
    enterprise: bool = typer.Option(False, "--enterprise", help="Use enterprise scope"),
    org: Optional[str] = typer.Option(None, "--org"),
    json_output: bool = typer.Option(False, "--json", help="Output raw JSON"),
):
    """Get latest Devin Review status for a PR (v3 only)."""
    if org: config.temporary_org_id = org
    _require_v3("PR reviews")
    resp = (
        pr_reviews.get_enterprise_pr_review_status(pr_url=pr_url, commit_sha=commit_sha)
        if enterprise
        else pr_reviews.get_pr_review_status(pr_url=pr_url, commit_sha=commit_sha)
    )
    return _emit_output(resp, "Devin PR Review Status", json_output)

# Organization Session Tags
@tag_app.command("list")
@handle_api_error
def list_org_tags_cmd(
    org: Optional[str] = typer.Option(None, "--org"),
    json_output: bool = typer.Option(False, "--json", help="Output raw JSON"),
):
    """List allowed session tags for the organization (v3 only)."""
    if org: config.temporary_org_id = org
    return _emit_output(tags.get_org_tags(org_id=org), "Allowed Organization Session Tags", json_output)

@tag_app.command("append")
@handle_api_error
def append_org_tags_cmd(
    tag_list: List[str] = typer.Option(..., "--tag", "-t", help="Tags to append"),
    org: Optional[str] = typer.Option(None, "--org"),
):
    """Append allowed session tags for the organization (v3 only)."""
    if org: config.temporary_org_id = org
    resp = tags.append_org_tags(tag_list, org_id=org)
    console.print(f"[green]Tags appended successfully.[/green]")
    return resp

@tag_app.command("replace")
@handle_api_error
def replace_org_tags_cmd(
    tag_list: List[str] = typer.Option(..., "--tag", "-t", help="Full set of tags"),
    org: Optional[str] = typer.Option(None, "--org"),
):
    """Replace all allowed session tags for the organization (v3 only)."""
    if org: config.temporary_org_id = org
    resp = tags.replace_org_tags(tag_list, org_id=org)
    console.print(f"[green]Allowed tags replaced successfully.[/green]")
    return resp

@tag_app.command("clear")
@handle_api_error
def clear_org_tags_cmd(org: Optional[str] = typer.Option(None, "--org")):
    """Clear all allowed session tags for the organization (v3 only)."""
    if org: config.temporary_org_id = org
    if typer.confirm("Clear all allowed session tags?"):
        resp = tags.clear_org_tags(org_id=org)
        console.print(f"[green]Allowed tags cleared.[/green]")
        return resp
    return None

@tag_app.command("remove")
@handle_api_error
def remove_org_tag_cmd(tag: str, org: Optional[str] = typer.Option(None, "--org")):
    """Remove a single allowed session tag from the organization (v3 only)."""
    if org: config.temporary_org_id = org
    resp = tags.remove_org_tag(tag, org_id=org)
    console.print(f"[green]Tag '{tag}' removed.[/green]")
    return resp

@tag_app.command("get-default")
@handle_api_error
def get_default_tag_cmd(
    org: Optional[str] = typer.Option(None, "--org"),
    json_output: bool = typer.Option(False, "--json"),
):
    """Get default session tag for the organization (v3 only)."""
    if org: config.temporary_org_id = org
    return _emit_output(tags.get_default_tag(org_id=org), "Default Organization Tag", json_output)

@tag_app.command("set-default")
@handle_api_error
def set_default_tag_cmd(tag: str, org: Optional[str] = typer.Option(None, "--org")):
    """Set default session tag for the organization (v3 only)."""
    if org: config.temporary_org_id = org
    resp = tags.set_default_tag(tag, org_id=org)
    console.print(f"[green]Default tag set to '{tag}'.[/green]")
    return resp

@tag_app.command("clear-default")
@handle_api_error
def clear_default_tag_cmd(org: Optional[str] = typer.Option(None, "--org")):
    """Clear default session tag for the organization (v3 only)."""
    if org: config.temporary_org_id = org
    resp = tags.clear_default_tag(org_id=org)
    console.print("[green]Default tag cleared.[/green]")
    return resp

# Blueprints
@blueprint_app.command("list")
@handle_api_error
def list_blueprints_cmd(
    repo_name: Optional[str] = typer.Option(None, "--repo"),
    enterprise: bool = typer.Option(False, "--enterprise"),
    org: Optional[str] = typer.Option(None, "--org"),
    json_output: bool = typer.Option(False, "--json", help="Output raw JSON"),
):
    """List snapshot blueprints (v3 only)."""
    if org: config.temporary_org_id = org
    return _emit_output(
        blueprints.list_blueprints(repo_name=repo_name, enterprise=enterprise),
        "Blueprints",
        json_output,
    )

@blueprint_app.command("get")
@handle_api_error
def get_blueprint_cmd(
    blueprint_id: str,
    enterprise: bool = typer.Option(False, "--enterprise"),
    org: Optional[str] = typer.Option(None, "--org"),
    json_output: bool = typer.Option(False, "--json"),
):
    """Get snapshot blueprint details (v3 only)."""
    if org: config.temporary_org_id = org
    return _emit_output(
        blueprints.get_blueprint(blueprint_id, enterprise=enterprise),
        f"Blueprint {blueprint_id}",
        json_output,
    )

@blueprint_app.command("trigger-build")
@handle_api_error
def trigger_blueprint_build_cmd(org: Optional[str] = typer.Option(None, "--org")):
    """Trigger a manual snapshot build for the organization (v3 only)."""
    if org: config.temporary_org_id = org
    resp = blueprints.trigger_build()
    console.print(f"[green]Snapshot build triggered.[/green]")
    return resp

@blueprint_app.command("list-builds")
@handle_api_error
def list_blueprint_builds_cmd(
    after: Optional[str] = typer.Option(None, "--after"),
    first: Optional[int] = typer.Option(None, "--first"),
    status: Optional[str] = typer.Option(None, "--status"),
    org: Optional[str] = typer.Option(None, "--org"),
    json_output: bool = typer.Option(False, "--json", help="Output raw JSON"),
):
    """List snapshot builds for the organization (v3 only)."""
    if org: config.temporary_org_id = org
    return _emit_output(
        blueprints.list_builds(after=after, first=first, status=status),
        "Snapshot Builds",
        json_output,
    )

@blueprint_app.command("cancel-build")
@handle_api_error
def cancel_blueprint_build_cmd(build_id: str, org: Optional[str] = typer.Option(None, "--org")):
    """Cancel an in-flight snapshot build (v3 only)."""
    if org: config.temporary_org_id = org
    resp = blueprints.cancel_build(build_id)
    console.print(f"[green]Build {build_id} cancelled.[/green]")
    return resp

@blueprint_app.command("pin-build")
@handle_api_error
def pin_blueprint_build_cmd(build_id: str, org: Optional[str] = typer.Option(None, "--org")):
    """Pin organization to a successful snapshot build (v3 only)."""
    if org: config.temporary_org_id = org
    resp = blueprints.pin_build(build_id)
    console.print(f"[green]Build {build_id} pinned.[/green]")
    return resp

@blueprint_app.command("unpin-build")
@handle_api_error
def unpin_blueprint_build_cmd(build_id: str, org: Optional[str] = typer.Option(None, "--org")):
    """Unpin a snapshot build (v3 only)."""
    if org: config.temporary_org_id = org
    resp = blueprints.unpin_build(build_id)
    console.print(f"[green]Build {build_id} unpinned.[/green]")
    return resp

# Enterprise Sub-Apps & Commands
ip_app = typer.Typer(help="Manage enterprise IP access allowlists", no_args_is_help=True)
guardrail_app = typer.Typer(help="View guardrail violations", no_args_is_help=True)
code_scan_app = typer.Typer(help="View and remediate code scan findings", no_args_is_help=True)
service_user_app = typer.Typer(help="Manage service users and API keys", no_args_is_help=True)
roles_app = typer.Typer(help="Inspect enterprise RBAC roles", no_args_is_help=True)
users_app = typer.Typer(help="Manage enterprise and organization users", no_args_is_help=True)
idp_groups_app = typer.Typer(help="Manage enterprise and organization IDP groups", no_args_is_help=True)
org_groups_app = typer.Typer(help="Manage organization group limits", no_args_is_help=True)
hypervisors_app = typer.Typer(help="List enterprise hypervisors", no_args_is_help=True)
usage_policies_app = typer.Typer(help="Manage enterprise usage policy budgets, tiers, and requests", no_args_is_help=True)
devin_connect_app = typer.Typer(help="Manage Devin Connect gateways and destinations", no_args_is_help=True)
review_billing_app = typer.Typer(help="Manage Devin Review repository billing rules", no_args_is_help=True)
orgs_app = typer.Typer(help="Manage enterprise organizations", no_args_is_help=True)

enterprise_app.add_typer(ip_app, name="ip-access-list", help="Manage IP access allowlist")
enterprise_app.add_typer(guardrail_app, name="guardrails", help="View guardrail violations")
enterprise_app.add_typer(code_scan_app, name="code-scans", help="Manage code scans")
enterprise_app.add_typer(service_user_app, name="service-users", help="Manage service users")
enterprise_app.add_typer(roles_app, name="roles", help="List and inspect roles")
enterprise_app.add_typer(users_app, name="users", help="Manage users")
enterprise_app.add_typer(idp_groups_app, name="idp-groups", help="Manage IDP groups")
enterprise_app.add_typer(org_groups_app, name="org-groups", help="Manage org group limits")
enterprise_app.add_typer(hypervisors_app, name="hypervisors", help="List hypervisors")
enterprise_app.add_typer(usage_policies_app, name="usage-policies", help="Manage usage policy budgets & tiers")
enterprise_app.add_typer(devin_connect_app, name="devin-connect", help="Manage Devin Connect gateways")
enterprise_app.add_typer(review_billing_app, name="review-billing", help="Manage Review repo billing rules")
enterprise_app.add_typer(orgs_app, name="orgs", help="Manage organizations")

@ip_app.command("list")
@handle_api_error
def list_ip_access_list_cmd(json_output: bool = typer.Option(False, "--json", help="Output raw JSON")):
    """Get enterprise IP access allowlist (v3 only)."""
    return _emit_output(ip_access_list.get_ip_access_list(), "IP Access List", json_output)

@ip_app.command("add")
@handle_api_error
def add_ip_access_list_cmd(cidr_blocks: List[str] = typer.Option(..., "--cidr", "-c", help="CIDR ranges to append")):
    """Append IP ranges to allowlist (v3 only)."""
    resp = ip_access_list.add_ip_access_list(cidr_blocks)
    console.print(f"[green]IP ranges added successfully.[/green]")
    return resp

@ip_app.command("replace")
@handle_api_error
def replace_ip_access_list_cmd(cidr_blocks: List[str] = typer.Option(..., "--cidr", "-c", help="CIDR ranges")):
    """Replace enterprise IP allowlist (v3 only)."""
    resp = ip_access_list.replace_ip_access_list(cidr_blocks)
    console.print(f"[green]IP allowlist replaced successfully.[/green]")
    return resp

@ip_app.command("clear")
@handle_api_error
def clear_ip_access_list_cmd():
    """Clear enterprise IP allowlist (v3 only)."""
    if typer.confirm("Clear entire IP allowlist?"):
        resp = ip_access_list.clear_ip_access_list()
        console.print(f"[green]IP allowlist cleared.[/green]")
        return resp
    return None

@guardrail_app.command("list")
@handle_api_error
def list_guardrail_violations_cmd(
    first: int = typer.Option(100, "--first", "--limit"),
    after: Optional[str] = typer.Option(None, "--after"),
    session_id: Optional[str] = typer.Option(None, "--session-id"),
    guardrail_id: Optional[str] = typer.Option(None, "--guardrail-id"),
    org: Optional[str] = typer.Option(None, "--org", help="Scope to an organization ID"),
    json_output: bool = typer.Option(False, "--json", help="Output raw JSON"),
):
    """List guardrail violations (v3 only)."""
    resp = (
        guardrail_violations.list_org_guardrail_violations(
            org_id=org, first=first, after=after, session_id=session_id, guardrail_id=guardrail_id
        )
        if org
        else guardrail_violations.list_guardrail_violations(
            first=first, after=after, session_id=session_id, guardrail_id=guardrail_id
        )
    )
    return _emit_output(resp, "Guardrail Violations", json_output)

@code_scan_app.command("findings")
@handle_api_error
def list_code_scan_findings_cmd(
    first: int = typer.Option(100, "--first"),
    after: Optional[str] = typer.Option(None, "--after"),
    scan_id: Optional[str] = typer.Option(None, "--scan-id"),
    repo_name: Optional[str] = typer.Option(None, "--repo"),
    severity: Optional[str] = typer.Option(None, "--severity"),
    status: Optional[str] = typer.Option(None, "--status"),
    org: Optional[str] = typer.Option(None, "--org"),
    json_output: bool = typer.Option(False, "--json", help="Output raw JSON"),
):
    """List enterprise or organization code scan findings (v3 only)."""
    resp = code_scans.list_code_scan_findings(
        first=first, after=after, scan_id=scan_id, repo_name=repo_name,
        severity=severity, status=status, enterprise=not bool(org), org_id=org,
    )
    return _emit_output(resp, "Code Scan Findings", json_output)

@code_scan_app.command("metrics")
@handle_api_error
def get_code_scan_metrics_cmd(
    time_after: Optional[str] = typer.Option(None, "--time-after"),
    time_before: Optional[str] = typer.Option(None, "--time-before"),
    org: Optional[str] = typer.Option(None, "--org"),
    json_output: bool = typer.Option(False, "--json", help="Output raw JSON"),
):
    """Get enterprise or organization code scan metrics (v3 only)."""
    resp = code_scans.get_code_scan_metrics(
        time_before=time_before, time_after=time_after, enterprise=not bool(org), org_id=org
    )
    return _emit_output(resp, "Code Scan Metrics", json_output)

@code_scan_app.command("scans")
@handle_api_error
def list_code_scans_cmd(
    first: int = typer.Option(100, "--first"),
    after: Optional[str] = typer.Option(None, "--after"),
    repo_name: Optional[str] = typer.Option(None, "--repo"),
    org: Optional[str] = typer.Option(None, "--org"),
    json_output: bool = typer.Option(False, "--json"),
):
    """List code scans (v3 only)."""
    resp = code_scans.list_code_scans(
        first=first, after=after, repo_name=repo_name, enterprise=not bool(org), org_id=org
    )
    return _emit_output(resp, "Code Scans", json_output)

@code_scan_app.command("profiles")
@handle_api_error
def list_code_scan_profiles_cmd(
    first: int = typer.Option(100, "--first"),
    after: Optional[str] = typer.Option(None, "--after"),
    org: Optional[str] = typer.Option(None, "--org"),
    json_output: bool = typer.Option(False, "--json"),
):
    """List code scan profiles (v3 only)."""
    resp = code_scans.list_code_scan_profiles(
        first=first, after=after, enterprise=not bool(org), org_id=org
    )
    return _emit_output(resp, "Code Scan Profiles", json_output)

@code_scan_app.command("remediate")
@handle_api_error
def remediate_code_scan_cmd(
    scan_id: str = typer.Option(..., "--scan-id", "-s", help="Code scan ID"),
    finding_id: str = typer.Option(..., "--finding-id", "-f", help="Code scan finding ID"),
    branch: Optional[str] = typer.Option(None, "--branch", help="Optional target branch"),
    org: Optional[str] = typer.Option(None, "--org", help="Organization ID"),
    enterprise_org: bool = typer.Option(False, "--enterprise-org", help="Use enterprise org path"),
):
    """Launch a Devin session to remediate a code scan finding (v3 only)."""
    if org and not enterprise_org:
        config.temporary_org_id = org
    resp = code_scans.remediate_code_scan_finding(
        finding_id=finding_id, scan_id=scan_id, branch=branch, org_id=org, enterprise_org=enterprise_org
    )
    console.print(f"[green]Remediation session created.[/green]")
    return resp

@enterprise_app.command("queue")
@handle_api_error
def get_queue_status_cmd(json_output: bool = typer.Option(False, "--json", help="Output raw JSON")):
    """Get enterprise session queue health status (v3 only)."""
    return _emit_output(queue.get_queue_status(), "Queue Health Status", json_output)

@enterprise_app.command("audit-logs")
@handle_api_error
def list_audit_logs_cmd(
    limit: int = typer.Option(100, "--limit", "--first"),
    after: Optional[str] = typer.Option(None, "--after"),
    order: str = typer.Option("desc", "--order", help="asc or desc"),
    action: Optional[str] = typer.Option(None, "--action"),
    org: Optional[str] = typer.Option(None, "--org", help="Scope to an organization ID"),
    json_output: bool = typer.Option(False, "--json", help="Output raw JSON"),
):
    """List enterprise or organization audit logs (v3 only)."""
    resp = (
        audit_logs.list_org_audit_logs(org_id=org, first=limit, after=after, order=order, action=action)
        if org
        else audit_logs.list_audit_logs(first=limit, after=after, order=order, action=action)
    )
    return _emit_output(resp, "Audit Logs", json_output)

@service_user_app.command("list")
@handle_api_error
def list_service_users_cmd(
    first: int = typer.Option(100, "--first"),
    after: Optional[str] = typer.Option(None, "--after"),
    include_inactive: Optional[bool] = typer.Option(None, "--include-inactive"),
    org: Optional[str] = typer.Option(None, "--org"),
    json_output: bool = typer.Option(False, "--json", help="Output raw JSON"),
):
    """List service users in enterprise or organization (v3 only)."""
    resp = service_users.list_service_users(
        first=first, after=after, include_inactive=include_inactive, org_id=org
    )
    return _emit_output(resp, "Service Users", json_output)

@service_user_app.command("get")
@handle_api_error
def get_service_user_cmd(
    service_user_id: str,
    json_output: bool = typer.Option(False, "--json"),
):
    """Get service user details (v3 only)."""
    return _emit_output(service_users.get_service_user(service_user_id), f"Service User {service_user_id}", json_output)

@service_user_app.command("create-key")
@handle_api_error
def create_service_user_key_cmd(
    service_user_id: str = typer.Option(..., "--user-id", "-u"),
    name: str = typer.Option(..., "--name", "-n"),
    expires_at: Optional[str] = typer.Option(None, "--expires-at"),
):
    """Create an API key for a service user (v3 only)."""
    resp = service_users.create_service_user_api_key(service_user_id, name, expires_at=expires_at)
    console.print(f"[green]Service user API key created.[/green]")
    return resp

@service_user_app.command("rotate-key")
@handle_api_error
def rotate_service_user_key_cmd(
    service_user_id: str = typer.Option(..., "--user-id", "-u"),
    key_id: str = typer.Option(..., "--key-id", "-k"),
    revoke_current: Optional[bool] = typer.Option(None, "--revoke-current/--keep-current"),
):
    """Rotate an API key for a service user (v3 only)."""
    resp = service_users.rotate_service_user_api_key(service_user_id, key_id, revoke_current=revoke_current)
    console.print(f"[green]Service user API key rotated.[/green]")
    return resp

@service_user_app.command("revoke-key")
@handle_api_error
def revoke_service_user_key_cmd(
    service_user_id: str = typer.Option(..., "--user-id", "-u"),
    key_id: str = typer.Option(..., "--key-id", "-k"),
):
    """Revoke an API key for a service user (v3 only)."""
    if typer.confirm(f"Revoke key {key_id}?"):
        resp = service_users.revoke_service_user_api_key(service_user_id, key_id)
        console.print(f"[green]Service user API key revoked.[/green]")
        return resp
    return None


# --- Automations ---
@automation_app.command("list")
@handle_api_error
def list_automations_cmd(
    after: Optional[str] = typer.Option(None, "--after"),
    first: Optional[int] = typer.Option(None, "--first"),
    search: Optional[str] = typer.Option(None, "--search"),
    enabled: Optional[bool] = typer.Option(None, "--enabled/--disabled"),
    org: Optional[str] = typer.Option(None, "--org"),
    json_output: bool = typer.Option(False, "--json"),
):
    """List organization automations (v3 only)."""
    if org: config.temporary_org_id = org
    _require_v3("Automations")
    return _emit_output(
        automations.list_automations(after=after, first=first, search=search, enabled=enabled),
        "Automations",
        json_output,
    )

@automation_app.command("get")
@handle_api_error
def get_automation_cmd(
    automation_id: str,
    org: Optional[str] = typer.Option(None, "--org"),
    json_output: bool = typer.Option(False, "--json"),
):
    """Get automation details (v3 only)."""
    if org: config.temporary_org_id = org
    _require_v3("Automations")
    return _emit_output(automations.get_automation(automation_id), f"Automation {automation_id}", json_output)

@automation_app.command("schemas")
@handle_api_error
def automation_schemas_cmd(
    security_profile_id: Optional[str] = typer.Option(None, "--security-profile-id"),
    org: Optional[str] = typer.Option(None, "--org"),
    json_output: bool = typer.Option(False, "--json"),
):
    """Get automation event schemas (v3 only)."""
    if org: config.temporary_org_id = org
    _require_v3("Automations")
    return _emit_output(automations.get_automation_schemas(security_profile_id), "Automation Schemas", json_output)

@automation_app.command("templates")
@handle_api_error
def automation_templates_cmd(
    org: Optional[str] = typer.Option(None, "--org"),
    json_output: bool = typer.Option(False, "--json"),
):
    """List automation templates (v3 only)."""
    if org: config.temporary_org_id = org
    _require_v3("Automations")
    return _emit_output(automations.list_automation_templates(), "Automation Templates", json_output)

@automation_app.command("create")
@handle_api_error
def create_automation_cmd(
    payload: str = typer.Option(..., "--payload", "-p", help="JSON string or @file path with automation body"),
    org: Optional[str] = typer.Option(None, "--org"),
    json_output: bool = typer.Option(False, "--json"),
):
    """Create an automation from JSON payload (v3 only)."""
    if org: config.temporary_org_id = org
    _require_v3("Automations")
    body = _parse_json_arg(payload, "payload")
    return _emit_output(automations.create_automation(**body), "Automation Created", json_output)

@automation_app.command("update")
@handle_api_error
def update_automation_cmd(
    automation_id: str,
    payload: str = typer.Option(..., "--payload", "-p", help="JSON string or @file path with fields to update"),
    org: Optional[str] = typer.Option(None, "--org"),
    json_output: bool = typer.Option(False, "--json"),
):
    """Update an automation from JSON payload (v3 only)."""
    if org: config.temporary_org_id = org
    _require_v3("Automations")
    body = _parse_json_arg(payload, "payload")
    return _emit_output(automations.update_automation(automation_id, **body), f"Updated Automation {automation_id}", json_output)

@automation_app.command("delete")
@handle_api_error
def delete_automation_cmd(automation_id: str, org: Optional[str] = typer.Option(None, "--org")):
    """Delete an automation (v3 only)."""
    if org: config.temporary_org_id = org
    _require_v3("Automations")
    if typer.confirm(f"Delete automation {automation_id}?"):
        automations.delete_automation(automation_id)
        console.print(f"[green]Automation {automation_id} deleted.[/green]")
    return None


# --- Oncall ---
@oncall_app.command("list")
@handle_api_error
def list_oncall_cmd(
    after: Optional[str] = typer.Option(None, "--after"),
    first: Optional[int] = typer.Option(None, "--first"),
    org: Optional[str] = typer.Option(None, "--org"),
    json_output: bool = typer.Option(False, "--json"),
):
    """List oncall responders (v3 only)."""
    if org: config.temporary_org_id = org
    _require_v3("Oncall")
    return _emit_output(oncall.list_responders(after=after, first=first), "Oncall Responders", json_output)

@oncall_app.command("get")
@handle_api_error
def get_oncall_cmd(
    responder_id: str,
    org: Optional[str] = typer.Option(None, "--org"),
    json_output: bool = typer.Option(False, "--json"),
):
    """Get an oncall responder (v3 only)."""
    if org: config.temporary_org_id = org
    _require_v3("Oncall")
    return _emit_output(oncall.get_responder(responder_id), f"Oncall Responder {responder_id}", json_output)

@oncall_app.command("schemas")
@handle_api_error
def oncall_schemas_cmd(org: Optional[str] = typer.Option(None, "--org"), json_output: bool = typer.Option(False, "--json")):
    """Get oncall trigger schemas (v3 only)."""
    if org: config.temporary_org_id = org
    _require_v3("Oncall")
    return _emit_output(oncall.get_oncall_schemas(), "Oncall Schemas", json_output)

@oncall_app.command("create")
@handle_api_error
def create_oncall_cmd(
    payload: str = typer.Option(..., "--payload", "-p", help="JSON string or @file path"),
    org: Optional[str] = typer.Option(None, "--org"),
    json_output: bool = typer.Option(False, "--json"),
):
    """Create an oncall responder from JSON payload (v3 only)."""
    if org: config.temporary_org_id = org
    _require_v3("Oncall")
    body = _parse_json_arg(payload, "payload")
    return _emit_output(oncall.create_responder(**body), "Oncall Responder Created", json_output)

@oncall_app.command("update")
@handle_api_error
def update_oncall_cmd(
    responder_id: str,
    payload: str = typer.Option(..., "--payload", "-p", help="JSON string or @file path"),
    org: Optional[str] = typer.Option(None, "--org"),
    json_output: bool = typer.Option(False, "--json"),
):
    """Update an oncall responder from JSON payload (v3 only)."""
    if org: config.temporary_org_id = org
    _require_v3("Oncall")
    body = _parse_json_arg(payload, "payload")
    return _emit_output(oncall.update_responder(responder_id, **body), f"Updated Oncall Responder {responder_id}", json_output)

@oncall_app.command("delete")
@handle_api_error
def delete_oncall_cmd(responder_id: str, org: Optional[str] = typer.Option(None, "--org")):
    """Delete an oncall responder (v3 only)."""
    if org: config.temporary_org_id = org
    _require_v3("Oncall")
    if typer.confirm(f"Delete responder {responder_id}?"):
        oncall.delete_responder(responder_id)
        console.print(f"[green]Responder {responder_id} deleted.[/green]")
    return None


# --- Metrics ---
@metrics_app.command("dau")
@handle_api_error
def metrics_dau_cmd(
    time_after: str = typer.Option(..., "--time-after"),
    time_before: str = typer.Option(..., "--time-before"),
    enterprise: bool = typer.Option(False, "--enterprise"),
    org: Optional[str] = typer.Option(None, "--org"),
    json_output: bool = typer.Option(False, "--json"),
):
    """Get Daily Active Users metrics (v3 only)."""
    if org: config.temporary_org_id = org
    return _emit_output(metrics.get_dau(time_after, time_before, enterprise=enterprise), "DAU Metrics", json_output)

@metrics_app.command("wau")
@handle_api_error
def metrics_wau_cmd(
    time_after: str = typer.Option(..., "--time-after"),
    time_before: str = typer.Option(..., "--time-before"),
    enterprise: bool = typer.Option(False, "--enterprise"),
    org: Optional[str] = typer.Option(None, "--org"),
    json_output: bool = typer.Option(False, "--json"),
):
    """Get Weekly Active Users metrics (v3 only)."""
    if org: config.temporary_org_id = org
    return _emit_output(metrics.get_wau(time_after, time_before, enterprise=enterprise), "WAU Metrics", json_output)

@metrics_app.command("mau")
@handle_api_error
def metrics_mau_cmd(
    time_after: str = typer.Option(..., "--time-after"),
    time_before: str = typer.Option(..., "--time-before"),
    enterprise: bool = typer.Option(False, "--enterprise"),
    org: Optional[str] = typer.Option(None, "--org"),
    json_output: bool = typer.Option(False, "--json"),
):
    """Get Monthly Active Users metrics (v3 only)."""
    if org: config.temporary_org_id = org
    return _emit_output(metrics.get_mau(time_after, time_before, enterprise=enterprise), "MAU Metrics", json_output)

@metrics_app.command("active-users")
@handle_api_error
def metrics_active_users_cmd(
    time_after: str = typer.Option(..., "--time-after"),
    time_before: str = typer.Option(..., "--time-before"),
    enterprise: bool = typer.Option(False, "--enterprise"),
    org: Optional[str] = typer.Option(None, "--org"),
    json_output: bool = typer.Option(False, "--json"),
):
    """Get Active Users metrics for custom date range (v3 only)."""
    if org: config.temporary_org_id = org
    return _emit_output(metrics.get_active_users(time_after, time_before, enterprise=enterprise), "Active Users", json_output)

@metrics_app.command("prs")
@handle_api_error
def metrics_prs_cmd(
    time_after: str = typer.Option(..., "--time-after"),
    time_before: str = typer.Option(..., "--time-before"),
    enterprise: bool = typer.Option(False, "--enterprise"),
    org: Optional[str] = typer.Option(None, "--org"),
    json_output: bool = typer.Option(False, "--json"),
):
    """Get PR metrics (v3 only)."""
    if org: config.temporary_org_id = org
    return _emit_output(metrics.get_pr_metrics(time_after, time_before, enterprise=enterprise), "PR Metrics", json_output)

@metrics_app.command("searches")
@handle_api_error
def metrics_searches_cmd(
    time_after: str = typer.Option(..., "--time-after"),
    time_before: str = typer.Option(..., "--time-before"),
    enterprise: bool = typer.Option(False, "--enterprise"),
    org: Optional[str] = typer.Option(None, "--org"),
    json_output: bool = typer.Option(False, "--json"),
):
    """Get Search metrics (v3 only)."""
    if org: config.temporary_org_id = org
    return _emit_output(metrics.get_search_metrics(time_after, time_before, enterprise=enterprise), "Search Metrics", json_output)

@metrics_app.command("sessions")
@handle_api_error
def metrics_sessions_cmd(
    time_after: str = typer.Option(..., "--time-after"),
    time_before: str = typer.Option(..., "--time-before"),
    enterprise: bool = typer.Option(False, "--enterprise"),
    org: Optional[str] = typer.Option(None, "--org"),
    json_output: bool = typer.Option(False, "--json"),
):
    """Get Session metrics (v3 only)."""
    if org: config.temporary_org_id = org
    return _emit_output(metrics.get_session_metrics(time_after, time_before, enterprise=enterprise), "Session Metrics", json_output)

@metrics_app.command("sessions-by-category")
@handle_api_error
def metrics_sessions_by_category_cmd(
    time_after: str = typer.Option(..., "--time-after"),
    time_before: str = typer.Option(..., "--time-before"),
    json_output: bool = typer.Option(False, "--json"),
):
    """Get Enterprise Session metrics by category (v3 only)."""
    return _emit_output(metrics.get_sessions_by_category(time_after, time_before), "Sessions By Category", json_output)

@metrics_app.command("usage")
@handle_api_error
def metrics_usage_cmd(
    time_after: Optional[str] = typer.Option(None, "--time-after"),
    time_before: Optional[str] = typer.Option(None, "--time-before"),
    enterprise: bool = typer.Option(False, "--enterprise"),
    org: Optional[str] = typer.Option(None, "--org"),
    json_output: bool = typer.Option(False, "--json"),
):
    """Get Usage metrics (v3 only)."""
    if org: config.temporary_org_id = org
    return _emit_output(
        metrics.get_usage_metrics(time_after=time_after, time_before=time_before, enterprise=enterprise),
        "Usage Metrics",
        json_output,
    )


# --- Consumption & ACU Limits ---
@consumption_app.command("cycles")
@handle_api_error
def consumption_cycles_cmd(
    after: Optional[str] = typer.Option(None, "--after"),
    first: Optional[int] = typer.Option(None, "--first"),
    json_output: bool = typer.Option(False, "--json"),
):
    """List enterprise consumption cycles (v3 only)."""
    _require_v3("Consumption cycles")
    return _emit_output(consumption.list_consumption_cycles(after=after, first=first), "Consumption Cycles", json_output)

@consumption_app.command("daily")
@handle_api_error
def consumption_daily_cmd(
    time_after: Optional[str] = typer.Option(None, "--time-after"),
    time_before: Optional[str] = typer.Option(None, "--time-before"),
    enterprise: bool = typer.Option(False, "--enterprise"),
    org: Optional[str] = typer.Option(None, "--org"),
    json_output: bool = typer.Option(False, "--json"),
):
    """Get daily ACU consumption (enterprise or org scope)."""
    if org: config.temporary_org_id = org
    if config.api_version == "v1":
        return _emit_output(
            consumption.get_enterprise_consumption(start_date=time_after, end_date=time_before),
            "Enterprise Consumption (v1)",
            json_output,
        )
    resp = (
        consumption.get_daily_consumption_breakdown(time_before=time_before, time_after=time_after)
        if enterprise
        else consumption.get_org_scoped_daily_consumption(time_before=time_before, time_after=time_after)
    )
    return _emit_output(resp, "Daily Consumption", json_output)

@consumption_app.command("acu-limits")
@handle_api_error
def consumption_acu_limits_cmd(
    after: Optional[str] = typer.Option(None, "--after"),
    first: Optional[int] = typer.Option(None, "--first"),
    json_output: bool = typer.Option(False, "--json"),
):
    """Get Devin ACU limits across the enterprise (v3 only)."""
    _require_v3("Consumption ACU limits")
    return _emit_output(consumption.get_acu_limits(after=after, first=first), "Devin ACU Limits", json_output)

@consumption_app.command("set-acu-limit")
@handle_api_error
def set_org_acu_limit_cmd(
    cycle_acu_limit: int = typer.Option(..., "--limit"),
    org_id: str = typer.Option(..., "--org-id"),
):
    """Set org-level Devin cycle ACU limit (v3 only)."""
    _require_v3("Consumption ACU limits")
    resp = consumption.set_org_acu_limit(org_id, cycle_acu_limit)
    console.print(f"[green]Set cycle ACU limit for {org_id} to {cycle_acu_limit}.[/green]")
    return resp

@consumption_app.command("delete-acu-limit")
@handle_api_error
def delete_org_acu_limit_cmd(org_id: str = typer.Option(..., "--org-id")):
    """Delete org-level Devin cycle ACU limit (v3 only)."""
    _require_v3("Consumption ACU limits")
    resp = consumption.delete_org_acu_limit(org_id)
    console.print(f"[green]Deleted ACU limit for {org_id}.[/green]")
    return resp


# --- Managed Plugins ---
@plugins_app.command("bundles")
@handle_api_error
def list_plugin_bundles_cmd(
    after: Optional[str] = typer.Option(None, "--after"),
    first: Optional[int] = typer.Option(None, "--first"),
    enterprise: bool = typer.Option(False, "--enterprise"),
    org: Optional[str] = typer.Option(None, "--org"),
    json_output: bool = typer.Option(False, "--json"),
):
    """List uploaded managed plugin bundles (v3beta1)."""
    if org: config.temporary_org_id = org
    return _emit_output(
        managed_plugins.list_bundles(after=after, first=first, enterprise=enterprise),
        "Managed Plugin Bundles",
        json_output,
    )

@plugins_app.command("skills")
@handle_api_error
def list_plugin_skills_cmd(
    bundle_id: str,
    after: Optional[str] = typer.Option(None, "--after"),
    first: Optional[int] = typer.Option(None, "--first"),
    enterprise: bool = typer.Option(False, "--enterprise"),
    org: Optional[str] = typer.Option(None, "--org"),
    json_output: bool = typer.Option(False, "--json"),
):
    """List skills of a managed plugin bundle (v3beta1)."""
    if org: config.temporary_org_id = org
    return _emit_output(
        managed_plugins.list_bundle_skills(bundle_id, after=after, first=first, enterprise=enterprise),
        f"Bundle {bundle_id} Skills",
        json_output,
    )

@plugins_app.command("get-skill")
@handle_api_error
def get_plugin_skill_cmd(
    bundle_id: str,
    skill_name: str,
    enterprise: bool = typer.Option(False, "--enterprise"),
    org: Optional[str] = typer.Option(None, "--org"),
    json_output: bool = typer.Option(False, "--json"),
):
    """Get a skill from a managed plugin bundle (v3beta1)."""
    if org: config.temporary_org_id = org
    return _emit_output(
        managed_plugins.get_bundle_skill(bundle_id, skill_name, enterprise=enterprise),
        f"Skill {skill_name}",
        json_output,
    )

@plugins_app.command("put-skill")
@handle_api_error
def put_plugin_skill_cmd(
    bundle_id: str,
    skill_name: str,
    content: Optional[str] = typer.Option(None, "--content", "-c", help="Skill markdown content"),
    file: Optional[Path] = typer.Option(None, "--file", "-f", help="Read skill content from file"),
    revision_token: Optional[str] = typer.Option(None, "--revision-token"),
    enterprise: bool = typer.Option(False, "--enterprise"),
    org: Optional[str] = typer.Option(None, "--org"),
    json_output: bool = typer.Option(False, "--json"),
):
    """Create or replace a skill in a managed plugin bundle (v3beta1)."""
    if org: config.temporary_org_id = org
    resolved_content = file.read_text() if file else content
    if resolved_content is None:
        console.print("[bold red]Error:[/bold red] Provide --content or --file")
        raise typer.Exit(1)
    return _emit_output(
        managed_plugins.put_bundle_skill(
            bundle_id, skill_name, resolved_content, revision_token=revision_token, enterprise=enterprise
        ),
        f"Skill {skill_name} Updated",
        json_output,
    )

@plugins_app.command("delete-skill")
@handle_api_error
def delete_plugin_skill_cmd(
    bundle_id: str,
    skill_name: str,
    revision_token: Optional[str] = typer.Option(None, "--revision-token"),
    enterprise: bool = typer.Option(False, "--enterprise"),
    org: Optional[str] = typer.Option(None, "--org"),
):
    """Delete a skill from a managed plugin bundle (v3beta1)."""
    if org: config.temporary_org_id = org
    if typer.confirm(f"Delete skill '{skill_name}' from bundle {bundle_id}?"):
        resp = managed_plugins.delete_bundle_skill(
            bundle_id, skill_name, revision_token=revision_token, enterprise=enterprise
        )
        console.print(f"[green]Skill '{skill_name}' deleted.[/green]")
        return resp
    return None

@plugins_app.command("upload")
@handle_api_error
def upload_plugin_cmd(
    payload: str = typer.Option(..., "--payload", help="JSON string or @file path with plugin files array"),
    revision_token: Optional[str] = typer.Option(None, "--revision-token"),
    enterprise: bool = typer.Option(False, "--enterprise"),
    org: Optional[str] = typer.Option(None, "--org"),
    json_output: bool = typer.Option(False, "--json"),
):
    """Upload or replace a managed plugin (v3beta1)."""
    if org: config.temporary_org_id = org
    files = _parse_json_arg(payload, "payload")
    return _emit_output(
        managed_plugins.upload_plugin(files, revision_token=revision_token, enterprise=enterprise),
        "Plugin Uploaded",
        json_output,
    )


# --- Security Profiles ---
@security_profiles_app.command("list")
@handle_api_error
def list_security_profiles_cmd(
    after: Optional[str] = typer.Option(None, "--after"),
    first: Optional[int] = typer.Option(None, "--first"),
    enterprise: bool = typer.Option(False, "--enterprise"),
    org: Optional[str] = typer.Option(None, "--org"),
    json_output: bool = typer.Option(False, "--json"),
):
    """List security profiles (v3beta1)."""
    if org: config.temporary_org_id = org
    return _emit_output(
        security_profiles.list_security_profiles(after=after, first=first, enterprise=enterprise),
        "Security Profiles",
        json_output,
    )

@security_profiles_app.command("get")
@handle_api_error
def get_security_profile_cmd(
    profile_id: str,
    enterprise: bool = typer.Option(False, "--enterprise"),
    org: Optional[str] = typer.Option(None, "--org"),
    json_output: bool = typer.Option(False, "--json"),
):
    """Get a security profile by ID (v3beta1)."""
    if org: config.temporary_org_id = org
    return _emit_output(
        security_profiles.get_security_profile(profile_id, enterprise=enterprise),
        f"Security Profile {profile_id}",
        json_output,
    )

@security_profiles_app.command("settings")
@handle_api_error
def get_security_profile_settings_cmd(
    enterprise: bool = typer.Option(False, "--enterprise"),
    org: Optional[str] = typer.Option(None, "--org"),
    json_output: bool = typer.Option(False, "--json"),
):
    """Get security profile default settings (v3beta1)."""
    if org: config.temporary_org_id = org
    return _emit_output(
        security_profiles.get_security_profile_settings(enterprise=enterprise),
        "Security Profile Settings",
        json_output,
    )


# --- Review Settings ---
@review_settings_app.command("triggers")
@handle_api_error
def list_review_triggers_cmd(
    after: Optional[str] = typer.Option(None, "--after"),
    first: Optional[int] = typer.Option(None, "--first"),
    kind: Optional[str] = typer.Option(None, "--kind"),
    org: Optional[str] = typer.Option(None, "--org"),
    json_output: bool = typer.Option(False, "--json"),
):
    """List default reviewer triggers (v3beta1)."""
    if org: config.temporary_org_id = org
    return _emit_output(
        review_settings.list_default_reviewer_triggers(after=after, first=first, kind=kind),
        "Default Reviewer Triggers",
        json_output,
    )

@review_settings_app.command("trigger-scopes")
@handle_api_error
def list_review_trigger_scopes_cmd(
    after: Optional[str] = typer.Option(None, "--after"),
    first: Optional[int] = typer.Option(None, "--first"),
    search: Optional[str] = typer.Option(None, "--search"),
    org: Optional[str] = typer.Option(None, "--org"),
    json_output: bool = typer.Option(False, "--json"),
):
    """List available Review trigger scopes (v3beta1)."""
    if org: config.temporary_org_id = org
    return _emit_output(
        review_settings.list_trigger_scopes(after=after, first=first, search=search),
        "Review Trigger Scopes",
        json_output,
    )


# --- AI Gateway ---
@ai_gateway_app.command("metrics")
@handle_api_error
def ai_gateway_metrics_cmd(
    metric: str = typer.Option(..., "--metric"),
    time_after: str = typer.Option(..., "--time-after"),
    time_before: str = typer.Option(..., "--time-before"),
    interval_seconds: Optional[int] = typer.Option(None, "--interval-seconds"),
    model: Optional[str] = typer.Option(None, "--model"),
    aggregation: Optional[str] = typer.Option(None, "--aggregation"),
    json_output: bool = typer.Option(False, "--json"),
):
    """Query AI Gateway metrics (v3beta1)."""
    return _emit_output(
        ai_gateway.query_ai_gateway_metrics(
            metric=metric,
            time_after=time_after,
            time_before=time_before,
            interval_seconds=interval_seconds,
            model=model,
            aggregation=aggregation,
        ),
        "AI Gateway Metrics",
        json_output,
    )

@ai_gateway_app.command("models")
@handle_api_error
def ai_gateway_models_cmd(json_output: bool = typer.Option(False, "--json")):
    """List AI Gateway model prices (v3beta1)."""
    return _emit_output(ai_gateway.list_ai_gateway_models(), "AI Gateway Models", json_output)


# --- Organization Settings ---
@org_settings_app.command("get-default-platform")
@handle_api_error
def get_default_platform_cmd(
    org: Optional[str] = typer.Option(None, "--org"),
    json_output: bool = typer.Option(False, "--json"),
):
    """Get organization default platform (v3beta1)."""
    if org: config.temporary_org_id = org
    return _emit_output(organization_settings.get_default_platform(), "Default Platform", json_output)

@org_settings_app.command("set-default-platform")
@handle_api_error
def set_default_platform_cmd(
    platform: Optional[str] = typer.Option(None, "--platform"),
    outpost_pool_id: Optional[str] = typer.Option(None, "--outpost-pool-id"),
    org: Optional[str] = typer.Option(None, "--org"),
    json_output: bool = typer.Option(False, "--json"),
):
    """Set organization default platform (v3beta1)."""
    if org: config.temporary_org_id = org
    return _emit_output(
        organization_settings.set_default_platform(platform=platform, outpost_pool_id=outpost_pool_id),
        "Default Platform Updated",
        json_output,
    )


# --- Additional Enterprise Sub-Commands ---
@roles_app.command("list")
@handle_api_error
def list_roles_cmd(
    after: Optional[str] = typer.Option(None, "--after"),
    first: Optional[int] = typer.Option(None, "--first"),
    json_output: bool = typer.Option(False, "--json"),
):
    """List enterprise RBAC roles."""
    return _emit_output(roles.list_roles(after=after, first=first), "Enterprise Roles", json_output)

@roles_app.command("get")
@handle_api_error
def get_role_cmd(role_id: str, json_output: bool = typer.Option(False, "--json")):
    """Get enterprise RBAC role details."""
    return _emit_output(roles.get_role(role_id), f"Role {role_id}", json_output)

@users_app.command("list")
@handle_api_error
def list_users_cmd(
    after: Optional[str] = typer.Option(None, "--after"),
    first: Optional[int] = typer.Option(None, "--first"),
    email: Optional[str] = typer.Option(None, "--email"),
    org: Optional[str] = typer.Option(None, "--org"),
    json_output: bool = typer.Option(False, "--json"),
):
    """List enterprise or organization users."""
    resp = (
        members.list_org_users(org_id=org, after=after, first=first, email=email)
        if org
        else members.list_users(after=after, first=first, email=email)
    )
    return _emit_output(resp, "Users", json_output)

@users_app.command("get")
@handle_api_error
def get_user_cmd(user_id: str, json_output: bool = typer.Option(False, "--json")):
    """Get enterprise user details."""
    return _emit_output(members.get_user(user_id), f"User {user_id}", json_output)

@users_app.command("invite")
@handle_api_error
def invite_users_cmd(
    emails: List[str] = typer.Option(..., "--email", "-e"),
    role_id: str = typer.Option(..., "--role-id"),
    json_output: bool = typer.Option(False, "--json"),
):
    """Invite users to the enterprise."""
    return _emit_output(members.invite_users(emails, role_id), "Users Invited", json_output)

@idp_groups_app.command("list")
@handle_api_error
def list_idp_groups_cmd(
    after: Optional[str] = typer.Option(None, "--after"),
    first: Optional[int] = typer.Option(None, "--first"),
    org: Optional[str] = typer.Option(None, "--org"),
    json_output: bool = typer.Option(False, "--json"),
):
    """List IDP group role assignments."""
    return _emit_output(
        idp_groups.list_idp_groups(after=after, first=first, org_id=org, org_scoped=bool(org)),
        "IDP Groups",
        json_output,
    )

@org_groups_app.command("get")
@handle_api_error
def get_org_groups_cmd(json_output: bool = typer.Option(False, "--json")):
    """Get enterprise org groups config and limits."""
    return _emit_output(org_groups.get_org_group_limits(), "Org Group Limits", json_output)

@hypervisors_app.command("list")
@handle_api_error
def list_hypervisors_cmd(
    after: Optional[str] = typer.Option(None, "--after"),
    first: Optional[int] = typer.Option(None, "--first"),
    status: Optional[str] = typer.Option(None, "--status"),
    json_output: bool = typer.Option(False, "--json"),
):
    """List enterprise hypervisors."""
    return _emit_output(
        hypervisors.list_hypervisors(after=after, first=first, status=status),
        "Hypervisors",
        json_output,
    )

@usage_policies_app.command("budgets")
@handle_api_error
def list_usage_budgets_cmd(
    after: Optional[str] = typer.Option(None, "--after"),
    first: Optional[int] = typer.Option(None, "--first"),
    json_output: bool = typer.Option(False, "--json"),
):
    """List usage policy budgets."""
    return _emit_output(usage_policies.list_budgets(after=after, first=first), "Usage Policy Budgets", json_output)

@usage_policies_app.command("tiers")
@handle_api_error
def list_usage_tiers_cmd(
    budget_id: str,
    after: Optional[str] = typer.Option(None, "--after"),
    first: Optional[int] = typer.Option(None, "--first"),
    json_output: bool = typer.Option(False, "--json"),
):
    """List tiers in a usage policy budget."""
    return _emit_output(usage_policies.list_tiers(budget_id, after=after, first=first), "Usage Policy Tiers", json_output)

@usage_policies_app.command("requests")
@handle_api_error
def list_usage_requests_cmd(
    budget_id: str,
    after: Optional[str] = typer.Option(None, "--after"),
    first: Optional[int] = typer.Option(None, "--first"),
    status: Optional[str] = typer.Option(None, "--status"),
    json_output: bool = typer.Option(False, "--json"),
):
    """List limit-increase requests for a budget."""
    return _emit_output(
        usage_policies.list_limit_requests(budget_id, after=after, first=first, status=status),
        "Limit Requests",
        json_output,
    )

@devin_connect_app.command("gateways")
@handle_api_error
def list_devin_connect_gateways_cmd(
    after: Optional[str] = typer.Option(None, "--after"),
    first: Optional[int] = typer.Option(None, "--first"),
    json_output: bool = typer.Option(False, "--json"),
):
    """List Devin Connect gateways."""
    return _emit_output(devin_connect.list_gateways(after=after, first=first), "Devin Connect Gateways", json_output)

@review_billing_app.command("list")
@handle_api_error
def list_review_billing_cmd(
    after: Optional[str] = typer.Option(None, "--after"),
    first: Optional[int] = typer.Option(None, "--first"),
    org: Optional[str] = typer.Option(None, "--org"),
    json_output: bool = typer.Option(False, "--json"),
):
    """List Review repository billing rules."""
    return _emit_output(
        review_settings.list_repo_billing_rules(after=after, first=first, org_id=org),
        "Review Billing Rules",
        json_output,
    )

@orgs_app.command("list")
@handle_api_error
def orgs_list_cmd(
    after: Optional[str] = typer.Option(None, "--after"),
    first: Optional[int] = typer.Option(None, "--first"),
    json_output: bool = typer.Option(False, "--json"),
):
    """List enterprise organizations."""
    return _emit_output(organizations.list_organizations(after=after, first=first), "Organizations", json_output)

@orgs_app.command("get")
@handle_api_error
def orgs_get_cmd(org_id: str, json_output: bool = typer.Option(False, "--json")):
    """Get enterprise organization details."""
    return _emit_output(organizations.get_organization(org_id), f"Organization {org_id}", json_output)

@orgs_app.command("create")
@handle_api_error
def orgs_create_cmd(
    name: str,
    max_session_acu_limit: Optional[int] = typer.Option(None, "--max-session-acu"),
    max_cycle_acu_limit: Optional[int] = typer.Option(None, "--max-cycle-acu"),
    json_output: bool = typer.Option(False, "--json"),
):
    """Create an enterprise organization."""
    return _emit_output(
        organizations.create_organization(
            name=name,
            max_session_acu_limit=max_session_acu_limit,
            max_cycle_acu_limit=max_cycle_acu_limit,
        ),
        "Organization Created",
        json_output,
    )

@orgs_app.command("update")
@handle_api_error
def orgs_update_cmd(
    org_id: str,
    name: Optional[str] = typer.Option(None, "--name"),
    max_session_acu_limit: Optional[int] = typer.Option(None, "--max-session-acu"),
    max_cycle_acu_limit: Optional[int] = typer.Option(None, "--max-cycle-acu"),
    json_output: bool = typer.Option(False, "--json"),
):
    """Update an enterprise organization."""
    return _emit_output(
        organizations.update_organization(
            org_id=org_id,
            name=name,
            max_session_acu_limit=max_session_acu_limit,
            max_cycle_acu_limit=max_cycle_acu_limit,
        ),
        f"Organization {org_id} Updated",
        json_output,
    )

@orgs_app.command("delete")
@handle_api_error
def orgs_delete_cmd(org_id: str):
    """Delete an enterprise organization."""
    if typer.confirm(f"Delete organization {org_id}?"):
        organizations.delete_organization(org_id)
        console.print(f"[green]Organization {org_id} deleted.[/green]")
    return None

if __name__ == "__main__":
    app()
