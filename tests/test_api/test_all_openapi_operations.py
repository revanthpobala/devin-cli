V3_OPS = [('DELETE', '/v3/enterprise/consumption/acu-limits/devin/organizations/{org_id}'), ('DELETE', '/v3/enterprise/idp-groups/{idp_group_name}'), ('DELETE', '/v3/enterprise/ip-access-list'), ('DELETE', '/v3/enterprise/knowledge/notes/{note_id}'), ('DELETE', '/v3/enterprise/members/idp-groups/{idp_group_name}'), ('DELETE', '/v3/enterprise/members/service-users/{service_user_id}'), ('DELETE', '/v3/enterprise/members/users/{user_id}'), ('DELETE', '/v3/enterprise/organizations/{org_id}'), ('DELETE', '/v3/enterprise/organizations/{org_id}/code-scans/{scan_id}/auto-scan'), ('DELETE', '/v3/enterprise/organizations/{org_id}/git-providers/permissions'), ('DELETE', '/v3/enterprise/organizations/{org_id}/git-providers/permissions/{git_permission_id}'), ('DELETE', '/v3/enterprise/organizations/{org_id}/members/idp-groups/{idp_group_name}'), ('DELETE', '/v3/enterprise/organizations/{org_id}/members/service-users/{service_user_id}'), ('DELETE', '/v3/enterprise/organizations/{org_id}/members/users/{user_id}'), ('DELETE', '/v3/enterprise/organizations/{org_id}/tags'), ('DELETE', '/v3/enterprise/organizations/{org_id}/tags/default'), ('DELETE', '/v3/enterprise/organizations/{org_id}/tags/{tag}'), ('DELETE', '/v3/enterprise/playbooks/{playbook_id}'), ('DELETE', '/v3/enterprise/snapshot-setup/blueprints/{blueprint_id}'), ('DELETE', '/v3/enterprise/snapshot-setup/blueprints/{blueprint_id}/files/{file_id}'), ('DELETE', '/v3/enterprise/usage-policies/budgets/{budget_id}/idp-groups/{idp_group_name}'), ('DELETE', '/v3/enterprise/usage-policies/tiers/{tier_id}'), ('DELETE', '/v3/enterprise/usage-policies/tiers/{tier_id}/users/{user_id}'), ('DELETE', '/v3/organizations/{org_id}/automations/{automation_id}'), ('DELETE', '/v3/organizations/{org_id}/code-scans/{scan_id}/auto-scan'), ('DELETE', '/v3/organizations/{org_id}/knowledge/notes/{note_id}'), ('DELETE', '/v3/organizations/{org_id}/oncall/responders/{responder_id}'), ('DELETE', '/v3/organizations/{org_id}/playbooks/{playbook_id}'), ('DELETE', '/v3/organizations/{org_id}/repositories/indexing'), ('DELETE', '/v3/organizations/{org_id}/repositories/{repository_path}/indexing'), ('DELETE', '/v3/organizations/{org_id}/repositories/{repository_path}/indexing/branches/{branch_name}'), ('DELETE', '/v3/organizations/{org_id}/schedules/{schedule_id}'), ('DELETE', '/v3/organizations/{org_id}/secrets/{secret_id}'), ('DELETE', '/v3/organizations/{org_id}/sessions/{devin_id}'), ('DELETE', '/v3/organizations/{org_id}/snapshot-setup/blueprints/{blueprint_id}'), ('DELETE', '/v3/organizations/{org_id}/snapshot-setup/blueprints/{blueprint_id}/files/{file_id}'), ('DELETE', '/v3/organizations/{org_id}/snapshot-setup/builds/{build_id}/pin'), ('DELETE', '/v3beta1/enterprise/devin-connect/gateways/{gateway_id}/destinations'), ('DELETE', '/v3beta1/enterprise/managed-plugins/bundles/{bundle_id}/skills/{skill_name}'), ('DELETE', '/v3beta1/enterprise/organizations/{org_id}/review-settings/repo-billing-rules/{rule_id}'), ('DELETE', '/v3beta1/enterprise/review-settings/repo-billing-rules/{rule_id}'), ('DELETE', '/v3beta1/enterprise/security-profiles/{profile_id}'), ('DELETE', '/v3beta1/enterprise/service-users/{service_user_id}/api-keys/{api_key_id}'), ('DELETE', '/v3beta1/organizations/{org_id}/managed-plugins/bundles/{bundle_id}/skills/{skill_name}'), ('DELETE', '/v3beta1/organizations/{org_id}/security-profiles/{profile_id}'), ('GET', '/v3/enterprise/audit-logs'), ('GET', '/v3/enterprise/code-scans/findings'), ('GET', '/v3/enterprise/code-scans/metrics'), ('GET', '/v3/enterprise/code-scans/profiles'), ('GET', '/v3/enterprise/code-scans/profiles/{profile_id}'), ('GET', '/v3/enterprise/code-scans/scans'), ('GET', '/v3/enterprise/consumption/acu-limits/devin'), ('GET', '/v3/enterprise/consumption/cycles'), ('GET', '/v3/enterprise/consumption/daily'), ('GET', '/v3/enterprise/consumption/daily/organizations/{org_id}'), ('GET', '/v3/enterprise/consumption/daily/service-users/{service_user_id}'), ('GET', '/v3/enterprise/consumption/daily/sessions'), ('GET', '/v3/enterprise/consumption/daily/sessions/{session_id}'), ('GET', '/v3/enterprise/consumption/daily/users/{user_id}'), ('GET', '/v3/enterprise/git-providers/connections'), ('GET', '/v3/enterprise/git-providers/connections/{connection_id}/repositories'), ('GET', '/v3/enterprise/hypervisors'), ('GET', '/v3/enterprise/idp-groups'), ('GET', '/v3/enterprise/ip-access-list'), ('GET', '/v3/enterprise/knowledge/folders'), ('GET', '/v3/enterprise/knowledge/notes'), ('GET', '/v3/enterprise/knowledge/notes/{note_id}'), ('GET', '/v3/enterprise/members/idp-groups'), ('GET', '/v3/enterprise/members/idp-groups/{idp_group_name}'), ('GET', '/v3/enterprise/members/idp-users'), ('GET', '/v3/enterprise/members/service-users'), ('GET', '/v3/enterprise/members/service-users/{service_user_id}'), ('GET', '/v3/enterprise/members/users'), ('GET', '/v3/enterprise/members/users/{user_id}'), ('GET', '/v3/enterprise/metrics/active-users'), ('GET', '/v3/enterprise/metrics/dau'), ('GET', '/v3/enterprise/metrics/mau'), ('GET', '/v3/enterprise/metrics/prs'), ('GET', '/v3/enterprise/metrics/searches'), ('GET', '/v3/enterprise/metrics/sessions'), ('GET', '/v3/enterprise/metrics/sessions-by-category'), ('GET', '/v3/enterprise/metrics/usage'), ('GET', '/v3/enterprise/metrics/wau'), ('GET', '/v3/enterprise/org-group-limits'), ('GET', '/v3/enterprise/organizations'), ('GET', '/v3/enterprise/organizations/{org_id}'), ('GET', '/v3/enterprise/organizations/{org_id}/audit-logs'), ('GET', '/v3/enterprise/organizations/{org_id}/code-scans/{scan_id}'), ('GET', '/v3/enterprise/organizations/{org_id}/git-providers/permissions'), ('GET', '/v3/enterprise/organizations/{org_id}/members/idp-groups'), ('GET', '/v3/enterprise/organizations/{org_id}/members/idp-groups/{idp_group_name}'), ('GET', '/v3/enterprise/organizations/{org_id}/members/idp-users'), ('GET', '/v3/enterprise/organizations/{org_id}/members/service-users'), ('GET', '/v3/enterprise/organizations/{org_id}/members/users'), ('GET', '/v3/enterprise/organizations/{org_id}/metrics/usage'), ('GET', '/v3/enterprise/organizations/{org_id}/tags'), ('GET', '/v3/enterprise/organizations/{org_id}/tags/default'), ('GET', '/v3/enterprise/playbooks'), ('GET', '/v3/enterprise/playbooks/{playbook_id}'), ('GET', '/v3/enterprise/pr-reviews'), ('GET', '/v3/enterprise/queue'), ('GET', '/v3/enterprise/roles'), ('GET', '/v3/enterprise/roles/{role_id}'), ('GET', '/v3/enterprise/sessions'), ('GET', '/v3/enterprise/sessions/insights'), ('GET', '/v3/enterprise/sessions/{devin_id}'), ('GET', '/v3/enterprise/sessions/{devin_id}/attachments'), ('GET', '/v3/enterprise/sessions/{devin_id}/insights'), ('GET', '/v3/enterprise/sessions/{devin_id}/messages'), ('GET', '/v3/enterprise/sessions/{devin_id}/tags'), ('GET', '/v3/enterprise/snapshot-setup/blueprints'), ('GET', '/v3/enterprise/snapshot-setup/blueprints/{blueprint_id}'), ('GET', '/v3/enterprise/snapshot-setup/blueprints/{blueprint_id}/contents'), ('GET', '/v3/enterprise/snapshot-setup/blueprints/{blueprint_id}/files'), ('GET', '/v3/enterprise/snapshot-setup/blueprints/{blueprint_id}/files/{file_id}/contents'), ('GET', '/v3/enterprise/usage-policies/budgets'), ('GET', '/v3/enterprise/usage-policies/budgets/{budget_id}/idp-groups'), ('GET', '/v3/enterprise/usage-policies/budgets/{budget_id}/idp-groups/{idp_group_name}'), ('GET', '/v3/enterprise/usage-policies/budgets/{budget_id}/requests'), ('GET', '/v3/enterprise/usage-policies/budgets/{budget_id}/tiers'), ('GET', '/v3/enterprise/usage-policies/budgets/{budget_id}/users/{user_id}'), ('GET', '/v3/enterprise/usage-policies/requests/{request_id}'), ('GET', '/v3/enterprise/usage-policies/tiers/{tier_id}'), ('GET', '/v3/enterprise/usage-policies/tiers/{tier_id}/users'), ('GET', '/v3/organizations/{org_id}/attachments/{uuid}/{name}'), ('GET', '/v3/organizations/{org_id}/automations'), ('GET', '/v3/organizations/{org_id}/automations/schemas'), ('GET', '/v3/organizations/{org_id}/automations/templates'), ('GET', '/v3/organizations/{org_id}/automations/{automation_id}'), ('GET', '/v3/organizations/{org_id}/code-scans/findings'), ('GET', '/v3/organizations/{org_id}/code-scans/metrics'), ('GET', '/v3/organizations/{org_id}/code-scans/profiles'), ('GET', '/v3/organizations/{org_id}/code-scans/profiles/{profile_id}'), ('GET', '/v3/organizations/{org_id}/code-scans/scans'), ('GET', '/v3/organizations/{org_id}/code-scans/{scan_id}'), ('GET', '/v3/organizations/{org_id}/consumption/daily'), ('GET', '/v3/organizations/{org_id}/consumption/daily/service-users/{service_user_id}'), ('GET', '/v3/organizations/{org_id}/consumption/daily/sessions/{session_id}'), ('GET', '/v3/organizations/{org_id}/consumption/daily/users/{user_id}'), ('GET', '/v3/organizations/{org_id}/knowledge/folders'), ('GET', '/v3/organizations/{org_id}/knowledge/notes'), ('GET', '/v3/organizations/{org_id}/knowledge/notes/{note_id}'), ('GET', '/v3/organizations/{org_id}/metrics/active-users'), ('GET', '/v3/organizations/{org_id}/metrics/dau'), ('GET', '/v3/organizations/{org_id}/metrics/mau'), ('GET', '/v3/organizations/{org_id}/metrics/prs'), ('GET', '/v3/organizations/{org_id}/metrics/searches'), ('GET', '/v3/organizations/{org_id}/metrics/sessions'), ('GET', '/v3/organizations/{org_id}/metrics/usage'), ('GET', '/v3/organizations/{org_id}/metrics/wau'), ('GET', '/v3/organizations/{org_id}/oncall/responders'), ('GET', '/v3/organizations/{org_id}/oncall/responders/{responder_id}'), ('GET', '/v3/organizations/{org_id}/oncall/schemas'), ('GET', '/v3/organizations/{org_id}/playbooks'), ('GET', '/v3/organizations/{org_id}/playbooks/{playbook_id}'), ('GET', '/v3/organizations/{org_id}/pr-reviews'), ('GET', '/v3/organizations/{org_id}/repositories'), ('GET', '/v3/organizations/{org_id}/repositories/indexing'), ('GET', '/v3/organizations/{org_id}/repositories/{repository_path}/indexing'), ('GET', '/v3/organizations/{org_id}/schedules'), ('GET', '/v3/organizations/{org_id}/schedules/{schedule_id}'), ('GET', '/v3/organizations/{org_id}/secrets'), ('GET', '/v3/organizations/{org_id}/sessions'), ('GET', '/v3/organizations/{org_id}/sessions/insights'), ('GET', '/v3/organizations/{org_id}/sessions/{devin_id}'), ('GET', '/v3/organizations/{org_id}/sessions/{devin_id}/attachments'), ('GET', '/v3/organizations/{org_id}/sessions/{devin_id}/insights'), ('GET', '/v3/organizations/{org_id}/sessions/{devin_id}/messages'), ('GET', '/v3/organizations/{org_id}/sessions/{devin_id}/tags'), ('GET', '/v3/organizations/{org_id}/snapshot-setup/blueprints'), ('GET', '/v3/organizations/{org_id}/snapshot-setup/blueprints/{blueprint_id}'), ('GET', '/v3/organizations/{org_id}/snapshot-setup/blueprints/{blueprint_id}/contents'), ('GET', '/v3/organizations/{org_id}/snapshot-setup/blueprints/{blueprint_id}/files'), ('GET', '/v3/organizations/{org_id}/snapshot-setup/blueprints/{blueprint_id}/files/{file_id}/contents'), ('GET', '/v3/organizations/{org_id}/snapshot-setup/builds'), ('GET', '/v3/organizations/{org_id}/snapshot-setup/builds/{build_id}'), ('GET', '/v3/organizations/{org_id}/snapshot-setup/builds/{build_id}/logs'), ('GET', '/v3/self'), ('GET', '/v3beta1/ai-gateway/metrics'), ('GET', '/v3beta1/ai-gateway/models'), ('GET', '/v3beta1/enterprise/devin-connect/gateways'), ('GET', '/v3beta1/enterprise/guardrail-violations'), ('GET', '/v3beta1/enterprise/managed-plugins/bundles'), ('GET', '/v3beta1/enterprise/managed-plugins/bundles/{bundle_id}/skills'), ('GET', '/v3beta1/enterprise/managed-plugins/bundles/{bundle_id}/skills/{skill_name}'), ('GET', '/v3beta1/enterprise/organizations/{org_id}/guardrail-violations'), ('GET', '/v3beta1/enterprise/organizations/{org_id}/review-settings/repo-billing-rules'), ('GET', '/v3beta1/enterprise/review-settings/repo-billing-rules'), ('GET', '/v3beta1/enterprise/security-profile-settings'), ('GET', '/v3beta1/enterprise/security-profiles'), ('GET', '/v3beta1/enterprise/security-profiles/{profile_id}'), ('GET', '/v3beta1/enterprise/service-users/{service_user_id}/api-keys'), ('GET', '/v3beta1/organizations/{org_id}/default-platform'), ('GET', '/v3beta1/organizations/{org_id}/managed-plugins/bundles'), ('GET', '/v3beta1/organizations/{org_id}/managed-plugins/bundles/{bundle_id}/skills'), ('GET', '/v3beta1/organizations/{org_id}/managed-plugins/bundles/{bundle_id}/skills/{skill_name}'), ('GET', '/v3beta1/organizations/{org_id}/members/idp-users'), ('GET', '/v3beta1/organizations/{org_id}/members/users'), ('GET', '/v3beta1/organizations/{org_id}/members/users/{user_id}'), ('GET', '/v3beta1/organizations/{org_id}/review-settings/default-reviewer/triggers'), ('GET', '/v3beta1/organizations/{org_id}/review-settings/trigger-scopes'), ('GET', '/v3beta1/organizations/{org_id}/security-profile-settings'), ('GET', '/v3beta1/organizations/{org_id}/security-profiles'), ('GET', '/v3beta1/organizations/{org_id}/security-profiles/{profile_id}'), ('PATCH', '/v3/enterprise/members/idp-groups/{idp_group_name}'), ('PATCH', '/v3/enterprise/members/service-users/{service_user_id}'), ('PATCH', '/v3/enterprise/members/users/{user_id}'), ('PATCH', '/v3/enterprise/organizations/{org_id}'), ('PATCH', '/v3/enterprise/organizations/{org_id}/code-scans/{scan_id}/findings'), ('PATCH', '/v3/enterprise/organizations/{org_id}/code-scans/{scan_id}/findings/{finding_id}'), ('PATCH', '/v3/enterprise/organizations/{org_id}/git-providers/permissions/{git_permission_id}'), ('PATCH', '/v3/enterprise/organizations/{org_id}/members/idp-groups/{idp_group_name}'), ('PATCH', '/v3/enterprise/organizations/{org_id}/members/service-users/{service_user_id}'), ('PATCH', '/v3/enterprise/organizations/{org_id}/members/users/{user_id}'), ('PATCH', '/v3/enterprise/usage-policies/budgets/{budget_id}'), ('PATCH', '/v3/enterprise/usage-policies/budgets/{budget_id}/users/{user_id}'), ('PATCH', '/v3/enterprise/usage-policies/tiers/{tier_id}'), ('PATCH', '/v3/organizations/{org_id}/automations/{automation_id}'), ('PATCH', '/v3/organizations/{org_id}/code-scans/{scan_id}/findings'), ('PATCH', '/v3/organizations/{org_id}/code-scans/{scan_id}/findings/{finding_id}'), ('PATCH', '/v3/organizations/{org_id}/oncall/responders/{responder_id}'), ('PATCH', '/v3/organizations/{org_id}/schedules/{schedule_id}'), ('PATCH', '/v3/organizations/{org_id}/snapshot-setup/blueprints/{blueprint_id}'), ('PATCH', '/v3beta1/enterprise/security-profile-settings'), ('PATCH', '/v3beta1/enterprise/security-profiles/{profile_id}'), ('PATCH', '/v3beta1/organizations/{org_id}/review-settings/default-reviewer/triggers'), ('PATCH', '/v3beta1/organizations/{org_id}/security-profile-settings'), ('PATCH', '/v3beta1/organizations/{org_id}/security-profiles/{profile_id}'), ('POST', '/v3/enterprise/idp-groups'), ('POST', '/v3/enterprise/ip-access-list'), ('POST', '/v3/enterprise/knowledge/notes'), ('POST', '/v3/enterprise/members/idp-groups/{idp_group_name}'), ('POST', '/v3/enterprise/members/service-users/{service_user_id}'), ('POST', '/v3/enterprise/members/users'), ('POST', '/v3/enterprise/organizations'), ('POST', '/v3/enterprise/organizations/{org_id}/code-scans'), ('POST', '/v3/enterprise/organizations/{org_id}/code-scans/ingestion'), ('POST', '/v3/enterprise/organizations/{org_id}/code-scans/{scan_id}/auto-scan'), ('POST', '/v3/enterprise/organizations/{org_id}/code-scans/{scan_id}/cancel'), ('POST', '/v3/enterprise/organizations/{org_id}/code-scans/{scan_id}/findings/link-session'), ('POST', '/v3/enterprise/organizations/{org_id}/code-scans/{scan_id}/findings/remediate'), ('POST', '/v3/enterprise/organizations/{org_id}/code-scans/{scan_id}/findings/unlink-session'), ('POST', '/v3/enterprise/organizations/{org_id}/code-scans/{scan_id}/findings/{finding_id}/link-session'), ('POST', '/v3/enterprise/organizations/{org_id}/code-scans/{scan_id}/findings/{finding_id}/remediate'), ('POST', '/v3/enterprise/organizations/{org_id}/code-scans/{scan_id}/findings/{finding_id}/unlink-session'), ('POST', '/v3/enterprise/organizations/{org_id}/code-scans/{scan_id}/recover'), ('POST', '/v3/enterprise/organizations/{org_id}/code-scans/{scan_id}/scan-new-commits'), ('POST', '/v3/enterprise/organizations/{org_id}/git-providers/permissions'), ('POST', '/v3/enterprise/organizations/{org_id}/members/idp-groups/{idp_group_name}'), ('POST', '/v3/enterprise/organizations/{org_id}/members/service-users/{service_user_id}'), ('POST', '/v3/enterprise/organizations/{org_id}/members/users/{user_id}'), ('POST', '/v3/enterprise/organizations/{org_id}/tags'), ('POST', '/v3/enterprise/playbooks'), ('POST', '/v3/enterprise/pr-reviews'), ('POST', '/v3/enterprise/sessions/{devin_id}/insights/generate'), ('POST', '/v3/enterprise/sessions/{devin_id}/messages'), ('POST', '/v3/enterprise/sessions/{devin_id}/tags'), ('POST', '/v3/enterprise/snapshot-setup/blueprints'), ('POST', '/v3/enterprise/snapshot-setup/blueprints/{blueprint_id}/files'), ('POST', '/v3/enterprise/usage-policies/budgets'), ('POST', '/v3/enterprise/usage-policies/budgets/{budget_id}/tiers'), ('POST', '/v3/enterprise/usage-policies/requests/{request_id}/approve'), ('POST', '/v3/enterprise/usage-policies/requests/{request_id}/deny'), ('POST', '/v3/organizations/{org_id}/attachments'), ('POST', '/v3/organizations/{org_id}/automations'), ('POST', '/v3/organizations/{org_id}/code-scans'), ('POST', '/v3/organizations/{org_id}/code-scans/ingestion'), ('POST', '/v3/organizations/{org_id}/code-scans/{scan_id}/auto-scan'), ('POST', '/v3/organizations/{org_id}/code-scans/{scan_id}/cancel'), ('POST', '/v3/organizations/{org_id}/code-scans/{scan_id}/findings/link-session'), ('POST', '/v3/organizations/{org_id}/code-scans/{scan_id}/findings/remediate'), ('POST', '/v3/organizations/{org_id}/code-scans/{scan_id}/findings/unlink-session'), ('POST', '/v3/organizations/{org_id}/code-scans/{scan_id}/findings/{finding_id}/link-session'), ('POST', '/v3/organizations/{org_id}/code-scans/{scan_id}/findings/{finding_id}/remediate'), ('POST', '/v3/organizations/{org_id}/code-scans/{scan_id}/findings/{finding_id}/unlink-session'), ('POST', '/v3/organizations/{org_id}/code-scans/{scan_id}/recover'), ('POST', '/v3/organizations/{org_id}/code-scans/{scan_id}/scan-new-commits'), ('POST', '/v3/organizations/{org_id}/knowledge/notes'), ('POST', '/v3/organizations/{org_id}/oncall/responders'), ('POST', '/v3/organizations/{org_id}/playbooks'), ('POST', '/v3/organizations/{org_id}/pr-reviews'), ('POST', '/v3/organizations/{org_id}/schedules'), ('POST', '/v3/organizations/{org_id}/secrets'), ('POST', '/v3/organizations/{org_id}/sessions'), ('POST', '/v3/organizations/{org_id}/sessions/{devin_id}/archive'), ('POST', '/v3/organizations/{org_id}/sessions/{devin_id}/insights/generate'), ('POST', '/v3/organizations/{org_id}/sessions/{devin_id}/messages'), ('POST', '/v3/organizations/{org_id}/sessions/{devin_id}/sleep'), ('POST', '/v3/organizations/{org_id}/sessions/{devin_id}/tags'), ('POST', '/v3/organizations/{org_id}/sessions/{devin_id}/unarchive'), ('POST', '/v3/organizations/{org_id}/snapshot-setup/blueprints'), ('POST', '/v3/organizations/{org_id}/snapshot-setup/blueprints/{blueprint_id}/files'), ('POST', '/v3/organizations/{org_id}/snapshot-setup/builds'), ('POST', '/v3/organizations/{org_id}/snapshot-setup/builds/{build_id}/cancel'), ('POST', '/v3/organizations/{org_id}/snapshot-setup/builds/{build_id}/pin'), ('POST', '/v3beta1/enterprise/devin-connect/gateways/{gateway_id}/destinations'), ('POST', '/v3beta1/enterprise/security-profiles'), ('POST', '/v3beta1/enterprise/service-users/{service_user_id}/api-keys'), ('POST', '/v3beta1/enterprise/service-users/{service_user_id}/api-keys/{api_key_id}/rotate'), ('POST', '/v3beta1/organizations/{org_id}/security-profiles'), ('PUT', '/v3/enterprise/consumption/acu-limits/devin/organizations/{org_id}'), ('PUT', '/v3/enterprise/ip-access-list'), ('PUT', '/v3/enterprise/knowledge/notes/{note_id}'), ('PUT', '/v3/enterprise/members/users/billing-orgs'), ('PUT', '/v3/enterprise/org-group-limits'), ('PUT', '/v3/enterprise/organizations/{org_id}/code-scans/{scan_id}/effort'), ('PUT', '/v3/enterprise/organizations/{org_id}/code-scans/{scan_id}/profile'), ('PUT', '/v3/enterprise/organizations/{org_id}/git-providers/permissions'), ('PUT', '/v3/enterprise/organizations/{org_id}/tags'), ('PUT', '/v3/enterprise/organizations/{org_id}/tags/default'), ('PUT', '/v3/enterprise/playbooks/{playbook_id}'), ('PUT', '/v3/enterprise/sessions/{devin_id}/tags'), ('PUT', '/v3/enterprise/snapshot-setup/blueprints/{blueprint_id}'), ('PUT', '/v3/enterprise/usage-policies/budgets/{budget_id}/idp-groups/{idp_group_name}'), ('PUT', '/v3/enterprise/usage-policies/budgets/{budget_id}/organizations/{org_id}'), ('PUT', '/v3/enterprise/usage-policies/tiers/{tier_id}/users/{user_id}'), ('PUT', '/v3/organizations/{org_id}/code-scans/{scan_id}/effort'), ('PUT', '/v3/organizations/{org_id}/code-scans/{scan_id}/profile'), ('PUT', '/v3/organizations/{org_id}/knowledge/notes/{note_id}'), ('PUT', '/v3/organizations/{org_id}/playbooks/{playbook_id}'), ('PUT', '/v3/organizations/{org_id}/repositories/indexing'), ('PUT', '/v3/organizations/{org_id}/repositories/{repository_path}/indexing'), ('PUT', '/v3/organizations/{org_id}/sessions/{devin_id}/tags'), ('PUT', '/v3beta1/enterprise/devin-connect/gateways/{gateway_id}/destinations'), ('PUT', '/v3beta1/enterprise/managed-plugins/bundles/{bundle_id}/skills/{skill_name}'), ('PUT', '/v3beta1/enterprise/organizations/{org_id}/review-settings/repo-billing-rules'), ('PUT', '/v3beta1/enterprise/plugins/uploads'), ('PUT', '/v3beta1/enterprise/review-settings/repo-billing-rules'), ('PUT', '/v3beta1/organizations/{org_id}/default-platform'), ('PUT', '/v3beta1/organizations/{org_id}/managed-plugins/bundles/{bundle_id}/skills/{skill_name}'), ('PUT', '/v3beta1/organizations/{org_id}/plugins/uploads')]

