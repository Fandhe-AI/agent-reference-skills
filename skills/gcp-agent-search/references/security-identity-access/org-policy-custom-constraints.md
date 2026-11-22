---
source: https://docs.cloud.google.com/gemini/enterprise/docs/org-policy-custom-constraints
---

# Organization Policy custom constraints for Gemini Enterprise

Use Organization Policy Service custom constraints to restrict create and update operations on `discoveryengine.googleapis.com/DataStore`, `discoveryengine.googleapis.com/Engine` and `discoveryengine.googleapis.com/DataConnector` resources. A custom constraint is a YAML file with a CEL condition over supported resource fields; you then enforce it with an organization policy at organization, folder or project level.

## Signature / Usage

### Define a custom constraint

Adapted (not in the official docs): `resourceTypes` is written as a list (`- RESOURCE_NAME`), because `CustomConstraint.resourceTypes` is an array of strings in the Org Policy API (`orgpolicy` `v2` Discovery document); the source writes it as a scalar.

```yaml
name: organizations/ORGANIZATION_ID/customConstraints/CONSTRAINT_NAME
resourceTypes:
  - RESOURCE_NAME
methodTypes:
  - CREATE
  - UPDATE
condition: "CONDITION"
actionType: ACTION
displayName: DISPLAY_NAME
description: DESCRIPTION
```

Not in the official docs: for this trial, use a new constraint ID that no policy uses yet. Setting a constraint that already exists changes its definition at once for every policy that uses it, and the later `--update-mask=dryRunSpec` does not hold that back; updating an existing constraint is a separate change to plan on its own. Before you run `set-custom-constraint`, run the `list-custom-constraints` command below for `ORGANIZATION_ID` and check that no custom constraint with this ID exists in the organization; if one does, stop. Because `set-custom-constraint` creates or updates (gcloud CLI 593.0.0 help: "The custom constraint will be created if it does not exist, or updated if it already exists."), someone could register the same ID after that check, so for a new test constraint use the create-only `customConstraints.create` (`POST https://orgpolicy.googleapis.com/v2/organizations/ORGANIZATION_ID/customConstraints`; the `orgpolicy` `v2` Discovery document: "Returns a `google.rpc.Status` with `google.rpc.Code.ALREADY_EXISTS` if the constraint already exists on the given organization.") or run the steps in a test organization where no one else registers constraints, and stop if it reports that the constraint already exists.

Adapted (not in the official docs): the file path is read at the `CONSTRAINT_PATH` prompt with `IFS= read -r` and passed as `"${CONSTRAINT_PATH}"` (a relative path gets a leading `./`, so a name that starts with `-` is not read as an option), instead of the source's bare `CONSTRAINT_PATH`, so a path with spaces or shell characters stays one argument and is not run as shell syntax; nothing is run if the input ends first or the line is empty. When standard input is not a terminal, `{ [ -t 0 ] || { ! IFS= read -r EXTRA_LINE && [ -z "${EXTRA_LINE}" ]; }; }` after the last `read` stops the command if more input follows the values (a further line, or text without a final newline), which happens when a piped value contains a line break.

```bash
( unset CONSTRAINT_PATH EXTRA_LINE; printf '%s: ' CONSTRAINT_PATH >&2 && IFS= read -r CONSTRAINT_PATH && { [ -t 0 ] || { ! IFS= read -r EXTRA_LINE && [ -z "${EXTRA_LINE}" ]; }; } && [ -n "${CONSTRAINT_PATH}" ] &&
case "${CONSTRAINT_PATH}" in /*|./*) ;; *) CONSTRAINT_PATH="./${CONSTRAINT_PATH}" ;; esac &&
gcloud org-policies set-custom-constraint "${CONSTRAINT_PATH}" )
```

```bash
gcloud org-policies list-custom-constraints --organization=ORGANIZATION_ID
```

### Enforce it with an organization policy (dry run first)

Not in the official docs: these policy steps only create the policy for the new constraint ID chosen above, so no policy for it can exist yet; if a policy for `CONSTRAINT_NAME` already exists on `PROJECT_ID`, stop and don't use this example to update it, because `--update-mask=spec` overwrites its whole `spec` (the `gcloud org-policies set-policy` help: "Field mask used to specify the fields to be overwritten in the policy by the set."), which would drop its other rules; read its current rules first.

