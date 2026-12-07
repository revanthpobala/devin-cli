# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.6.1] - 2026-12-07
### Fixed
- **Flat CLI Aliases (`attach`, `messages`, `get-session`, `history`, `update-playbook`, `delete-playbook`)**:
  - Fixed `NameError` in `devin attach` by adding the missing `--force` option.
  - Updated `devin messages` to read v3 `"items"` responses in addition to v1 `"messages"`.
  - Updated `devin get-session` to use `_extract_session_status()` so v3 `status` renders properly.
  - Removed unreachable duplicate `return` in `devin history`.
  - Marked `devin update-playbook` and `devin delete-playbook` CLI help strings as `[Deprecated -> plugins]`.
- **`attachments` Command Group & Download Handling**:
  - Registered `attachment_app` under `devin attachments` so `devin attachments upload` and `devin attachments download` are reachable from the CLI.
  - Fixed `devin attachments download` to write text (`str`) responses with `write_text()` instead of raising `TypeError` in `write_bytes()`.
- **Secrets Listing (`secrets list`, `list-secrets`)**: Updated table rows to display v3 `secret_id` and `key` fields with `id`/`name` fallback.
- **Playbooks Partial Update (`playbooks.update_playbook`, `playbooks.update_enterprise_playbook`)**: Made `title` optional in `update_playbook` and backfilled missing `title` or `body` from `GET` so partial updates like `devin update-playbook <id> --body ...` succeed.
- **v1 Session Creation (`sessions create`, `create-session`, `attach`)**: Avoided passing v3-only keyword arguments (`devin_mode`, `platform`, `resumable`, `structured_output_required`, `memory_enabled`) to `v1.sessions.create_session()` on v1 profiles.
- **Session Cost (`sessions cost`)**: Used `_extract_session_status()` so v3 session `status` renders properly instead of `null`, and routed no-arg `devin sessions cost` on v1 profiles to `consumption.get_enterprise_consumption()`.
- **Global & Per-Command `--json` Output + v3 Message/Knowledge Keys**:
  - Replaced `console.print(json.dumps(...))` with raw `print(json.dumps(...))` across `--json` outputs and quieted Rich console inside `handle_api_error`, preventing line-wrapping newlines inside long URLs and bracket markup stripping.
  - Tracked nested `@handle_api_error` depth and returned results from `create-session`, `attach`, `watch`, and `history`, fixing empty stdout on `devin --json create-session` / `attach` / `history`.
  - Stopped setting `DEVIN_OUTPUT_FORMAT=json` at import time when subcommand `--json` appears in `sys.argv`, routed client TLS warnings in `client.py` to `stderr`, and emitted JSON for `--json --version`.
  - Updated `sessions messages` (`list_messages_cmd`) and `messages` to read v3 `"items"` / `"source"` fields, and `knowledge list` / `list-knowledge` / `knowledge create` to read v3 `"items"` and `"note_id"`.
- **v1 Knowledge Lookup, URL Path Encoding & Base URL / v3 Guards**:
  - Updated `v1.knowledge.get_knowledge()` to resolve notes by scanning `GET /v1/knowledge` (matching live `v1-openapi.yaml`, which has no `GET /v1/knowledge/{note_id}`).
  - URL-encoded special path segments in `repositories` (`branch_name`, `repository_path`), `tags` (`tag`), `managed_plugins` (`skill_name`), `idp_groups` (`idp_group_name`), and `usage_policies` (`idp_group_name`).
  - Normalized `/v3beta1` suffixes in `_normalize_versioned_base_url()`, `V3Client._format_url()`, and `devin configure`, validated `v1`/`v3` API versions in `configure`, reloaded stale config files in `Config.save_prompt_hash()`, and guarded v3-only `consumption` subcommands on `v1` profiles.
- **Documentation (`README.md`)**: Marked `devin update-playbook` and `devin delete-playbook` as deprecated in favor of `devin plugins`, and clarified `devin list-knowledge` status for Skills-migrated accounts.