V1_OPS = [('DELETE', '/v1/knowledge/{note_id}'), ('DELETE', '/v1/playbooks/{playbook_id}'), ('DELETE', '/v1/secrets/{secret_id}'), ('DELETE', '/v1/sessions/{session_id}'), ('GET', '/v1/attachments/{uuid}/{name}'), ('GET', '/v1/enterprise/consumption'), ('GET', '/v1/knowledge'), ('GET', '/v1/playbooks'), ('GET', '/v1/playbooks/{playbook_id}'), ('GET', '/v1/secrets'), ('GET', '/v1/sessions'), ('GET', '/v1/sessions/{session_id}'), ('GET', '/v1/sessions/{session_id}/attachments'), ('POST', '/v1/attachments'), ('POST', '/v1/knowledge'), ('POST', '/v1/playbooks'), ('POST', '/v1/secrets'), ('POST', '/v1/sessions'), ('POST', '/v1/sessions/{session_id}/message'), ('PUT', '/v1/knowledge/{note_id}'), ('PUT', '/v1/playbooks/{playbook_id}'), ('PUT', '/v1/sessions/{session_id}/tags')]

import json
import re
import respx
from httpx import Response
from typer.testing import CliRunner

from devin_cli.api import (
    ai_gateway,
    attachments,
    audit_logs,
    automations,
    blueprints,
    code_scans,
    consumption,
    devin_connect,
    guardrail_violations,
    hypervisors,
    idp_groups,
    ip_access_list,
    knowledge,
    managed_plugins,
    members,
    metrics,
    oncall,
    org_groups,
    organization_settings,
    organizations,
    playbooks,
    pr_reviews,
    queue,
    repositories,
    review_settings,
    roles,
    schedules,
    secrets,
    security_profiles,
    service_users,
    sessions,
    tags,
    usage_policies,
)
from devin_cli.cli import app
from devin_cli.config import config

