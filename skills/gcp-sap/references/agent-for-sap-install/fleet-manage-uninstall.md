---
source: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/install-manage-on-vm-fleet
---

# Manage and uninstall Google Cloud's Agent for SAP on a VM fleet

Change the configuration of agents installed by a VM Extension Manager policy, extend or restrict a global policy to zones, and uninstall the agent by deleting the policy (Google Cloud's Agent for SAP 3.16 (latest) documentation). When you update a policy, VM Extension Manager rolls the changes out to all applicable VMs, typically within one minute. If you modify inclusion labels, the agent might be installed on new VMs or uninstalled from VMs that no longer match.

## Signature / Usage

### Modify the agent configuration

Caution: `update` replaces the whole policy. Every optional flag you omit (`--config-from-file`, `--inclusion-labels`, `--priority`, `--description`) reverts to its default value, so always repeat the settings you want to keep. This applies to all `update` commands on this page, including the two below that restate only part of the flags.

When you update a policy with gcloud, the request acts as a complete replacement: optional fields you omit revert to their default values instead of keeping the existing values. Zonal policy (square brackets mark optional flags):

Adapted (not in the official docs): the source wraps `CONFIG_FILE_PATH` in backticks inside double quotes, which the shell runs as a command substitution; the backticks are removed.

```text
gcloud compute zone-vm-extension-policies update POLICY_NAME \
  --zone=ZONE \
  --extensions=google-cloud-sap-extension \
  --config-from-file=google-cloud-sap-extension="CONFIG_FILE_PATH" \
  [--inclusion-labels=KEY_1=VALUE_1 \]
  [--inclusion-labels=KEY_2=VALUE_2,KEY_3=VALUE_3 \]
  [--priority=PRIORITY_NUMBER \]
  [--description="DESCRIPTION"]
```

Global policy:

```text
gcloud compute global-vm-extension-policies update POLICY_NAME \
  --project=PROJECT_ID \
  --extensions=google-cloud-sap-extension \
  --rollout-predefined-plan=ROLLOUT_PLAN_OPTION \
  --config-from-file=google-cloud-sap-extension="CONFIG_FILE_PATH" \
  [--inclusion-labels=KEY_1=VALUE_1 \]
  [--inclusion-labels=KEY_2=VALUE_2,KEY_3=VALUE_3 \]
  [--priority=PRIORITY_NUMBER \]
  [--description="DESCRIPTION"]
```

### Include new zones in a global policy

VMs created in a new zone after a global policy was rolled out are not covered automatically; restart the rollout with `--rollout-retry-uuid` (any UUID). The source example omits `--inclusion-labels`, `--priority` and `--description`; add the ones your policy already uses, otherwise they revert to their defaults:

```bash
gcloud compute global-vm-extension-policies update POLICY_NAME \
    --project=PROJECT_ID \
    --extensions=google-cloud-sap-extension  \
    --rollout-predefined-plan=ROLLOUT_PLAN_OPTION \
    --config-from-file=google-cloud-sap-extension="CONFIG_FILE_PATH" \
    --rollout-retry-uuid=UUID
```

### Exclude zones from a global policy

Supply a custom rollout plan that lists the zones to apply the policy in. The source example omits `--config-from-file`, `--inclusion-labels`, `--priority` and `--description`; because `update` is a complete replacement, add the flags your policy already uses (as in the previous commands), otherwise they revert to their defaults:

```bash
gcloud compute global-vm-extension-policies update POLICY_NAME \
    --project=PROJECT_ID \
    --extensions=google-cloud-sap-extension  \
    --rollout-custom-plan=projects/PROJECT_ID/locations/global/rolloutPlans/NEW_CUSTOM_PLAN_NAME \
    --rollout-retry-uuid=UUID
```

### Uninstall the agent from the fleet

Delete the policy that manages the fleet. Zonal policy:

```bash
gcloud compute zone-vm-extension-policies delete POLICY_NAME \
  --project=PROJECT_ID \
  --zone=ZONE
```

Global policy:

```bash
gcloud compute global-vm-extension-policies delete POLICY_NAME \
  --project=PROJECT_ID \
  --rollout-predefined-plan=ROLLOUT_PLAN_OPTION
```

## Options / Props

| Placeholder | Description |
|-------------|-------------|
| `POLICY_NAME` | Name of the policy to modify or delete. |
| `ZONE` / `PROJECT_ID` | Zone where a zonal policy applies / project where the policy is located. |
| `CONFIG_FILE_PATH` | Local path of the JSON file with the agent configuration. `--config=google-cloud-sap-extension="CONFIG"` is an inline alternative; Google Cloud recommends `--config-from-file`; use only one of them. |
| `ROLLOUT_PLAN_OPTION` | `slow_rollout` (recommended) or `fast_rollout`; or use `--rollout-custom-plan`, but not both in one command. |
| `KEY_1=VALUE_1` | Label selector; a VM must have all labels of a selector; repeated `--inclusion-labels` flags match any selector (logical OR); omitting the flag targets all VMs in the zone or project. |
| `PRIORITY_NUMBER` | Integer `0` to `65535`. |
| `UUID` | Universally unique identifier of the retry request (see "Retry a rollout" in the VM Extension Manager global policy documentation). |
| `NEW_CUSTOM_PLAN_NAME` | Name of the custom rollout plan that lists the zones. |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/install-manage-on-vm-fleet (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Deleting a policy: another active, lower-priority policy that declares the agent keeps it installed on matching VMs. VM Extension Manager removes the agent from accessible VMs within one minute; a VM that is inaccessible (guest agent removed or VM deleted) is skipped and the agent is removed when the VM becomes available again.
- Source inconsistency: the zonal update example wraps the config path in literal backticks inside the double quotes (as in `"` + backtick + `CONFIG_FILE_PATH` + backtick + `"`), which the global example does not; the synopsis is copied as written and shown in a `text` fence because it uses `[...]` optional markers.
- These commands change or remove the agent on many production VMs. Because `update` is a complete replacement, restate the full configuration; test with a narrow selector first. Deleting a policy is destructive for the agent installation (not for SAP data).
- The Console also supports editing and deleting policies; Console steps are omitted. VM Extension Manager and `gcloud compute` commands belong to the gcp-compute skill.
- Corrected from the official docs: in the zonal policy example the source wraps `CONFIG_FILE_PATH` in backticks inside the double quotes of `--config-from-file`; the shell would run the path as a command (command substitution), so the backticks are removed, matching the global policy example.

## Related

- [fleet-install-policies.md](./fleet-install-policies.md)
- [install-agent.md](./install-agent.md)
- [agent-configuration-parameters.md](./agent-configuration-parameters.md)
