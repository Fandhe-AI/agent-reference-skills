---
source: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/install-manage-on-vm-fleet
---

# Install Google Cloud's Agent for SAP on a VM fleet with VM Extension Manager

Install and configure version 3.17 (latest) of Google Cloud's Agent for SAP across a fleet of Compute Engine VMs with a global or zonal VM extension policy, at the Google Cloud project level or at the organization and folder levels (Preview), optionally limited by labels. To install on a single instance with a package manager see the Compute Engine instance guide.

## Signature / Usage

Order: complete the prerequisites under Options / Props below in each target project before you create a policy.

Caution (from the source): if you apply a policy to VMs on which the agent is already running, the policy overrides the existing agent's version and configuration. The existing configuration is written to a BAK file in `/etc/google-cloud-sap-agent/` on each VM.

### Global policy (all zones)

Google Cloud project scope:

```bash
gcloud compute global-vm-extension-policies create POLICY_NAME \
    --project=PROJECT_ID \
    --extensions=google-cloud-sap-extension \
    --config-from-file=google-cloud-sap-extension="CONFIG_FILE_PATH" \
    --inclusion-labels=KEY_1=VALUE_1 \
    --rollout-predefined-plan=ROLLOUT_PLAN
```

Organization scope (Preview). For a folder, the source uses `--folder=folders/FOLDER_ID` instead of `--organization=organizations/ORGANIZATION_ID`:

```bash
gcloud preview compute global-vm-extension-policies create POLICY_NAME \
    --organization=organizations/ORGANIZATION_ID \
    --extensions=google-cloud-sap-extension \
    --config-from-file=google-cloud-sap-extension="CONFIG_FILE_PATH" \
    --inclusion-labels=KEY_1=VALUE_1 \
    --rollout-predefined-plan=ROLLOUT_PLAN
```

In the Console (project scope), create a policy with scope Global rollout, extension "Google Cloud's Extension for SAP", Version set to Latest version, an optional JSON configuration, Slow rollout (recommended) or Fast rollout, and optional target labels.

### Zonal policy (one zone)

Google Cloud project scope:

```bash
gcloud compute zone-vm-extension-policies create POLICY_NAME \
    --project=PROJECT_ID \
    --zone=ZONE \
    --extensions=google-cloud-sap-extension \
    --config-from-file=google-cloud-sap-extension="CONFIG_FILE_PATH" \
    --inclusion-labels=KEY_1=VALUE_1
```

Organization and folder scopes (Preview) use `gcloud preview compute zone-vm-extension-policies create` with `--organization=organizations/ORGANIZATION_ID` or `--folder=folders/FOLDER_ID` plus `--zone=ZONE`.

### Verify the installation

After you create a policy, verify that the rollout succeeds and that the `google-cloud-sap-extension` extension is active on your target VMs (https://docs.cloud.google.com/compute/docs/vm-extensions/view-vm-extension-details).

## Options / Props

### Prerequisites (each target project that hosts your SAP VMs)

| Requirement | Detail |
|-------------|--------|
| OS | Certified by SAP and supported by VM Extension Manager. |
| VM Extension Manager | Prerequisites of its "Before you begin" completed, with IAM permissions for your target hierarchy scope (organization, folder or project). |
| Agent roles | Granted to the service account attached to the VM (not to your user account): `roles/compute.viewer`, (recommended) `roles/logging.logWriter`, `roles/monitoring.viewer`, `roles/workloadmanager.insightWriter`. Include descendant projects targeted by organization-scoped or folder-scoped policies. |
| API access | Allow all access scopes to all Cloud APIs, or at least Cloud Platform: Enabled, Compute Engine: Read-only, Stackdriver Monitoring API: Read-only; a VM without an external IP address needs Private Google Access on its subnet. |
| Pricing | VM Extension Manager has no additional cost; running the agent might incur Cloud Monitoring and Cloud Logging charges. |

### Placeholders

| Placeholder | Description |
|-------------|-------------|
| `POLICY_NAME` | Name of the policy. |
| `PROJECT_ID` / `ORGANIZATION_ID` | Project or organization ID. |
| `ZONE` | Zone where a zonal policy applies, such as `us-central1-a`. |
| `CONFIG_FILE_PATH` | Local path of the agent's JSON configuration file on the machine that runs the gcloud CLI. Omit `--config-from-file` to use the default configuration. |
| `KEY_1=VALUE_1` | Comma-separated label pairs; a VM must match all labels of one `--inclusion-labels` flag (AND); repeat the flag to match any selector (OR). Without the flag the policy targets all VMs in the scope (and zone, for a zonal policy). |
| `ROLLOUT_PLAN` | Global policies: `slow_rollout` (recommended) or `fast_rollout`. |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/install-manage-on-vm-fleet (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Limitations: VM Extension Manager installs the latest available version of the agent and automatically updates it as new versions become available; it doesn't support version pinning for this agent. Organization-scoped and folder-scoped policies are supported only through the gcloud CLI and the Compute Engine REST API, not the Console.
- Security (from the source): don't put plaintext passwords (such as `hana_db_password`) or other sensitive values in policy configurations or inline `--config` arguments. VM Extension Manager stores configurations in plaintext on the policy resource, can log them unredacted and distributes them to every targeted VM; the agent writes the configuration file with world-readable (`0644`) permissions. Use `hana_db_password_secret_name` / `secret_name` (Secret Manager) or `hdbuserstore_key`. For organization-scoped or folder-scoped policies, the referenced secret must exist in each host VM's project and the VM service account must be able to access it.
- Organization-scoped and folder-scoped policies are Pre-GA (Preview) features, available "as is" with possibly limited support.
- Creating a policy installs or replaces the agent across many production VMs; start with a narrow label selector or a test zone, and prefer the Slow rollout plan.
- Since the previous retrieval (2026-11-30) the source page was reorganized around global and zonal policies at project, folder and organization scopes.
- Agent configuration parameters: see `agent-configuration-parameters.md` and `agent-hana-monitoring-parameters.md`. VM Extension Manager itself belongs to the gcp-compute skill.

## Related

- [fleet-manage-uninstall.md](./fleet-manage-uninstall.md)
- [install-agent.md](./install-agent.md)
- [agent-configuration-parameters.md](./agent-configuration-parameters.md)