runner = CliRunner()


def _compile_matchers(ops):
    def tmpl_to_regex(tmpl):
        rx = re.escape(tmpl)
        rx = rx.replace(re.escape("{repository_path}"), r"[^/]+/[^/]+")
        rx = re.sub(r"\\\{[^}]+\\\}", r"[^/]+", rx)
        return re.compile("^" + rx + "$")

    # Sort static paths before parameterized paths (fewest placeholders first, longest literal prefix first)
    def sort_key(item):
        _, tmpl = item
        return (tmpl.count("{"), -len(tmpl))

    return [(m, p, tmpl_to_regex(p)) for m, p in sorted(ops, key=sort_key)]


def _match_recorded(recorded, compiled):
    matched = set()
    unmatched = []
    for rm, rp in recorded:
        hit = False
        for em, ep, rx in compiled:
            if rm == em and rx.match(rp):
                matched.add((em, ep))
                hit = True
                break
        if not hit:
            unmatched.append((rm, rp))
    return matched, unmatched


def test_all_331_v3_operations(tmp_path, monkeypatch):
    monkeypatch.setenv("DEVIN_CONFIG_FILE", str(tmp_path / "cfg_v3.json"))
    config.set_config_file(tmp_path / "cfg_v3.json")
    monkeypatch.setenv("DEVIN_API_VERSION", "v3")
    config.runtime.api_version = "v3"
    config.runtime.base_url = "https://api.devin.ai/v3"
    config.runtime.api_token = "cog_test"
    config.runtime.org_id = "ORG1"

    sample_file = tmp_path / "sample.txt"
    sample_file.write_text("hello")
    recorded = []

    with respx.mock(assert_all_called=False) as mock:
        mock.route().mock(
            side_effect=lambda req: (
                recorded.append((req.method, req.url.path))
                or Response(200, json={"items": [], "name": "n", "body": "b", "trigger": "t"})
            )
        )

        # ai_gateway (2)
        ai_gateway.query_ai_gateway_metrics("m", "t1", "t2")
        ai_gateway.list_ai_gateway_models()
        # attachments (2)
        attachments.upload_file(str(sample_file))
        attachments.download_attachment("u1", "f.txt")
        # audit_logs (2)
        audit_logs.list_audit_logs()
        audit_logs.list_org_audit_logs()
        # automations (7)
        automations.list_automations()
        automations.create_automation("n", [], [], {})
        automations.get_automation_schemas()
        automations.list_automation_templates()
        automations.get_automation("a1")
        automations.update_automation("a1", name="n2")
        automations.delete_automation("a1")
        # blueprints (27)
        for ent in (False, True):
            blueprints.list_blueprints(enterprise=ent)
            blueprints.create_blueprint(contents="c", enterprise=ent)
            blueprints.get_blueprint("bp1", enterprise=ent)
            blueprints.update_blueprint("bp1", contents="c2", enterprise=ent)
            blueprints.delete_blueprint("bp1", enterprise=ent)
            blueprints.get_blueprint_contents("bp1", enterprise=ent)
            blueprints.list_blueprint_files("bp1", enterprise=ent)
            blueprints.upload_blueprint_file("bp1", str(sample_file), enterprise=ent)
            blueprints.delete_blueprint_file("bp1", "f1", enterprise=ent)
            blueprints.get_blueprint_file_contents("bp1", "f1", enterprise=ent)
        blueprints.trigger_build()
        blueprints.list_builds()
        blueprints.get_build("b1")
        blueprints.cancel_build("b1")
        blueprints.get_build_logs("b1")
        blueprints.pin_build("b1")
        blueprints.unpin_build("b1")
        # code_scans (46)
        for ent in (True, False):
            code_scans.list_code_scan_findings(enterprise=ent)
            code_scans.get_code_scan_metrics("t2", "t1", enterprise=ent)
            code_scans.list_code_scan_profiles(enterprise=ent)
            code_scans.get_code_scan_profile("p1", enterprise=ent)
            code_scans.list_code_scans(enterprise=ent)
        for eo in (False, True):
            code_scans.start_code_scan(enterprise_org=eo)
            code_scans.start_ingestion_scan("p1", enterprise_org=eo)
            code_scans.get_code_scan("s1", enterprise_org=eo)
            code_scans.create_auto_scan_schedule("s1", "FREQ=DAILY", enterprise_org=eo)
            code_scans.delete_auto_scan_schedule("s1", enterprise_org=eo)
            code_scans.cancel_code_scan("s1", enterprise_org=eo)
            code_scans.update_code_scan_effort("s1", "high", enterprise_org=eo)
            code_scans.update_findings_status("s1", "resolved", enterprise_org=eo)
            code_scans.link_findings_session("s1", "dev1", ["f1"], enterprise_org=eo)
            code_scans.remediate_code_scan_findings("s1", enterprise_org=eo)
            code_scans.unlink_findings_session("s1", ["f1"], enterprise_org=eo)
            code_scans.update_finding_status("s1", "f1", "resolved", enterprise_org=eo)
            code_scans.link_finding_session("s1", "f1", "dev1", enterprise_org=eo)
            code_scans.remediate_code_scan_finding("f1", scan_id="s1", enterprise_org=eo)
            code_scans.unlink_finding_session("s1", "f1", enterprise_org=eo)
            code_scans.switch_code_scan_profile("s1", "p1", enterprise_org=eo)
            code_scans.recover_code_scan("s1", enterprise_org=eo)
            code_scans.scan_new_commits("s1", enterprise_org=eo)
        # consumption + acu-limits (14)
        consumption.list_consumption_cycles()
        consumption.get_daily_consumption_breakdown()
        consumption.get_org_daily_consumption("ORG1")
        consumption.get_service_user_consumption("su1")
        consumption.list_sessions_daily_consumption("t2", "t1")
        consumption.get_session_consumption("s1")
        consumption.get_user_daily_consumption("u1")
        consumption.get_org_scoped_daily_consumption()
        consumption.get_org_service_user_consumption("su1")
        consumption.get_org_session_consumption("s1")
        consumption.get_org_user_daily_consumption("u1")
        consumption.get_acu_limits()
        consumption.set_org_acu_limit("ORG1", 100)
        consumption.delete_org_acu_limit("ORG1")
        # devin_connect (4)
        devin_connect.list_gateways()
        devin_connect.replace_gateway_destinations("g1", [])
        devin_connect.add_gateway_destinations("g1", [])
        devin_connect.remove_gateway_destinations("g1", [])
        # guardrail_violations (2)
        guardrail_violations.list_guardrail_violations()
        guardrail_violations.list_org_guardrail_violations()
        # hypervisors (1)
        hypervisors.list_hypervisors()
        # idp_groups (13)
        idp_groups.list_account_idp_groups()
        idp_groups.register_account_idp_groups(["g1"])
        idp_groups.delete_account_idp_group("g1")
        for os_flag in (False, True):
            idp_groups.list_idp_groups(org_scoped=os_flag)
            idp_groups.get_idp_group("g1", org_scoped=os_flag)
            idp_groups.assign_idp_group("g1", "r1", org_scoped=os_flag)
            idp_groups.update_idp_group("g1", "r1", org_scoped=os_flag)
            idp_groups.delete_idp_group("g1", org_scoped=os_flag)
        # ip_access_list (4)
        ip_access_list.get_ip_access_list()
        ip_access_list.replace_ip_access_list(["1.1.1.1/32"])
        ip_access_list.add_ip_access_list(["1.1.1.1/32"])
        ip_access_list.clear_ip_access_list()
        # knowledge (12)
        knowledge.list_knowledge_folders()
        knowledge.list_knowledge()
        knowledge.create_knowledge(name="n", body="b", trigger="t")
        knowledge.get_knowledge("n1")
        knowledge.update_knowledge("n1", name="n", body="b", trigger="t")
        knowledge.delete_knowledge("n1")
        knowledge.list_enterprise_knowledge_folders()
        knowledge.list_enterprise_knowledge()
        knowledge.create_enterprise_knowledge("n", "b", "t")
        knowledge.get_enterprise_knowledge("n1")
        knowledge.update_enterprise_knowledge("n1", "n", "b", "t")
        knowledge.delete_enterprise_knowledge("n1")
        # managed_plugins (12)
        for ent in (False, True):
            managed_plugins.list_bundles(enterprise=ent)
            managed_plugins.list_bundle_skills("b1", enterprise=ent)
            managed_plugins.get_bundle_skill("b1", "sk1", enterprise=ent)
            managed_plugins.put_bundle_skill("b1", "sk1", "cnt", enterprise=ent)
            managed_plugins.delete_bundle_skill("b1", "sk1", enterprise=ent)
            managed_plugins.upload_plugin([], enterprise=ent)
        # members / self / users / billing-orgs (16)
        members.get_self()
        members.list_users()
        members.list_idp_users()
        members.invite_users(["a@b.com"], "r1")
        members.get_user("u1")
        members.update_user("u1", "r1")
        members.delete_user("u1")
        members.set_users_billing_orgs([])
        members.list_org_users(beta=False)
        members.list_org_idp_users(beta=False)
        members.assign_org_user("u1", "r1")
        members.update_org_user("u1", "r1")
        members.delete_org_user("u1")
        members.list_org_users(beta=True)
        members.list_org_idp_users(beta=True)
        members.get_org_user_beta("u1")
        # metrics (18)
        for ent in (False, True):
            metrics.get_active_users("t1", "t2", enterprise=ent)
            metrics.get_dau("t1", "t2", enterprise=ent)
            metrics.get_wau("t1", "t2", enterprise=ent)
            metrics.get_mau("t1", "t2", enterprise=ent)
            metrics.get_pr_metrics("t1", "t2", enterprise=ent)
            metrics.get_search_metrics("t1", "t2", enterprise=ent)
            metrics.get_session_metrics("t1", "t2", enterprise=ent)
            metrics.get_usage_metrics(enterprise=ent)
        metrics.get_sessions_by_category("t1", "t2")
        metrics.get_usage_metrics(enterprise_org=True)
        # oncall (6)
        oncall.list_responders()
        oncall.create_responder("n", [], "inc")
        oncall.get_responder("r1")
        oncall.update_responder("r1", name="n2")
        oncall.delete_responder("r1")
        oncall.get_oncall_schemas()
        # org_groups (2)
        org_groups.get_org_group_limits()
        org_groups.update_org_group_limits([])
        # organization_settings (2)
        organization_settings.get_default_platform()
        organization_settings.set_default_platform("linux")
        # organizations (5)
        organizations.list_organizations()
        organizations.create_organization("Org")
        organizations.get_organization("ORG1")
        organizations.update_organization("ORG1", name="Org2")
        organizations.delete_organization("ORG1")
        # playbooks (10)
        playbooks.list_playbooks()
        playbooks.create_playbook("t", "b")
        playbooks.get_playbook("p1")
        playbooks.update_playbook("p1", "t", "b")
        playbooks.delete_playbook("p1")
        playbooks.list_enterprise_playbooks()
        playbooks.create_enterprise_playbook("t", "b")
        playbooks.get_enterprise_playbook("p1")
        playbooks.update_enterprise_playbook("p1", "t", "b")
        playbooks.delete_enterprise_playbook("p1")
        # pr_reviews (4)
        pr_reviews.trigger_pr_review("u")
        pr_reviews.get_pr_review_status("u")
        pr_reviews.trigger_enterprise_pr_review("u")
        pr_reviews.get_enterprise_pr_review_status("u")
        # queue (1)
        queue.get_queue_status()
        # repositories + git (16)
        repositories.list_repositories()
        repositories.index_repositories_bulk(["o/r"])
        repositories.remove_from_indexing_bulk(["o/r"])
        repositories.list_indexed_repositories()
        repositories.index_repository("o/r")
        repositories.remove_from_indexing("o/r")
        repositories.get_indexing_status("o/r")
        repositories.remove_branch_from_indexing("o/r", "main")
        repositories.list_git_connections()
        repositories.list_git_connection_repositories("c1")
        repositories.list_git_permissions()
        repositories.create_git_permission([])
        repositories.replace_git_permissions([])
        repositories.clear_git_permissions()
        repositories.update_git_permission("gp1", read_only=True)
        repositories.delete_git_permission(git_permission_id="gp1")
        # review_settings (9)
        review_settings.list_default_reviewer_triggers()
        review_settings.update_default_reviewer_triggers()
        review_settings.list_trigger_scopes()
        review_settings.list_repo_billing_rules()
        review_settings.set_repo_billing_rule("o/r", "org")
        review_settings.delete_repo_billing_rule("r1")
        review_settings.list_repo_billing_rules(org_id="ORG1")
        review_settings.set_repo_billing_rule("o/r", "org", org_id="ORG1")
        review_settings.delete_repo_billing_rule("r1", org_id="ORG1")
        # roles (2)
        roles.list_roles()
        roles.get_role("r1")
        # schedules (5)
        schedules.list_schedules()
        schedules.create_schedule("p", "0 0 * * *")
        schedules.get_schedule("s1")
        schedules.update_schedule("s1", name="n")
        schedules.delete_schedule("s1")
        # secrets (3)
        secrets.list_secrets()
        secrets.create_secret("k", "v")
        secrets.delete_secret("s1")
        # security_profiles (14)
        for ent in (False, True):
            security_profiles.get_security_profile_settings(enterprise=ent)
            security_profiles.update_security_profile_settings(default="d", enterprise=ent)
            security_profiles.list_security_profiles(enterprise=ent)
            security_profiles.create_security_profile("n", enterprise=ent)
            security_profiles.get_security_profile("p1", enterprise=ent)
            security_profiles.update_security_profile("p1", name="n", enterprise=ent)
            security_profiles.delete_security_profile("p1", enterprise=ent)
        # service_users + api_keys (13)
        service_users.list_service_users()
        service_users.get_service_user("su1")
        service_users.assign_service_user("su1", "r1")
        service_users.update_service_user("su1", role_id="r1")
        service_users.delete_service_user("su1")
        service_users.list_org_service_users()
        service_users.assign_org_service_user("su1", "r1")
        service_users.update_org_service_user("su1", role_id="r1")
        service_users.delete_org_service_user("su1")
        service_users.list_service_user_api_keys("su1")
        service_users.create_service_user_api_key("su1", "k1")
        service_users.rotate_service_user_api_key("su1", "k1")
        service_users.revoke_service_user_api_key("su1", "k1")
        # sessions (27)
        sessions.create_session("p")
        sessions.list_sessions()
        sessions.list_sessions_with_insights()
        sessions.get_session("d1")
        sessions.terminate_session("d1")
        sessions.archive_session("d1")
        sessions.get_session_attachments("d1")
        sessions.get_session_insights("d1")
        sessions.generate_session_insights("d1")
        sessions.get_session_messages("d1")
        sessions.send_message("d1", "m")
        sessions.sleep_session("d1")
        sessions.get_session_tags("d1")
        sessions.update_session_tags("d1", ["t"])
        sessions.append_session_tags("d1", ["t"])
        sessions.unarchive_session("d1")
        sessions.list_enterprise_sessions()
        sessions.list_enterprise_sessions_with_insights()
        sessions.get_enterprise_session("d1")
        sessions.get_enterprise_session_attachments("d1")
        sessions.get_enterprise_session_insights("d1")
        sessions.generate_enterprise_session_insights("d1")
        sessions.get_enterprise_session_messages("d1")
        sessions.send_enterprise_message("d1", "m")
        sessions.get_enterprise_session_tags("d1")
        sessions.update_enterprise_session_tags("d1", ["t"])
        sessions.append_enterprise_session_tags("d1", ["t"])
        # tags (8)
        tags.get_org_tags()
        tags.append_org_tags(["t"])
        tags.replace_org_tags(["t"])
        tags.clear_org_tags()
        tags.remove_org_tag("t")
        tags.get_default_tag()
        tags.set_default_tag("t")
        tags.clear_default_tag()
        # usage_policies (22)
        usage_policies.list_budgets()
        usage_policies.create_budget("b")
        usage_policies.update_budget("b1", name="b2")
        usage_policies.link_org_to_budget("b1")
        usage_policies.list_tiers("b1")
        usage_policies.create_tier("b1", "t", 10, "hard")
        usage_policies.get_tier("t1")
        usage_policies.update_tier("t1", name="t2")
        usage_policies.delete_tier("t1")
        usage_policies.list_tier_users("t1")
        usage_policies.assign_user_to_tier("t1", "u1")
        usage_policies.remove_user_from_tier("t1", "u1")
        usage_policies.list_idp_group_tier_mappings("b1")
        usage_policies.get_idp_group_tier_mapping("b1", "g1")
        usage_policies.map_idp_group_to_tier("b1", "g1", "t1")
        usage_policies.unmap_idp_group_from_tier("b1", "g1")
        usage_policies.get_user_usage_policy("b1", "u1")
        usage_policies.set_user_usage_override("b1", "u1", cycle_acu_limit=50)
        usage_policies.list_limit_requests("b1")
        usage_policies.get_limit_request("req1")
        usage_policies.approve_limit_request("req1")
        usage_policies.deny_limit_request("req1")

    matched, unmatched = _match_recorded(recorded, _compile_matchers(V3_OPS))
    assert not unmatched, f"Unmatched requests: {unmatched}"
    assert set(V3_OPS) == matched


