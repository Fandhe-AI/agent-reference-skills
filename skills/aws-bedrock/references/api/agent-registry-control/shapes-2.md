---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/agent-registry-control/service/2025-12-01/agent-registry-control-2025-12-01.json
---

# Agent Registry Control data types (agent-registry-control) (part 2/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `agent-registry-control`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/agent-registry-control/service/2025-12-01/agent-registry-control-2025-12-01.json#L4675-L4688 (shape `RecordVisibilityConfigurationDelete`, lines 4675-4688 of the model file, verbatim):

```json
    "com.amazonaws.agentregistrycontrol#RecordVisibilityConfigurationDelete": {
      "type": "structure",
      "members": {
        "revision": {
          "target": "com.amazonaws.agentregistrycontrol#RecordVisibilityConfigurationRevision",
          "traits": {
            "smithy.api#documentation": "<p>The <code>recordVisibilityConfigurationState.current.revision</code> value from your last read of the registry. If it doesn't match the configuration in force, the request fails with a <code>ConflictException</code>. <code>NO_CONFIG</code> on a delete fails with a <code>ValidationException</code>. Omit the revision to remove the configuration unconditionally.</p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>Removes a registry's record visibility configuration.</p>"
      }
    },
```

## Options / Props

### CurrentRecordVisibilityConfiguration

- Kind: structure
- The record visibility configuration in force for a registry.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `document` | string | yes | length 1..20480; sensitive | The configuration document, as a stringified JSON object. |
| `revision` | string | yes | length 1..255; pattern `^([0-9]+\|NO_CONFIG)$` | The revision of the configuration. Pass it as `revision` in a `put` or `delete` to apply the change only if the configuration hasn't changed since you read it. |

### DevOpsAgentAgentSpaceSourceDetails

- Kind: structure
- The source details for a registry record that was auto-detected from an Amazon Web Services DevOps Agent agent space.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `createdAt` | timestamp | no |  | The timestamp when you created the agent space in Amazon Web Services DevOps Agent. This differs from the creation time of the registry record. |
| `updatedAt` | timestamp | no |  | The timestamp when you last updated the agent space in Amazon Web Services DevOps Agent. This differs from the last update time of the registry record. |

### EksDeploymentSourceDetails