## [1.6.0] - 2026-12-06
### Added
- **Full Devin API v3 & v1 Endpoint Parity (222 v3 paths / 331 operations, 14 v1 paths / 22 operations)**:
  - **Automations (`devin automations`)**: `list`, `get`, `create`, `update`, `delete`, `schemas`, `templates` (`/v3/organizations/{org_id}/automations*`).
  - **Oncall (`devin oncall`)**: `list`, `get`, `create`, `update`, `delete`, `schemas` (`/v3/organizations/{org_id}/oncall/*`).
  - **Metrics (`devin metrics`)**: `dau`, `wau`, `mau`, `active-users`, `prs`, `searches`, `sessions`, `sessions-by-category`, `usage` (org and enterprise scopes).
  - **Consumption & ACU Limits (`devin consumption`)**: `cycles`, `daily`, `acu-limits`, `set-acu-limit`, `delete-acu-limit` plus org/session/user/service-user consumption APIs.
  - **Managed Plugins & Skills (`devin plugins`)**: `bundles`, `skills`, `get-skill`, `put-skill`, `delete-skill`, `upload` (`/v3beta1/**/managed-plugins/*`, `/v3beta1/**/plugins/uploads`).
  - **Security Profiles (`devin security-profiles`)**: `list`, `get`, `settings` + create/update/delete profile & settings APIs (`/v3beta1/**/security-profile*`).
  - **Review Settings & Billing (`devin review-settings`, `devin enterprise review-billing`)**: default reviewer triggers, trigger scopes, and repository billing rules.
  - **AI Gateway (`devin ai-gateway`)**: `metrics`, `models` (`/v3beta1/ai-gateway/*`).
  - **Organization Settings (`devin org-settings`)**: `get-default-platform`, `set-default-platform`.
  - **Enterprise Management (`devin enterprise`)**: Added `roles`, `users` (incl. `billing-orgs` & org membership), `idp-groups`, `org-groups`, `hypervisors`, `usage-policies` (budgets, tiers, limit-increase requests), `devin-connect` gateways, `orgs` CRUD, and enterprise session endpoints (`list_enterprise_sessions`, `send_enterprise_message`, etc.).
  - **Session Lifecycle**: Added `sessions sleep`, `sessions unarchive`, `sessions terminate --archive`, and `--memory-enabled/--no-memory-enabled` on `sessions create`.
  - **v1 Legacy Parity**: Added `v1` `get_session_attachments` and `get_enterprise_consumption`; enabled `sessions attachments` on v1 profiles.
- **Custom Enterprise Domain Support**: Full support for dedicated Devin Enterprise domains (e.g., `https://api.<company>.devinenterprise.com/v3` or custom `/api/v3` prefixes) across `configure`, `/v3/*`, and `/v3beta1/*` routing.

### Changed / Deprecated
- **Promoted `v3beta1` -> `v3` Endpoints**: Migrated `repositories`, `snapshot-setup` (`blueprints` / `builds`), `code-scans`, and `usage-policies` from `v3beta1` to stable `/v3/` paths matching the Devin v3 OpenAPI specification.
- **Official Deprecation Notices**: Marked `schedules` (superseded by `automations`) and `playbooks` (superseded by `plugins` / Skills) as `[Deprecated]` in CLI help while retaining backward compatibility for existing accounts.
- **Error Formatting**: Enhanced `client.py` to parse RFC 9457 `ProblemDetail` fields (`title`, `detail`, `error_code`, `errors`) and properly detect `/enterprise/` paths in missing-org hints.