Adapted (not in the official docs): the first policy file carries only `dryRunSpec`, without the source's `spec` block. `gcloud org-policies set-policy` says "The policy will be created if it does not exist", and in the `orgpolicy` `v2` Discovery document only `policies.patch` takes `updateMask` (`policies.create` has no such parameter), so on the first run `--update-mask=dryRunSpec` would not keep the `spec` block from being enforced right away.

```yaml
name: projects/PROJECT_ID/policies/CONSTRAINT_NAME
dryRunSpec:
  rules:
  - enforce: true
```

Adapted (not in the official docs): the file path is read at the `POLICY_PATH` prompt with `IFS= read -r` and passed as `"${POLICY_PATH}"` (a relative path gets a leading `./`, so a name that starts with `-` is not read as an option), instead of the source's bare `POLICY_PATH`, so a path with spaces or shell characters stays one argument and is not run as shell syntax; nothing is run if the input ends first or the line is empty. When standard input is not a terminal, `{ [ -t 0 ] || { ! IFS= read -r EXTRA_LINE && [ -z "${EXTRA_LINE}" ]; }; }` after the last `read` stops the command if more input follows the values (a further line, or text without a final newline), which happens when a piped value contains a line break.

```bash
( unset POLICY_PATH EXTRA_LINE; printf '%s: ' POLICY_PATH >&2 && IFS= read -r POLICY_PATH && { [ -t 0 ] || { ! IFS= read -r EXTRA_LINE && [ -z "${EXTRA_LINE}" ]; }; } && [ -n "${POLICY_PATH}" ] &&
case "${POLICY_PATH}" in /*|./*) ;; *) POLICY_PATH="./${POLICY_PATH}" ;; esac &&
gcloud org-policies set-policy "${POLICY_PATH}" --update-mask=dryRunSpec )
```

Review the dry-run result before you set the live policy: in `PROJECT_ID`, try one operation that the constraint should allow and one that it should deny, and confirm that only the one that should be denied appears as a dry-run violation in the organization policy audit logs. The organization policy dry-run page says "violations of the policy are audit logged, but the violating actions aren't denied.", and for the **policy** audit log in the Logs Explorer it gives the query `protoPayload.metadata.dryRunResult = "DENIED" AND protoPayload.metadata.liveResult = "ALLOWED"`, the case in which the page's table says "Audit log in dry-run mode only" (live policy allows, dry-run policy denies); match that entry to your test operation (constraint name, resource, method and time) before you treat it as evidence. Not in the official docs: the operation that should be denied is not denied under the dry-run policy and actually creates the resource, so run the test in an isolated test project, or delete the created test resource and confirm that it is gone before you enforce. If the operation that should be denied is not logged, check the constraint's condition and resource types before you set the live policy.

Not in the official docs: right before you set the live policy, run `gcloud org-policies describe CONSTRAINT_NAME --project=PROJECT_ID` and confirm that `spec` and `dryRunSpec` are what you verified, and `gcloud org-policies describe-custom-constraint CONSTRAINT_NAME --organization=ORGANIZATION_ID` to confirm that `condition` and `actionType` are what you tested; if anything changed, stop and verify again, and agree with the other constraint administrators that no one edits the constraint until you enforce it, running the dry run again if it changes. Include the `etag` from that output in the policy file you pass to `set-policy` (`Policy.etag` in the `orgpolicy` `v2` Discovery document: "An opaque tag indicating the current state of the policy, used for concurrency control." and it "may be sent on update and delete requests to ensure the client has an up-to-date value before proceeding"); if the update is rejected for an etag mismatch, verify the dry run again before you retry.

After verifying the dry-run result, add the `spec` block (`spec:` with the same `rules: - enforce: true`) to the policy file and set the live policy (takes up to 15 minutes to take effect):

Adapted (not in the official docs): the file path is read at the `POLICY_PATH` prompt with `IFS= read -r` and passed as `"${POLICY_PATH}"` (a relative path gets a leading `./`, so a name that starts with `-` is not read as an option), instead of the source's bare `POLICY_PATH`, so a path with spaces or shell characters stays one argument and is not run as shell syntax; nothing is run if the input ends first or the line is empty. When standard input is not a terminal, `{ [ -t 0 ] || { ! IFS= read -r EXTRA_LINE && [ -z "${EXTRA_LINE}" ]; }; }` after the last `read` stops the command if more input follows the values (a further line, or text without a final newline), which happens when a piped value contains a line break.