def test_all_22_v1_operations(tmp_path, monkeypatch):
    monkeypatch.setenv("DEVIN_CONFIG_FILE", str(tmp_path / "cfg_v1.json"))
    config.set_config_file(tmp_path / "cfg_v1.json")
    monkeypatch.setenv("DEVIN_API_VERSION", "v1")
    config.runtime.api_version = "v1"
    config.runtime.base_url = "https://api.devin.ai/v1"
    config.runtime.api_token = "apk_test"

    sample_file = tmp_path / "sample.txt"
    sample_file.write_text("hello")
    recorded = []

    with respx.mock(assert_all_called=False) as mock:
        mock.route().mock(
            side_effect=lambda req: (
                recorded.append((req.method, req.url.path))
                or Response(200, json={"items": []})
            )
        )
        attachments.upload_file(str(sample_file))
        attachments.download_attachment("u1", "f.txt")
        consumption.get_enterprise_consumption()
        knowledge.list_knowledge()
        knowledge.create_knowledge("n", "b", "t")
        knowledge.update_knowledge("k1", name="n2")
        knowledge.delete_knowledge("k1")
        playbooks.list_playbooks()
        playbooks.create_playbook("t", "b")
        playbooks.get_playbook("p1")
        playbooks.update_playbook("p1", title="t2")
        playbooks.delete_playbook("p1")
        secrets.list_secrets()
        secrets.create_secret("k", "v")
        secrets.delete_secret("s1")
        sessions.list_sessions()
        sessions.create_session("p")
        sessions.get_session("s1")
        sessions.get_session_attachments("s1")
        sessions.send_message("s1", "hi")
        sessions.update_session_tags("s1", ["t"])
        sessions.terminate_session("s1")

    matched, unmatched = _match_recorded(recorded, _compile_matchers(V1_OPS))
    assert not unmatched, f"Unmatched v1 requests: {unmatched}"
    assert set(V1_OPS) == matched


