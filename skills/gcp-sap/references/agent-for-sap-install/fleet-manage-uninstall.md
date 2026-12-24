---
source: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/install-manage-on-vm-fleet
---

# Manage and uninstall Google Cloud's Agent for SAP on a VM fleet

Change how a VM Extension Manager policy configures the agent or which VMs it targets, include or exclude zones in a global policy, and uninstall the agent by deleting the policy (Google Cloud's Agent for SAP 3.17 (latest) documentation).

## Signature / Usage

### Update a policy

Caution: a gcloud CLI update replaces the full policy definition. Include `--extensions=google-cloud-sap-extension` and every existing policy flag, such as `--config-from-file`, `--inclusion-labels`, `--priority` and `--description`. Optional fields you omit revert to their default values instead of keeping the values of the existing policy; if you omit `--inclusion-labels`, the updated policy removes the label selectors and applies to all VMs in the target scope. For a global policy, also pass the rollout plan (`--rollout-predefined-plan` or `--rollout-custom-plan`) on every update; see Notes.

VM Extension Manager rolls out the changes to all applicable VMs, typically within one minute. If you modify inclusion labels, the agent might be installed on new VMs or uninstalled from existing VMs, depending on whether they match the updated labels.

| Scope | Command |
|-------|---------|
| Project | `gcloud compute global-vm-extension-policies update` or `gcloud compute zone-vm-extension-policies update`, with `--extensions=google-cloud-sap-extension`, `--config-from-file=google-cloud-sap-extension="CONFIG_FILE_PATH"` and the existing policy flags; global policies also take `--rollout-predefined-plan=ROLLOUT_PLAN` or `--rollout-custom-plan` |
| Organization or folder (Preview) | `gcloud preview compute global-vm-extension-policies update` or `gcloud preview compute zone-vm-extension-policies update`, with `--organization` or `--folder`, `--zone` for zonal policies, and the flags above |

In the Console (project scope), open the policy under the Global policies or Zonal policies tab, click Edit, change the configuration file content of "Google Cloud's Extension for SAP", and save.

### Include or exclude zones in a global policy

Organization-scoped and folder-scoped commands are Preview.

- Include zones added after rollout: restart the rollout by running `gcloud compute global-vm-extension-policies update` (project scope) or `gcloud preview compute global-vm-extension-policies update` (organization and folder scopes) with `--rollout-retry-uuid` and a UUID, keeping all existing policy fields unchanged.
- Exclude zones: pass `--rollout-custom-plan` (instead of `--rollout-predefined-plan`) with a plan that lists only the target zones when you create the global policy, and include the same flag on later updates. An update rollout does not remove existing replicated zonal policies or uninstall the agent from omitted zones; to exclude zones where a policy has already rolled out, delete the global policy and recreate it with the custom rollout plan.

### Uninstall the agent from the fleet

Delete the policy that manages the agent.

Caution: this uninstalls the agent from the VMs managed by the policy, and the agent is required for SAP support of SAP systems on Google Cloud (see `install-agent.md`). Before you delete, check the policy name, its scope and the VMs it covers. VM Extension Manager removes the agent from all accessible VMs within one minute of the deletion; it skips a VM that is inaccessible (guest agent removed or VM deleted) and removes the agent when that VM becomes available again.

Snippet taken from https://docs.cloud.google.com/compute/docs/vm-extensions/manage-vm-extensions (project-scoped global policy):

Adapted (not in the official docs): removed `--rollout-retry-uuid=RETRY_UUID`, which the source says to set only when retrying a delete of a policy in the `DELETING` state.

```bash
gcloud compute global-vm-extension-policies delete POLICY_NAME \
  --project=PROJECT_ID \
  --rollout-predefined-plan=ROLLOUT_PLAN
```

Snippet taken from https://docs.cloud.google.com/compute/docs/vm-extensions/manage-vm-extensions (project-scoped zonal policy):

```bash
gcloud compute zone-vm-extension-policies delete POLICY_NAME \
  --project=PROJECT_ID \
  --zone=ZONE
```

For organization-scoped or folder-scoped policies (Preview), use `gcloud preview compute global-vm-extension-policies delete` or `gcloud preview compute zone-vm-extension-policies delete` with `--organization` or `--folder`, plus `--zone` for zonal policies.

## Options / Props

| Placeholder | Description |
|-------------|-------------|
| `POLICY_NAME` | Name of the policy to modify or delete. |
| `PROJECT_ID` / `ZONE` | Project of the policy / zone of a zonal policy. |
| `CONFIG_FILE_PATH` | Local path of the JSON file with the agent configuration. |
| `ROLLOUT_PLAN` | `slow_rollout` or `fast_rollout` (global policy update and delete). |
| `UUID` | Universally unique identifier for `--rollout-retry-uuid` when restarting a rollout. |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/install-manage-on-vm-fleet (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/compute/docs/vm-extensions/manage-vm-extensions (delete commands, rollout timing, label changes, reverted optional fields; retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the VM Extension Manager delete example includes `--rollout-retry-uuid=RETRY_UUID`; its own text says "Setting this field when the policy is not in the `DELETING` state causes an error", so the line is removed.
- Rollout plan of a global policy update: the official pages differ when no plan flag is passed. The VM Extension Manager guide says "If you don't specify a rollout plan flag, VM Extension Manager uses slow_rollout", while the gcloud reference (https://docs.cloud.google.com/sdk/gcloud/reference/compute/global-vm-extension-policies/update, retrieved 2026-12-24) says exactly one of `--rollout-predefined-plan` or `--rollout-custom-plan` must be specified. Passing one explicitly satisfies both.
- Deleting a policy: if another active, lower-priority policy at any hierarchy level still applies to a VM and declares `google-cloud-sap-extension`, the agent remains installed on that VM.
- Don't include plaintext passwords in the configuration (see the security note in `fleet-install-policies.md`).
- These commands change or remove the agent on many production VMs. Test an update with a narrow selector first. Deleting a policy removes the agent installation (not SAP data).
- VM Extension Manager and `gcloud compute` commands belong to the gcp-compute skill.

## Related

- [fleet-install-policies.md](./fleet-install-policies.md)
- [install-agent.md](./install-agent.md)
- [agent-configuration-parameters.md](./agent-configuration-parameters.md)