### Fixed
- **v3 Session Status & Polling Loops**: Fixed `sessions get`, `sessions list`, `sessions wait`, `sessions create --wait`, `sessions watch`, `status`, `list-sessions`, and `chain` to read v3 `status` and `status_detail` (`exit`, `error`, `suspended`, `running`/`finished`, `waiting_for_user`, `waiting_for_approval`) instead of only v1 `status_enum`.
- **Corrected Endpoint Paths, Methods & Payloads**:
  - `sessions.terminate_session`: switched from `POST .../terminate` to `DELETE /v3/organizations/{org_id}/sessions/{devin_id}` and aligned list/message pagination to `first`/`after`.
  - `secrets.create_secret`: aligned v3 (`type`, `key`, `value`, `is_sensitive`, `note`) and v1 (`type`, `key`, `value`, `sensitive`, `note`, `scope`) payloads; added `--type`, `--is-sensitive`, `--note` flags to `secrets create`.
  - `schedules`: added missing `.patch()` to `BaseClient`/`ClientProxy`, fixed `list_schedules` (`limit`/`offset`), and added `get`/`update`/`delete` CLI commands.
  - `knowledge` & `playbooks`: preserved omitted fields from `GET` when performing fallback `PUT` updates.
  - `audit-logs`, `guardrails`, `tags`, `members.get_self`, `service-users`, `pr-reviews`, `repositories`, `code-scans`, `consumption.get_acu_limits`: corrected paths, HTTP methods, and query/body schemas.
  - `v1/attachments` & `v3/attachments`: fixed v1 `download_attachment` path (`attachments/{uuid}/{name}`) and URL-encoded attachment filenames.
- **CLI Sequencing & Isolation Bugs**:
  - Fixed global `--json` environment variable leakage across in-process invocations (`_JSON_SET_BY_CLI` and `_emit_output`).
  - Fixed `_extract_cli_arg` short-flag collisions (`-t`, `-o`, `-b`, `-c`, `-p`) so subcommand flags no longer overwrite global `--token`, `--org`, `--base-url`, `--config-file`, or `--profile`.
  - Fixed `Config.active_profile` setter to load disk config before accessing `self._data`.
  - Fixed `V3Client`/`V1Client` URL version mismatch when switching `--api-version` without overriding `--base-url`.

## [1.5.1] - 2026-09-04
### Fixed
- **Thread Context Propagation for Concurrent Commands (`repos status`, `sessions cost`)**:
  - Resolved an issue where commands utilizing `concurrent.futures.ThreadPoolExecutor` lost runtime credentials (`--token`, `--org`) in worker threads, causing `repos status` to emit fake 404 `"Not registered in Devin (404)"` errors when relying solely on global flags without environment variables.
  - Ensured `contextvars.copy_context().run` is executed per worker task and backed by instance-level fallback in `Config` to guarantee thread-safe credential access across any thread pool.
- **Root Callback Runtime Credential Re-application**:
  - Re-applied parsed flags and supported equals syntax (`--token=...`, `--org=...`) and flag aliases (`-t`, `-o`, `-b`, `-c`) so commands execute with correct credentials regardless of CLI argument order.
- **Non-Interactive `configure` Wizard Bypass**:
  - Completely eliminated interactive prompts in `devin configure` when `--token` is provided or in CI environments (`CI`, `GITHUB_ACTIONS`, `CONTINUOUS_INTEGRATION`, `TF_BUILD`), falling back cleanly to defaults (`base_url: https://api.devin.ai/v3`, `api_version: v3`) without requiring `--yes`.
  - Added graceful handling of `EOFError` / `KeyboardInterrupt` to prevent unhandled tracebacks.

## [1.5.0] - 2026-09-04
### Added
- **On-the-Fly Configuration & Global CLI Flags**: Root command now supports `--token`, `--org`, `--base-url`, `--api-version`, and `--config-file` flags, allowing complete credential configuration on the fly without writing to disk or modifying saved configs.
- **Predictable Precedence Resolution**: Formalized resolution order across all authentication paths:
  1. CLI Flags (`--token`, `--org`, `--base-url`, `--api-version`)
  2. Environment Variables (`DEVIN_API_TOKEN`, `DEVIN_ORG_ID`, `DEVIN_BASE_URL`, `DEVIN_API_VERSION`)
  3. Config File Profile (`DEVIN_CONFIG_FILE` or `~/.config/devin/config.json`)
  4. Defaults (`base_url: https://api.devin.ai/v3`, `api_version: v3`)