def test_cli_subapps_and_json_flag_isolation():
    groups = [
        "sessions", "knowledge", "playbooks", "secrets", "schedules",
        "repos", "pr-reviews", "tags", "blueprints", "automations",
        "oncall", "metrics", "consumption", "plugins", "security-profiles",
        "review-settings", "ai-gateway", "org-settings", "enterprise",
        "enterprise roles", "enterprise users", "enterprise idp-groups",
        "enterprise org-groups", "enterprise hypervisors",
        "enterprise usage-policies", "enterprise devin-connect",
        "enterprise review-billing", "enterprise orgs",
    ]
    for grp in groups:
        res = runner.invoke(app, [*grp.split(), "--help"])
        assert res.exit_code == 0, f"{grp} --help failed: {res.stdout}"

    with respx.mock() as mock:
        mock.get("https://api.devin.ai/v3/organizations/org_t/automations").mock(
            return_value=Response(200, json={"items": [{"id": "auto_1"}]})
        )
        mock.get("https://api.devin.ai/v3/organizations/org_t/oncall/responders").mock(
            return_value=Response(200, json={"items": [{"id": "resp_1"}]})
        )
        mock.get("https://api.devin.ai/v3/organizations/org_t/metrics/dau").mock(
            return_value=Response(200, json={"series": []})
        )
        mock.get("https://api.devin.ai/v3/enterprise/consumption/cycles").mock(
            return_value=Response(200, json={"cycles": []})
        )
        mock.get("https://api.devin.ai/v3beta1/organizations/org_t/managed-plugins/bundles").mock(
            return_value=Response(200, json={"items": []})
        )
        mock.get("https://api.devin.ai/v3beta1/organizations/org_t/security-profiles").mock(
            return_value=Response(200, json={"items": []})
        )
        mock.get("https://api.devin.ai/v3beta1/organizations/org_t/review-settings/default-reviewer/triggers").mock(
            return_value=Response(200, json={"items": []})
        )
        mock.get("https://api.devin.ai/v3beta1/organizations/org_t/default-platform").mock(
            return_value=Response(200, json={"platform": "linux"})
        )
        mock.get("https://api.devin.ai/v3/enterprise/usage-policies/budgets").mock(
            return_value=Response(200, json={"items": []})
        )
        mock.get("https://api.devin.ai/v3beta1/enterprise/devin-connect/gateways").mock(
            return_value=Response(200, json={"items": []})
        )
        mock.get("https://api.devin.ai/v3/enterprise/organizations").mock(
            return_value=Response(200, json={"items": []})
        )

        cmds = [
            ["--token", "cog_t", "--org", "org_t", "--json", "automations", "list"],
            ["--token", "cog_t", "--org", "org_t", "--json", "oncall", "list"],
            ["--token", "cog_t", "--org", "org_t", "--json", "metrics", "dau", "--time-after", "2026-01-01", "--time-before", "2026-01-02"],
            ["--token", "cog_t", "--org", "org_t", "--json", "consumption", "cycles"],
            ["--token", "cog_t", "--org", "org_t", "--json", "plugins", "bundles"],
            ["--token", "cog_t", "--org", "org_t", "--json", "security-profiles", "list"],
            ["--token", "cog_t", "--org", "org_t", "--json", "review-settings", "triggers"],
            ["--token", "cog_t", "--org", "org_t", "--json", "org-settings", "get-default-platform"],
            ["--token", "cog_t", "--org", "org_t", "--json", "enterprise", "usage-policies", "budgets"],
            ["--token", "cog_t", "--org", "org_t", "--json", "enterprise", "devin-connect", "gateways"],
            ["--token", "cog_t", "--org", "org_t", "--json", "enterprise", "orgs", "list"],
        ]
        for args in cmds:
            r = runner.invoke(app, args)
            assert r.exit_code == 0, f"{args} failed: {r.stdout}"
            json.loads(r.stdout)