```bash
( unset POLICY_PATH EXTRA_LINE; printf '%s: ' POLICY_PATH >&2 && IFS= read -r POLICY_PATH && { [ -t 0 ] || { ! IFS= read -r EXTRA_LINE && [ -z "${EXTRA_LINE}" ]; }; } && [ -n "${POLICY_PATH}" ] &&
case "${POLICY_PATH}" in /*|./*) ;; *) POLICY_PATH="./${POLICY_PATH}" ;; esac &&
gcloud org-policies set-policy "${POLICY_PATH}" --update-mask=spec )
```

### Example: block creation of chat apps

Adapted (not in the official docs): `methodTypes` is written as a list, as in the constraint template above, because the source's scalar form contradicts it, and `resourceTypes` is a list too (`CustomConstraint.resourceTypes` is an array of strings in the `orgpolicy` `v2` Discovery document).

```yaml
name: organizations/ORGANIZATION_ID/customConstraints/custom.restrictChatApp
resourceTypes:
  - discoveryengine.googleapis.com/Engine
condition: "resource.solutionType == 'SOLUTION_TYPE_CHAT'"
actionType: DENY
methodTypes:
  - CREATE
displayName: Restrict creation of chat apps
description: Chat apps cannot be created.
```

Not in the official docs: to try this policy with the dry-run steps above, write the same `rules` under `dryRunSpec` instead of `spec`, as in the dry-run policy file above, and add `spec` only after you have verified the dry-run result; as above, this only creates a policy for the new constraint `custom.restrictChatApp`.

Adapted (not in the official docs): the policy name now references `custom.restrictChatApp` (the constraint defined above) instead of `custom.restrictChatEngine`, and `rules` is a list as in the policy template above.

```yaml
name: projects/PROJECT_ID/policies/custom.restrictChatApp
spec:
  rules:
  - enforce: true
```

## Options / Props

### Placeholders

| Name | Description |
|---|---|
| `ORGANIZATION_ID` | Your organization ID, such as `123456789`. |
| `CONSTRAINT_NAME` | Letters (upper and lower case) or numbers, for example `custom.restrictSolutionType`; up to 70 characters not counting the `custom.` prefix. No PII or sensitive data. |
| `RESOURCE_NAME` | For example `discoveryengine.googleapis.com/Engine`. Most resource types support up to 20 custom constraints; creating more fails. |
| `methodTypes` | `CREATE`, or both `CREATE` and `UPDATE`. With `UPDATE`, changes to a resource that violates the constraint are blocked unless the change resolves the violation. |
| `CONDITION` | CEL condition over a supported resource, up to 1,500 characters, for example `"resource.solutionType == 'SOLUTION_TYPE_SEARCH'"`. |
| `ACTION` | `ALLOW` (the operation is permitted only when the condition is true; every other case is blocked) or `DENY` (the operation is blocked when the condition is true). |
| `DISPLAY_NAME` | Human-readable name, up to 200 characters; may appear in error messages. |
| `DESCRIPTION` | Error message shown on violation, up to 2000 characters. |
| `PROJECT_ID` | Project to enforce the constraint on. |

### Supported resources and fields

| Resource type | Supported fields |
|---|---|
| `discoveryengine.googleapis.com/Engine` | `resource.dataStoreIds`, `resource.disableAnalytics`, `resource.displayName`, `resource.industryVertical`, `resource.name`, `resource.solutionType` |
| `discoveryengine.googleapis.com/DataStore` | `resource.aclEnabled`, `resource.contentConfig`, `resource.displayName`, `resource.identityMappingStore`, `resource.industryVertical`, `resource.isInfobotFaqDataStore`, `resource.name`, `resource.servingConfigDataStore.disabledForServing`, `resource.solutionType` |
| `discoveryengine.googleapis.com/DataConnector` | `resource.aclEnabled`, `resource.actionConfig`, `resource.alertPolicyConfigs`, `resource.autoRunDisabled`, `resource.bapConfig`, `resource.connectorModes`, `resource.createEuaSaas`, `resource.dataSource`, `resource.destinationConfigs`, `resource.egressFqdns`, `resource.endUserConfig`, `resource.entities`, `resource.federatedConfig`, `resource.hybridIngestionDisabled`, `resource.identityScheduleConfig`, `resource.incrementalRefreshInterval`, `resource.incrementalSyncDisabled`, `resource.kmsKeyName`, `resource.nextSyncTime`, `resource.realtimeSyncConfig`, `resource.refreshInterval`, `resource.removeParamKeys`, `resource.staticIpEnabled`, `resource.syncMode`, `resource.vpcscEnabled` |

