import json
import pytest
import respx
from httpx import Response
from typer.testing import CliRunner

from devin_cli.api import (
    ai_gateway,
    audit_logs,
    automations,
    blueprints,
    code_scans,
    consumption,
    devin_connect,
    guardrail_violations,
    hypervisors,
    idp_groups,
    managed_plugins,
    members,
    metrics,
    oncall,
    org_groups,
    organization_settings,
    organizations,
    pr_reviews,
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
from devin_cli.api.v1 import attachments as v1_attachments
from devin_cli.api.v1 import consumption as v1_consumption
from devin_cli.api.v1 import secrets as v1_secrets
from devin_cli.api.v1 import sessions as v1_sessions
from devin_cli.cli import app
from devin_cli.config import config

runner = CliRunner()


@pytest.fixture(autouse=True)
def setup_v3_config(tmp_path, monkeypatch):
    monkeypatch.setenv("DEVIN_CONFIG_FILE", str(tmp_path / "cfg.json"))
    config.set_config_file(tmp_path / "cfg.json")
    config.runtime.api_version = "v3"
    config.runtime.base_url = "https://api.devin.ai/v3"
    config.runtime.api_token = "cog_test_token"
    config.runtime.org_id = "org_test"
    yield


@respx.mock
def test_client_self_and_ai_gateway_routing():
    r_self = respx.get("https://api.devin.ai/v3/self").mock(return_value=Response(200, json={"id": "su_1"}))
    r_models = respx.get("https://api.devin.ai/v3beta1/ai-gateway/models").mock(
        return_value=Response(200, json={"models": []})
    )
    r_metrics = respx.get("https://api.devin.ai/v3beta1/ai-gateway/metrics").mock(
        return_value=Response(200, json={"data": []})
    )

    assert members.get_self()["id"] == "su_1"
    assert ai_gateway.list_ai_gateway_models()["models"] == []
    assert ai_gateway.query_ai_gateway_metrics("requests", "2026-01-01", "2026-01-02")["data"] == []
    assert r_self.called and r_models.called and r_metrics.called


@respx.mock
def test_fixed_v3_modules_paths_and_payloads():
    r_sleep = respx.post("https://api.devin.ai/v3/organizations/org_test/sessions/dev_1/sleep").mock(
        return_value=Response(200, json={"status": "sleeping"})
    )
    r_unarchive = respx.post("https://api.devin.ai/v3/organizations/org_test/sessions/dev_1/unarchive").mock(
        return_value=Response(200, json={"status": "unarchived"})
    )
    r_ent_sess = respx.get("https://api.devin.ai/v3/enterprise/sessions").mock(
        return_value=Response(200, json={"items": []})
    )
    r_sec = respx.post("https://api.devin.ai/v3/organizations/org_test/secrets").mock(
        return_value=Response(200, json={"secret_id": "sec_1"})
    )
    r_sch_patch = respx.patch("https://api.devin.ai/v3/organizations/org_test/schedules/sch_1").mock(
        return_value=Response(200, json={"id": "sch_1"})
    )
    r_pr = respx.get("https://api.devin.ai/v3/organizations/org_test/pr-reviews").mock(
        return_value=Response(200, json={"status": "ok"})
    )
    r_audit = respx.get("https://api.devin.ai/v3/enterprise/organizations/org_test/audit-logs").mock(
        return_value=Response(200, json={"items": []})
    )
    r_guard = respx.get("https://api.devin.ai/v3beta1/enterprise/organizations/org_test/guardrail-violations").mock(
        return_value=Response(200, json={"items": []})
    )
    r_acu = respx.get("https://api.devin.ai/v3/enterprise/consumption/acu-limits/devin").mock(
        return_value=Response(200, json={"items": []})
    )
    r_su = respx.get("https://api.devin.ai/v3/enterprise/members/service-users").mock(
        return_value=Response(200, json={"items": []})
    )
    r_su_key = respx.post("https://api.devin.ai/v3beta1/enterprise/service-users/su_1/api-keys").mock(
        return_value=Response(200, json={"key": "cog_new"})
    )
    r_tag_def = respx.put("https://api.devin.ai/v3/enterprise/organizations/org_test/tags/default").mock(
        return_value=Response(200, json={"tag": "prod"})
    )
    r_scan_rem = respx.post(
        "https://api.devin.ai/v3/organizations/org_test/code-scans/scan_1/findings/find_1/remediate"
    ).mock(return_value=Response(200, json={"session_id": "dev_2"}))
    r_bp_pin = respx.post("https://api.devin.ai/v3/organizations/org_test/snapshot-setup/builds/b_1/pin").mock(
        return_value=Response(200, json={"pinned": True})
    )
    r_git_perm = respx.post("https://api.devin.ai/v3/enterprise/organizations/org_test/git-providers/permissions").mock(
        return_value=Response(200, json={"permissions": []})
    )
    r_org_upd = respx.patch("https://api.devin.ai/v3/enterprise/organizations/org_test").mock(
        return_value=Response(200, json={"name": "Renamed"})
    )

    sessions.sleep_session("dev_1")
    sessions.unarchive_session("dev_1")
    sessions.list_enterprise_sessions()
    secrets.create_secret("MY_KEY", "secret_val")
    schedules.update_schedule("sch_1", enabled=False)
    pr_reviews.get_pr_review_status("https://github.com/o/r/pull/1")
    audit_logs.list_org_audit_logs()
    guardrail_violations.list_org_guardrail_violations()
    consumption.get_acu_limits()
    service_users.list_service_users()
    service_users.create_service_user_api_key("su_1", "ci-key")
    tags.set_default_tag("prod")
    code_scans.remediate_code_scan_finding("find_1", scan_id="scan_1")
    blueprints.pin_build("b_1")
    repositories.create_git_permission({"repo": "o/r", "read_only": True})
    organizations.update_organization("org_test", name="Renamed")

    assert all(
        r.called
        for r in [
            r_sleep,
            r_unarchive,
            r_ent_sess,
            r_sec,
            r_sch_patch,
            r_pr,
            r_audit,
            r_guard,
            r_acu,
            r_su,
            r_su_key,
            r_tag_def,
            r_scan_rem,
            r_bp_pin,
            r_git_perm,
            r_org_upd,
        ]
    )
    sec_body = json.loads(r_sec.calls.last.request.read())
    assert sec_body["key"] == "MY_KEY" and sec_body["type"] == "key-value"


@respx.mock
def test_new_v3_modules():
    routes = [
        respx.get("https://api.devin.ai/v3/organizations/org_test/automations").mock(
            return_value=Response(200, json={"items": []})
        ),
        respx.get("https://api.devin.ai/v3/organizations/org_test/oncall/responders").mock(
            return_value=Response(200, json={"items": []})
        ),
        respx.get("https://api.devin.ai/v3/organizations/org_test/metrics/dau").mock(
            return_value=Response(200, json={"items": []})
        ),
        respx.get("https://api.devin.ai/v3/enterprise/roles").mock(
            return_value=Response(200, json={"items": []})
        ),
        respx.get("https://api.devin.ai/v3/enterprise/members/idp-groups").mock(
            return_value=Response(200, json={"items": []})
        ),
        respx.get("https://api.devin.ai/v3/enterprise/org-group-limits").mock(
            return_value=Response(200, json={"groups": []})
        ),
        respx.get("https://api.devin.ai/v3/enterprise/hypervisors").mock(
            return_value=Response(200, json={"items": []})
        ),
        respx.get("https://api.devin.ai/v3/enterprise/usage-policies/budgets").mock(
            return_value=Response(200, json={"items": []})
        ),
        respx.get("https://api.devin.ai/v3beta1/organizations/org_test/managed-plugins/bundles").mock(
            return_value=Response(200, json={"items": []})
        ),
        respx.get("https://api.devin.ai/v3beta1/organizations/org_test/security-profiles").mock(
            return_value=Response(200, json={"items": []})
        ),
        respx.get("https://api.devin.ai/v3beta1/organizations/org_test/review-settings/default-reviewer/triggers").mock(
            return_value=Response(200, json={"items": []})
        ),
        respx.get("https://api.devin.ai/v3beta1/enterprise/devin-connect/gateways").mock(
            return_value=Response(200, json={"items": []})
        ),
        respx.get("https://api.devin.ai/v3beta1/organizations/org_test/default-platform").mock(
            return_value=Response(200, json={"platform": "linux"})
        ),
    ]

    automations.list_automations()
    oncall.list_responders()
    metrics.get_dau("2026-01-01", "2026-01-31", enterprise=False)
    roles.list_roles()
    idp_groups.list_idp_groups()
    org_groups.get_org_group_limits()
    hypervisors.list_hypervisors()
    usage_policies.list_budgets()
    managed_plugins.list_bundles()
    security_profiles.list_security_profiles()
    review_settings.list_default_reviewer_triggers()
    devin_connect.list_gateways()
    organization_settings.get_default_platform()

    assert all(r.called for r in routes)


@respx.mock
def test_v1_fixes_isolated(monkeypatch):
    monkeypatch.setenv("DEVIN_API_VERSION", "v1")
    config.runtime.api_version = "v1"
    config.runtime.base_url = "https://api.devin.ai/v1"
    config.runtime.api_token = "apk_test"

    r_att = respx.get("https://api.devin.ai/v1/attachments/uuid_1/report.pdf").mock(
        return_value=Response(200, content=b"%PDF", headers={"Content-Type": "application/pdf"})
    )
    r_sess_att = respx.get("https://api.devin.ai/v1/sessions/sess_1/attachments").mock(
        return_value=Response(200, json=[])
    )
    r_sec = respx.post("https://api.devin.ai/v1/secrets").mock(
        return_value=Response(200, json={"secret_id": "s1"})
    )
    r_cons = respx.get("https://api.devin.ai/v1/enterprise/consumption").mock(
        return_value=Response(200, json={"acu": 10})
    )

    assert v1_attachments.download_attachment("uuid_1", "report.pdf") == b"%PDF"
    assert v1_sessions.get_session_attachments("sess_1") == []
    v1_secrets.create_secret("API_KEY", "val", note="ci")
    assert v1_consumption.get_enterprise_consumption(start_date="2026-01-01")["acu"] == 10
    assert all(r.called for r in [r_att, r_sess_att, r_sec, r_cons])


@respx.mock
def test_new_cli_commands():
    respx.get("https://api.devin.ai/v3/enterprise/roles").mock(
        return_value=Response(200, json={"items": [{"id": "role_1", "name": "Admin"}]})
    )
    respx.get("https://api.devin.ai/v3/enterprise/hypervisors").mock(
        return_value=Response(200, json={"items": [{"id": "hv_1"}]})
    )
    respx.get("https://api.devin.ai/v3beta1/ai-gateway/models").mock(
        return_value=Response(200, json={"models": [{"id": "claude"}]})
    )

    res1 = runner.invoke(app, ["--token", "cog_x", "--org", "org_test", "--json", "enterprise", "roles", "list"])
    assert res1.exit_code == 0
    assert json.loads(res1.stdout)["items"][0]["id"] == "role_1"

    res2 = runner.invoke(app, ["--token", "cog_x", "--org", "org_test", "--json", "enterprise", "hypervisors", "list"])
    assert res2.exit_code == 0
    assert json.loads(res2.stdout)["items"][0]["id"] == "hv_1"

    res3 = runner.invoke(app, ["--token", "cog_x", "--org", "org_test", "--json", "ai-gateway", "models"])
    assert res3.exit_code == 0
    assert json.loads(res3.stdout)["models"][0]["id"] == "claude"


@respx.mock
def test_sequencing_fixes_short_flags_and_put_preservation(monkeypatch):
    monkeypatch.setattr("sys.argv", ["devin", "sessions", "create", "hello", "-t", "My Title", "--force"])
    r_sess = respx.post("https://api.devin.ai/v3/organizations/org_test/sessions").mock(
        return_value=Response(200, json={"session_id": "s1", "url": "https://app.devin.ai/s1"})
    )
    res = runner.invoke(app, ["--token", "cog_real_token", "--org", "org_test", "sessions", "create", "hello", "-t", "My Title", "--force"])
    assert res.exit_code == 0
    assert r_sess.called
    assert r_sess.calls.last.request.headers["authorization"] == "Bearer cog_real_token"
    assert json.loads(r_sess.calls.last.request.read())["title"] == "My Title"

    from devin_cli.api import knowledge, playbooks
    respx.get("https://api.devin.ai/v3/organizations/org_test/knowledge/notes/k1").mock(
        return_value=Response(200, json={
            "name": "Old", "body": "Body", "trigger": "trig",
            "pinned_repo": "o/r", "folder_id": "f1", "is_enabled": True,
        })
    )
    r_k_put = respx.put("https://api.devin.ai/v3/organizations/org_test/knowledge/notes/k1").mock(
        return_value=Response(200, json={"id": "k1"})
    )
    knowledge.update_knowledge("k1", name="New")
    k_body = json.loads(r_k_put.calls.last.request.read())
    assert k_body["pinned_repo"] == "o/r" and k_body["folder_id"] == "f1" and k_body["is_enabled"] is True

    respx.get("https://api.devin.ai/v3/organizations/org_test/playbooks/p1").mock(
        return_value=Response(200, json={
            "title": "PB", "body": "PB body", "macro": "!pb",
            "structured_output_schema": {"type": "object"},
        })
    )
    r_p_put = respx.put("https://api.devin.ai/v3/organizations/org_test/playbooks/p1").mock(
        return_value=Response(200, json={"id": "p1"})
    )
    playbooks.update_playbook("p1", title="PB2")
    p_body = json.loads(r_p_put.calls.last.request.read())
    assert p_body["macro"] == "!pb" and p_body["structured_output_schema"] == {"type": "object"}


@respx.mock
def test_custom_enterprise_domain_routing(tmp_path, monkeypatch):
    # Base URL without trailing /v3 (e.g. dedicated enterprise deployment domain)
    config.runtime.base_url = "https://api.cigna.devinenterprise.com"
    r_orgs = respx.get("https://api.cigna.devinenterprise.com/v3/enterprise/organizations").mock(
        return_value=Response(200, json={"items": []})
    )
    r_sess = respx.get("https://api.cigna.devinenterprise.com/v3/organizations/org_test/sessions").mock(
        return_value=Response(200, json={"items": []})
    )
    r_beta = respx.get("https://api.cigna.devinenterprise.com/v3beta1/enterprise/guardrail-violations").mock(
        return_value=Response(200, json={"items": []})
    )
    r_self = respx.get("https://api.cigna.devinenterprise.com/v3/self").mock(
        return_value=Response(200, json={"id": "su_ent"})
    )

    organizations.list_organizations()
    sessions.list_sessions()
    guardrail_violations.list_guardrail_violations()
    assert members.get_self()["id"] == "su_ent"
    assert all(r.called for r in [r_orgs, r_sess, r_beta, r_self])

    # Custom domain with /api/v3 prefix
    config.runtime.base_url = "https://devin.cignaenterprise.com/api/v3"
    r_api_prefix = respx.get("https://devin.cignaenterprise.com/api/v3/enterprise/roles").mock(
        return_value=Response(200, json={"items": []})
    )
    r_api_beta = respx.get("https://devin.cignaenterprise.com/api/v3beta1/ai-gateway/models").mock(
        return_value=Response(200, json={"models": []})
    )
    roles.list_roles()
    ai_gateway.list_ai_gateway_models()
    assert r_api_prefix.called and r_api_beta.called

    # configure normalizes custom enterprise domain cleanly
    custom_cfg = tmp_path / "ent_cfg.json"
    monkeypatch.setenv("DEVIN_CONFIG_FILE", str(custom_cfg))
    res = runner.invoke(app, [
        "configure",
        "--token", "cog_ent_123",
        "--base-url", "https://api.cigna.devinenterprise.com",
        "--api-version", "v3",
        "--yes",
    ])
    assert res.exit_code == 0
    saved = json.loads(custom_cfg.read_text())
    assert saved["profiles"]["default"]["base_url"] == "https://api.cigna.devinenterprise.com/v3"


@respx.mock
def test_v3_status_detail_problemdetail_and_attachment_encoding():
    from devin_cli.api import attachments
    from devin_cli.api.client import APIError

    # v3 session status + status_detail handling in get & wait
    respx.get("https://api.devin.ai/v3/organizations/org_test/sessions/dev_v3").mock(
        side_effect=[
            Response(200, json={"session_id": "dev_v3", "status": "running", "status_detail": "working"}),
            Response(200, json={"session_id": "dev_v3", "status": "exit", "status_detail": "finished"}),
            Response(200, json={"session_id": "dev_v3", "status": "suspended", "status_detail": "finished"}),
        ]
    )
    res_wait = runner.invoke(app, ["--token", "cog_t", "--org", "org_test", "sessions", "wait", "dev_v3", "--interval", "0"])
    assert res_wait.exit_code == 0
    assert "completed successfully" in res_wait.stdout

    res_get = runner.invoke(app, ["--token", "cog_t", "--org", "org_test", "sessions", "get", "dev_v3"])
    assert res_get.exit_code == 0
    assert '"terminal_state": "completed"' in res_get.stdout

    # RFC 9457 ProblemDetail formatting
    respx.get("https://api.devin.ai/v3/enterprise/roles/missing").mock(
        return_value=Response(
            409,
            json={"title": "Conflict", "detail": "Role is in use", "error_code": "role_in_use", "status": 409},
        )
    )
    try:
        roles.get_role("missing")
        assert False, "Expected APIError"
    except APIError as err:
        assert "Role is in use" in str(err) and "role_in_use" in str(err)

    # Attachment filename URL-encoding
    r_att = respx.get("https://api.devin.ai/v3/organizations/org_test/attachments/uuid1/my%20report%20%231.pdf").mock(
        return_value=Response(200, content=b"pdf", headers={"Content-Type": "application/pdf"})
    )
    assert attachments.download_attachment("uuid1", "my report #1.pdf") == b"pdf"
    assert r_att.called