- **Zero Disk Writes / Deferred File Creation**: Initializing `Config` or invoking commands with flags/environment variables never touches the filesystem. Config file/directory creation is deferred strictly to explicit save actions (such as `devin configure`), fully unblocking read-only and ephemeral CI runners.
- **Non-Interactive `configure` Command**: Added `--yes` / `-y` flag and non-TTY stdin autodetection to `devin configure`. Omitting options in non-interactive mode falls back to default values and credentials instead of aborting.
- **Dynamic Config File Override**: Full support for `DEVIN_CONFIG_FILE` environment variable and `--config-file` flag to direct the CLI to custom config files.
- **Thread/Context-Safe Runtime Overrides**: Runtime overrides are stored via `contextvars.ContextVar` and cleanly scoped per invocation with `config.reset_runtime()`.
- **Pre-flight Validation & Scoping Hints**: `validate_for_api()` validates credentials before network requests and outputs helpful diagnostic hints (`Org ID: ...`) when endpoints require organization scoping.

### Fixed
- **Sanitized Token and Org Inputs**: Automatic trimming of leading/trailing whitespace and newlines from tokens and organization IDs.
- **Configure Prompt Bugs**: Fixed an issue where `devin configure` always prompted for API version even when non-interactive, and improved option handling so explicit flags bypass interactive prompts.

## [1.4.0] - 2026-08-01
### Added
- **Model Selection & Agent Modes**: Full support for `--devin-mode` / `--mode` / `--model` (`normal`, `fast`, `lite`, `ultra`, `fusion`), `--platform`, `--resumable / --no-resumable`, and `--structured-output-required` on `devin sessions create` and `devin create-session`.
- **Devin PR Reviews**: Added `devin pr-reviews trigger` and `devin pr-reviews get` to trigger and query pull request code reviews.
- **On-Demand Session Insights**: Added `devin sessions generate-insights <session_id>` (`POST /v3/organizations/{org_id}/sessions/{devin_id}/insights/generate`).
- **Organization Session Tags**: Added `devin tags list|append|replace|clear` to manage organization session tag policies.
- **Snapshot Setup / Blueprints**: Added `devin blueprints list|trigger-build|list-builds` to list blueprints and manage snapshot builds.
- **Enterprise Security & Operations Commands**:
  - `devin enterprise ip-access-list list|add|replace|clear`
  - `devin enterprise guardrails list`
  - `devin enterprise code-scans findings|metrics|remediate`
  - `devin enterprise queue` (health status)
  - `devin enterprise audit-logs list`
  - `devin enterprise service-users list|create-key|rotate-key|revoke-key`
- **Session Secrets Flag**: Support for `--session-secret KEY=VALUE` on `sessions create` for temporary session secret injection.

### Fixed
- **Beta Enterprise URL Scoping**: Fixed `client.py` URL builder to avoid force-injecting `/organizations/` into `v3beta1/enterprise/` endpoints.
- **JSON Schema Output Parsing**: Automatically parse `--structured-output-schema` string payloads into valid JSON schema objects to meet API specifications.
- **Unified `--json` Handling**: Standardized `--json` flag behavior across all new CLI subcommands and improved Rich console output stream handling in `@handle_api_error`.

## [1.3.4] - 2026-05-03
### Fixed
- **Scheduled Sessions API**: Updated the `schedules create` and `schedules update` commands to map the old `cron` and `title` fields to the new `frequency` and `name` properties required by the API. Added `schedule_type="recurring"` and fixed the update method to correctly use `PATCH`.
- CLI commands now properly read `name`, `frequency`, and `scheduled_session_id` from the API response instead of erroring out.