### Example constraints for common use cases

| Description | Resource type | Condition | Action | Methods |
|---|---|---|---|---|
| Require data stores to have `GENERIC` industry vertical | `discoveryengine.googleapis.com/DataStore` | `resource.industryVertical == 'GENERIC'` | `ALLOW` | `CREATE`, `UPDATE` |
| Prevent data stores with `PUBLIC_WEBSITE` content config | `discoveryengine.googleapis.com/DataStore` | `resource.contentConfig == 'PUBLIC_WEBSITE'` | `DENY` | `CREATE`, `UPDATE` |
| Require apps to have `disableAnalytics` set to true | `discoveryengine.googleapis.com/Engine` | `resource.disableAnalytics == true` | `ALLOW` | `CREATE`, `UPDATE` |
| Prevent creation of custom MCP connectors | `discoveryengine.googleapis.com/DataConnector` | `resource.dataSource == 'custom_mcp'` | `DENY` | `CREATE` |

## Notes

- Required role: Organization Policy Administrator (`roles/orgpolicy.policyAdmin`) on the organization resource. Policies are inherited by descendants of the resource they are enforced on.
- In Gemini Enterprise an engine is called an app, but constraints must use the resource type `discoveryengine.googleapis.com/Engine`.
- The source says `ACTION` "Can only be `ALLOW`" in the gcloud placeholder list, while its own examples and the console flow use `DENY`; this page keeps both as written.
- Corrected from the official docs: the chat-app example in the source writes `methodTypes: CREATE` as a scalar, enforces the policy under the name `custom.restrictChatEngine` while the constraint is `custom.restrictChatApp`, and writes `rules:` with `enforce: true` as a mapping instead of a list.
- The source's test step runs `gcloud discovery engine engines create ...` and expects a `FAILED_PRECONDITION` error; that command group does not exist in gcloud 593.0.0, so the step is omitted (create the app through the Discovery Engine REST API to test). Wait about two minutes for the policy to be enforced.
- Example constraints in the source are flattened into table cells; they are summarized in the table above instead of copied as YAML. The source also shows Console steps.
- Corrected from the official docs: the source writes `resourceTypes` as a scalar in the constraint template and in the chat-app example; `GoogleCloudOrgpolicyV2CustomConstraint.resourceTypes` is `"type": "array"` with string items in the `orgpolicy` `v2` Discovery document, so both are lists here.
- Corrected from the official docs: the source's dry-run policy file holds both `spec` (`enforce: true`) and `dryRunSpec` and is first sent with `--update-mask=dryRunSpec`; when the policy does not exist yet, `set-policy` creates it ("The policy will be created if it does not exist, or updated if it already exists.", gcloud CLI 593.0.0 help) and `policies.create` takes no `updateMask` (`orgpolicy` `v2` Discovery document), so the `spec` block would be enforced at once. The first file here holds only `dryRunSpec`, and `spec` is added before the live `set-policy`.
- Adapted from the official docs: the `set-custom-constraint` and `set-policy` commands read the file path at a prompt and pass it quoted (`"${CONSTRAINT_PATH}"`, `"${POLICY_PATH}"`) instead of the source's bare `CONSTRAINT_PATH` / `POLICY_PATH`.
- Source: https://orgpolicy.googleapis.com/$discovery/rest?version=v2 (revision 20260723; retrieved 2026-11-14)
- Source: https://docs.cloud.google.com/gemini/enterprise/docs/org-policy-custom-constraints (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/resource-manager/docs/organization-policy/dry-run-policy (retrieved 2026-11-22; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the dry-run page's Logs Explorer query writes a `\` line break between its two conditions; the query is shown on one line without it. The page's `gcloud logging read` command is not shown, because its filter is not quoted and it ends with a trailing `\`.

## Related

- [use-vpc-service-controls.md](./use-vpc-service-controls.md)
- [security-overview.md](./security-overview.md)
