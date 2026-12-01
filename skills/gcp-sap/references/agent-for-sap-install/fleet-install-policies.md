---
source: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/install-manage-on-vm-fleet
---

# Install Google Cloud's Agent for SAP on a VM fleet with VM Extension Manager

Install and configure version 3.16 (latest) of Google Cloud's Agent for SAP on all VMs in a project (global rollout) or in one zone (zonal rollout), optionally limited by labels, with a VM Extension Manager policy. A policy can also apply a custom agent configuration to every VM it manages. To install on a single instance with a package manager see the Compute Engine instance guide.

## Signature / Usage

Order: complete the prerequisites in "Prerequisites" under Options / Props below (OS, VM Extension Manager setup and IAM roles, agent roles on the VM service account, API access scopes and Private Google Access) before you create a policy.

Caution (from the source): if a policy is applied to VMs on which the agent already runs, the policy overrides the existing agent's version and configuration with the policy's. The existing configuration is written to a BAK file in `/etc/google-cloud-sap-agent/` on each VM.

### Global policy (all VMs in the project, or labeled VMs)

In the Console choose Create extension policy, scope Global rollout, extension "Google Cloud's extension for SAP" (leave Version as is for the latest agent), the configuration file content, a rollout plan (Slow rollout recommended, or Fast rollout), and optional target labels. With gcloud (square brackets mark optional flags in the source; the first form is shown as the source writes it, including its `<var>` markup around `DESCRIPTION`):

```text
gcloud compute global-vm-extension-policies create POLICY_NAME \
    --project=PROJECT_ID \
    --extensions=google-cloud-sap-extension  \
    --rollout-predefined-plan=ROLLOUT_PLAN_OPTION \
    [--description="<var>DESCRIPTION</var>" \]
    [--inclusion-labels=KEY1=VALUE1,KEY2=VALUE2 \]
    [--config-from-file=google-cloud-sap-extension="CONFIG_FILE_PATH" \]
    [--priority=PRIORITY]
```

### Zonal policy (all VMs in a zone, or labeled VMs)

Console scope: Zonal rollout, then the Region and Zone; leave Version blank for the latest agent.

```text
gcloud compute zone-vm-extension-policies create POLICY_NAME \
   --zone=ZONE \
   --extensions=google-cloud-sap-extension \
   [--description="DESCRIPTION" \]
   [--config-from-file=google-cloud-sap-extension=CONFIG_FILE_PATH \]
   [--inclusion-labels=KEY_1=VALUE_1 \]
   [--inclusion-labels=KEY_2=VALUE_2,KEY_3=VALUE_3 \]
   [--priority=PRIORITY]
```

Example from the source: create `test-sap-agent-policy` in project `test-project`, installing the latest agent on all VMs in the zone `us-central1-f` with the configuration from `agent-config.json`:

```bash
gcloud compute zone-vm-extension-policies create test-sap-agent-policy  \
   --project=test-project \
   --zone=us-central1-f \
   --extensions=google-cloud-sap-extension \
   --config-from-file=google-cloud-sap-extension="/usr/agent-config.json"
```

## Options / Props

### Prerequisites

| Requirement | Detail |
|-------------|--------|
| OS | Linux or Windows version certified by SAP for your SAP application or database, and compatible with VM Extension Manager. |
| VM Extension Manager | Set up per the VM Extension Manager "Before you begin", with IAM roles to create, update, delete, list and describe VM extension policies. |
| Agent roles | Granted to the service account attached to the VM (not to your user account): `roles/compute.viewer` (collect metrics), (recommended) `roles/logging.logWriter` (send agent logs to Cloud Logging), `roles/monitoring.viewer`, `roles/workloadmanager.insightWriter`. |
| API access | Allow all access scopes to all Cloud APIs, or at least Cloud Platform: Enabled, Compute Engine: Read Only, Stackdriver Monitoring API: Read Only; a VM without an external IP address needs Private Google Access on its subnet. |

### Policy flags (`gcloud compute global-vm-extension-policies create` / `zone-vm-extension-policies create`)

| Flag | Description |
|------|-------------|
| `POLICY_NAME` | Unique policy name; the zonal command fails if a policy with that name already exists in the zone. |
| `--project` | Project in which the global policy is created. |
| `--zone` | Zone where the zonal policy applies. |
| `--extensions` | `google-cloud-sap-extension`. |
| `--rollout-predefined-plan` | Global policies: `slow_rollout` (recommended) or `fast_rollout`. Use either this or `--rollout-custom-plan`, not both. |
| `--rollout-custom-plan` | Custom rollout plan alternative. |
| `--description` | Optional description. |
| `--config-from-file` | `google-cloud-sap-extension` = local path of the JSON file with the agent configuration. Alternatively `--config=google-cloud-sap-extension="CONFIG"` for an inline string; use either `--config-from-file` or `--config`, not both. |
| `--inclusion-labels` | Comma-separated `KEY=VALUE` pairs; a VM must carry all labels of a selector. Repeating the flag targets VMs matching any selector (logical OR); omitting it targets all VMs in the project (global) or the zone (zonal). |
| `--priority` | Integer `0` to `65535`; lower numbers mean higher priority; default `1000`. |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/install-manage-on-vm-fleet (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Caution from the source: if a policy is applied to VMs on which the agent already runs, the policy overrides the existing agent's version and configuration with the policy's; the existing configuration is written to a BAK file in `/etc/google-cloud-sap-agent/` on each VM.
- Source inconsistency: the prose before the example says the VMs are in the zone `us-centrail-f`, while the command uses `us-central1-f`; the command is shown as written. The first global `--description` line carries `<var>DESCRIPTION</var>` markup that is not valid shell, so the synopsis is shown in a `text` fence.
- The flags exist in gcloud for the GA `compute` group (`global-vm-extension-policies`, `zone-vm-extension-policies`); the Compute Engine commands are covered by the gcp-compute skill.
- The Console path creates policies with the same fields; Console click paths are omitted beyond one sentence.
- Creating a policy installs or replaces the agent across many production VMs; start with a narrow label selector or a test zone, and prefer the Slow rollout plan (recommended by the source).
- Agent configuration parameters: see `agent-configuration-parameters.md` and `agent-hana-monitoring-parameters.md`. VM Extension Manager itself belongs to the gcp-compute skill.

## Related

- [fleet-manage-uninstall.md](./fleet-manage-uninstall.md)
- [install-agent.md](./install-agent.md)
- [agent-configuration-parameters.md](./agent-configuration-parameters.md)