- Kind: structure
- The source details for a registry record that was auto-detected from an Amazon Elastic Kubernetes Service (Amazon EKS) Deployment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clusterArn` | string | yes | length 1..2048; pattern `^arn:aws(-[^:]+)?:eks:[a-z0-9-]+:[0-9]{12}:cluster/[0-9A-Za-z][A-Za-z0-9_-]{0,99}$` | The Amazon Resource Name (ARN) of the Amazon Elastic Kubernetes Service (Amazon EKS) cluster that runs the Deployment. |
| `namespace` | string | yes | length 1..63 | The Kubernetes namespace of the Deployment. |
| `deploymentName` | string | yes | length 1..253 | The name of the Kubernetes Deployment. |
| `serviceAccountName` | string | no | length 1..253 | The Kubernetes service account that the Deployment's pods run as. Absent when the pod template does not set one, in which case the pods run as the namespace's default service account. |
| `workloadType` | string | yes | length 1..63 | The value of the `agent-registry.amazonaws.com/workload-type` label on the Deployment. The registry record type is derived from this value. |
| `workloadIdentityTemplateArn` | string | no | length 1..1011 | The Amazon Resource Name (ARN) of the IAM workload identity template of the Amazon EKS Pod Identity association for the Deployment's service account. Absent when the service account has no association, the association has no template, or its workload identity is disabled. |

### PendingRecordVisibilityConfiguration

- Kind: structure
- A record visibility configuration change that hasn't taken effect yet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `change` | [RecordVisibilityConfigurationChange](shapes-2.md#recordvisibilityconfigurationchange) | yes |  | The type of change. |
| `document` | string | no | length 1..20480; sensitive | The configuration document to apply, as a stringified JSON object. Present only for a `PUT` change. |

### QuarantineStatus

- Kind: enum
- The quarantine status of the workload that a registry record describes. Valid values are:<br>- `QUARANTINING`: The quarantine is in progress. Call `GetRegistryRecord` until the status is `QUARANTINED`.<br>- `QUARANTINED`: The service denies invocations of the workload and has stopped its active sessions.<br>- `UNQUARANTINING`: The service is lifting the quarantine. When it finishes, the record no longer has a quarantine status.<br>A record without a quarantine status is not quarantined.

| Value | Description |
|---|---|
| `QUARANTINING` |  |
| `QUARANTINED` |  |
| `UNQUARANTINING` |  |

### QuickAgentSourceDetails

- Kind: structure
- The source details for a registry record that was auto-detected from an Amazon Quick agent.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `createdAt` | timestamp | no |  | The timestamp when you created the agent in Amazon Quick. This differs from the creation time of the registry record. |
| `updatedAt` | timestamp | no |  | The timestamp when you last updated the agent in Amazon Quick. This differs from the last update time of the registry record. |

### RecordVisibilityConfigurationChange

- Kind: enum
- The type of a pending record visibility configuration change. It can be one of the following values:<br>- `PUT` – Adds a configuration or replaces the whole existing configuration.<br>- `DELETE` – Removes the configuration.

| Value | Description |
|---|---|
| `PUT` |  |
| `DELETE` |  |

### RecordVisibilityConfigurationDelete

- Kind: structure
- Removes a registry's record visibility configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `revision` | string | no | length 1..255; pattern `^([0-9]+\|NO_CONFIG)$` | The `recordVisibilityConfigurationState.current.revision` value from your last read of the registry. If it doesn't match the configuration in force, the request fails with a `ConflictException`. `NO_CONFIG` on a delete fails with a `ValidationException`. Omit the revision to remove the configuration unconditionally. |

### RecordVisibilityConfigurationPut

- Kind: structure
- Adds a record visibility configuration or replaces the whole existing configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `document` | string | yes | length 1..20480; sensitive | The configuration document, as a stringified JSON object. |
| `revision` | string | no | length 1..255; pattern `^([0-9]+\|NO_CONFIG)$` | The `recordVisibilityConfigurationState.current.revision` value from your last read of the registry, or `NO_CONFIG` to put the configuration only if the registry has none. If the precondition isn't met, the request fails with a `ConflictException`. Omit the revision to put the configuration unconditionally. |

### RecordVisibilityConfigurationState

- Kind: structure
- A registry's record visibility configuration: the configuration in force and any change that hasn't taken effect yet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `current` | [CurrentRecordVisibilityConfiguration](shapes-2.md#currentrecordvisibilityconfiguration) | no |  | The configuration in force. Absent when the registry has no configuration. |
| `pending` | [PendingRecordVisibilityConfiguration](shapes-2.md#pendingrecordvisibilityconfiguration) | no |  | The change that hasn't taken effect yet. While the registry is `UPDATE_FAILED` with this change pending, an `UpdateRegistry` request without `recordVisibilityConfiguration` fails with a `ConflictException`. |

### RecordVisibilityConfigurationUpdate

- Kind: union
- A change to a registry's record visibility configuration. Specify exactly one of the following members:<br>- `put` – Adds a configuration or replaces the whole existing configuration.<br>- `delete` – Removes the configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `put` | [RecordVisibilityConfigurationPut](shapes-2.md#recordvisibilityconfigurationput) | no |  | Adds a record visibility configuration or replaces the whole existing configuration. |
| `delete` | [RecordVisibilityConfigurationDelete](shapes-2.md#recordvisibilityconfigurationdelete) | no |  | Removes the record visibility configuration. |

### RegistryRecordPublisherAssociation

- Kind: structure
- The association between a registry record and a publisher.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `publicIdentifier` | string | yes | length 1..512; pattern `^[uU][rR][nN]:[aA][iI][rR]:([a-zA-Z0-9]([a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?\.)+[a-zA-Z]{2,63}:([a-zA-Z0-9._~!$&'()*+,;=:@/-]\|%[0-9a-fA-F]{2})+(\?\+([a-zA-Z0-9._~!$&'()*+,;=:@-]\|%[0-9a-fA-F]{2})([a-zA-Z0-9._~!$&'()*+,;=:@/?-]\|%[0-9a-fA-F]{2})*)?(\?=([a-zA-Z0-9._~!$&'()*+,;=:@-]\|%[0-9a-fA-F]{2})([a-zA-Z0-9._~!$&'()*+,;=:@/?-]\|%[0-9a-fA-F]{2})*)?(#([a-zA-Z0-9._~!$&'()*+,;=:@/?-]\|%[0-9a-fA-F]{2})*)?$` | The public identifier assigned to the registry record. It has the form `urn:air:authority:[category/...]name[:kind]`:<br>- `authority` - The publisher's domain, prefixed by the subdomain if you specified one, in lowercase.<br>- `category` - The categories that you specified, in order, each followed by `/`. Absent if you specified none.<br>- `name` - The registry record's name.<br>- `kind` - A suffix derived from the record type: `mcp` for `MCP`, `agent` for `AGENT` and `CUSTOM`, `skill` for `SKILL`, and `webbot` for `WEB_BOT`. Gateway records have no suffix.<br>For example, `urn:air:example.com:finance-agent`, `urn:air:agents.example.com:financial/money/finance-agent`, and `urn:air:example.com:weather:mcp`. |
| `publisherArn` | string | yes | length 1..2048; pattern `^arn:aws(-[^:]+)?:[a-z0-9-]+::[0-9]{12}:[a-zA-Z0-9._/-]+$` | The Amazon Resource Name (ARN) of the publisher that the registry record is associated with. |
| `status` | [AssociationStatus](shapes-1.md#associationstatus) | yes |  | The status of the association. |
| `statusReason` | string | no | length ..255; sensitive | The reason for the association's current status, such as why it is suspended. Present only when a reason is available. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/agent-registry-control/service/2025-12-01/agent-registry-control-2025-12-01.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