## [1.3.3] - 2026-04-21
### Fixed
- **ModuleNotFoundError: requests**: Replaced the leftover `requests` import and exception handling in `cli.py` with `httpx` to match project dependencies. This fixes installation errors via Homebrew and pipx.
- **Test Matrix**: Fixed `test_terminate_session` mock to correctly expect a `POST` request to the `/terminate` endpoint instead of `DELETE`.

## [1.3.2] - 2026-03-23
### Fixed
- **Service Token 403s**: `sessions get` and `sessions cost` now seamlessly fall back to the `list` endpoint with a `session_ids` filter to cleanly bypass 403 Forbidden errors for `cog_` Service Tokens.
- **Empty List Tables**: Fixed a core bug where `sessions list` displayed an empty table on v3 profiles by accurately parsing the returning `items` API key.
- **Terminate Hang**: Solved an architectural issue where `sessions terminate` would hang indefinitely on a 403 by shifting to the correct POST `/terminate` endpoint and strictly enforcing a 5-second `httpx` timeout.

## [1.3.1] - 2026-03-16
- **Global `--json` Output**: New orchestration flag that converts *all* CLI output and API errors into pure, parseable JSON for AI agents.
- **Knowledge Get Command**: Added `devin knowledge get <id>` and `devin get-knowledge <id>` to retrieve full note content.
- Missing v1 and v3 `get_knowledge` / `create_secret` cross-compatibility polyfills.

### Fixed
- **Audit Fixes**: Resolved 13 critical bugs found during full codebase audit (indentation errors, missing returns, duplicate imports, and terminal status handling).
- **Warning Suppression**: Suppressed `urllib3` SSL warnings in JSON mode to ensure clean stdout streams.

## [1.2.0] - 2026-03-11
### Added
- `sessions create` / `create-session` now exposes all 8 previously missing v3 API parameters: `--playbook-id`, `--tag`, `--repo`, `--knowledge-id`, `--secret-id`, `--session-link`, `--attachment-url`, `--create-as-user-id`.
- Profile feedback on session create: prints which profile and API version is being used.
- Explicit warning when v3-only flags (`--advanced-mode`, `--playbook-id`, `--repo`, `--secret-id`, `--session-link`, `--attachment-url`, `--create-as-user-id`) are passed on a v1 profile — instead of silently ignored.
### Fixed
- Removed `**kwargs` anti-pattern from `v1/sessions.create_session`. Typos in keyword args now raise `TypeError` instead of silently vanishing.
- v3-only params added as explicit no-ops in v1 `create_session` so the shared CLI call site works without `TypeError`.

## [1.1.9] - 2026-03-11
### Fixed
- `devin watch` terminal status message was printed inside a `Live` context, causing output corruption. Now printed after the `Live` block exits.
- `update-playbook` was sending an empty string title when `--title` was not passed, overwriting the existing playbook title. Now only sends fields that are explicitly provided.
- `chain` used bare `resp["session_id"]` key access which would raise `KeyError` on unexpected API responses. Now uses `.get()` with an explicit error guard.

## [1.1.8] - 2026-03-11
### Added
- Restored all 0.1.x flat commands: `watch`, `status`, `open`, `message`, `terminate`, `list-sessions`, `create-session`, `upload`, `list-knowledge`, `attach`, `update-tags`, `history`, `messages`, `get-session`, `update-knowledge`, `update-playbook`, `delete-playbook`, `list-secrets`, `delete-secret`, `chain`.
- `--wait` / `-w` flag on `create-session` and `sessions create` — blocks until the session reaches a terminal status.
- `sessions watch` now displays `structured_output` inline and uses exponential backoff (caps at 30s).
- `chain` command supports both inline `--playbooks` chaining and YAML workflow files.
- `attach` command correctly embeds the uploaded file URL in the session prompt.

## [1.1.7] - 2026-03-11
### Fixed
- `knowledge list` now correctly reads `notes` key from the v3 `knowledge/notes` endpoint, with `knowledge` as fallback. Also reads `title` in addition to `name` for display.
- `schedules list` now correctly reads `schedules` key from the v3 response, with `items` as fallback.

## [1.1.6] - 2026-03-11
### Fixed
- `repos list` now correctly reads `repo_path` (the actual v3beta1 API key) and resolves indexed state from `indexing_status.indexing_enabled`.
- `sessions cost` now reads `acus_consumed` (the real v3 field name) with a fallback to `acu_used` for v1.

## [1.1.5] - 2026-03-11
### Fixed
- `repos list` table now correctly resolves repository paths by handling direct list API responses and trying `repository_path`, `full_name`, `path`, and `name` keys in sequence.
- `sessions cost` now shows an informative message when `acu_used` is `null` (v1 API sessions or service tokens without cost visibility) instead of silently displaying null.

## [1.1.4] - 2026-03-11
### Fixed
- Fixed `NameError` crash in `v1/knowledge.py` (`macro` referenced but never declared as a parameter).
- Fixed typo in advanced mode session output message.
- Removed stale inline comments from `client.py` and `cli.py`.

### Changed
- Updated README with dedicated sections for v1 legacy API support, multi-profile management, session deduplication, and environment variable reference.

## [1.1.3] - 2026-03-11
### Fixed
- `repos list` now resolves blank Path column by trying `repository_path`, `path`, and `name` keys from the API response.
- `secrets list` no longer crashes when the API returns a raw list instead of a dict with a key.
- `sessions cost <id>` now pulls cost data from the org-scoped `get_session` endpoint instead of the enterprise-only consumption path.
- `sessions insights` on v1 now displays a readable error with a hint to switch to v3 instead of a confusing JSON blob.
- `--json` flag added to `repos list` and `secrets list` for raw programmatic output.

## [1.1.2] - 2026-03-11
### Fixed
- **Critical Profile Bug**: Stopped `cli.py` from statically overriding the active user profile back to `"default"` on every boot unless the `--profile` flag is explicitly passed over the terminal.

## [1.1.1] - 2026-03-11
### Fixed
- Fixed v1 API HTTP redirects stripping authorization headers on org-scoped endpoints (403 errors).
- Fixed `devin configure` crash due to a missing `Prompt` module import.
- Fixed v1 `devin sessions messages` command by creating a polyfill data extractor for legacy payloads.
- Fixed v1 `devin sessions insights` to gracefully exit instead of throwing a generic missing endpoint error.
- Fixed v1 API payload formats by universally switching from URL-encoded `data=` to strictly typed `json=` bodies.
- Fixed message display loop to properly fallback between v3 `content` and v1 `message` string definitions.

## [1.1.0] - 2026-03-11
### Added
- **Dual-Token Profiles**: Support for securely managing Personal (`apk_user_`) and Service Account (`cog_`) tokens via the `--profile` global flag.
- **Legacy API Proxy**: Native v1 API backward compatibility routing, allowing older legacy scripts to execute gracefully over the new v3 architecture.
- **Session Deduplication (Anti-Spam)**: Built-in SHA-256 caching of previous prompts to intercept and prevent accidental duplicate session creation loops.
- **Advanced Mode Auth**: Secure web browser intersection for `advanced_mode_url` requirements when initiating CLI sessions.
- **Playbook Safeguards**: Implemented strict 500KB payload limit warnings with manual overrides for Playbook creation and updates to prevent 413 HTTP crashes.
- **Dynamic Help Menus**: Typer help commands successfully dynamically reflect `(V1 Legacy Mode)` tags based on active profile switching.
- **Global `--version`**: New binary flag reporting accurate package metadata matching PyPI.

## [0.1.0] - 2024-05-23
### Added
- Initial release
- Session management (create, list, get, terminate)
- Message sending and history viewing
- Watch command for live status polling
- File attachments
- Knowledge, Playbook, and Secret management commands
- Shell completion support
