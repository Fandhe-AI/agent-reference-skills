---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudwatchomni/service/2025-01-01/cloudwatchomni-2025-01-01.json
---

# CloudWatch Omni operations (cloudwatchomni) (part 4/4)

## Signature / Usage

Operations of `cloudwatchomni` (sdkId `CloudWatchOmni`, protocol `rpcv2Cbor`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `UpdateDomainForOrganization`

- Updates an organization domain's name or identity provider configuration. Call this operation in the Region where the domain was created. Only the provided fields are changed; omitted fields are left unchanged. Renaming a domain also changes the endpoint URLs derived from its name.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/UpdateDomainForOrganization` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni update-domain-for-organization`
- boto3: `update_domain_for_organization` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:UpdateDomainForOrganization`
- Idempotent

Request (`UpdateDomainForOrganizationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | yes | pattern `^d-[0-9a-z]{1,25}$` | The ID of the organization domain to update. |
| `name` | string | no | length 3..63; pattern `^[a-z0-9]+(-[a-z0-9]+)*$` | A new name for the organization domain. Omit to leave unchanged. Must be 3-63 characters: lowercase letters, numbers, and hyphens. It must begin and end with a letter or number and cannot contain consecutive hyphens. |
| `identityProviders` | list<[IdentityProvider](shapes-1.md#identityprovider)> | no | length 1..2 | The identity providers to configure for the domain. Omit to leave unchanged. |
| `identityProviderConfiguration` | [IdentityProviderConfiguration](shapes-1.md#identityproviderconfiguration) | no |  | Identity provider configuration for the domain. Omit to leave unchanged. |

Response (`UpdateDomainForOrganizationOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `organizationDomain` | [OrganizationDomain](shapes-1.md#organizationdomain) |  | The details of the updated organization domain. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `UpdateDomainForOrganization`, lines 22503-22537 of the model file, verbatim): Rename an organization domain

```json
          {
            "title": "Rename an organization domain",
            "documentation": "The following example performs a partial update that changes only the organization domain name; the omitted fields are left unchanged. The endpoint URLs derived from the name are updated, and updatedAt advances past createdAt. Payloads are shown as JSON; on the wire they are CBOR-encoded.",
            "input": {
              "domainId": "d-9z8y7x6w5v",
              "name": "prod-observability-org-metrics"
            },
            "output": {
              "organizationDomain": {
                "domainId": "d-9z8y7x6w5v",
                "domainArn": "arn:aws:cloudwatch:us-east-1:123456789012:organization-domain/d-9z8y7x6w5v",
                "name": "prod-observability-org-metrics",
                "domainEndpointUrl": "https://d-9z8y7x6w5v.cloudwatch-omni.global.app.aws",
                "customEndpointUrls": [
                  "https://prod-observability-org-metrics.cloudwatch-omni.global.app.aws"
                ],
                "organizationId": "o-a1b2c3d4e5",
                "ownerAccountId": "123456789012",
                "identityProviders": [
                  "IDC"
                ],
                "identityProviderConfiguration": {
                  "identityCenterConfiguration": {
                    "identityCenterInstanceArn": "arn:aws:sso:::instance/ssoins-1234567890abcdef"
                  }
                },
                "identityCenterApplicationArn": "arn:aws:sso::123456789012:application/ssoins-1234567890abcdef/apl-0f9e8d7c6b5a4938",
                "region": "us-east-1",
                "status": "ACTIVE",
                "domainAccessRoleArn": "arn:aws:iam::123456789012:role/CloudWatchOrganizationDomainAccessRole",
                "createdAt": "2026-09-16T14:22:31Z",
                "updatedAt": "2026-09-17T09:11:52Z"
              }
            }
          }
```

### `UpdateExperiment`

- Updates an experiment. Only the provided fields are changed; omitted fields are left unchanged. A request must set at least one of name, description, experimentConfig, or baselineRunId, and the target and type cannot be changed. Fails with a ConflictException if experimentConfig is changed while a run is RUNNING or STOPPING. Changes to the name, description, or baseline run are always allowed.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/UpdateExperiment` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni update-experiment`
- boto3: `update_experiment` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:UpdateExperiment`
- Idempotent

Request (`UpdateExperimentInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `experimentId` | string | yes | length 30..30; pattern `^exp-[0-9A-Z]{26}$` | The ID of the experiment to update. |
| `name` | string | no | length 1..256; pattern `^[^\p{C}]*$` | A new name for the experiment. Omit to leave unchanged. |
| `description` | string | no | length 0..1024; pattern `^[^\p{C}]*$`; sensitive | A new description of the experiment. Omit to leave unchanged; an empty string clears it. |
| `experimentConfig` | [ExperimentConfig](shapes-1.md#experimentconfig) | no |  | A new configuration for the experiment. Omit to leave unchanged. Replaces the configuration in full, and its member must match the experiment's type: a DATASET experiment takes only experimentConfig.dataset. The configuration is validated as in CreateExperiment: a new execution role requires iam:PassRole, the role must be assumable, and the results log group must exist and use the Standard log class. Applies to runs started after the update. |
| `baselineRunId` | string | no | length 0..128; pattern `^[a-zA-Z0-9_.-]*$` | The ID of the run to make the experiment's baseline. Omit to leave unchanged; an empty string clears it. The run must be a COMPLETED target run of this experiment. A live control's run is rejected whether or not it has ended, but a run used as another run's historical control is a target run and is accepted. Otherwise fails with a ValidationException. Deleting the baseline run clears the baseline. |

Response (`UpdateExperimentOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `experiment` | [ExperimentDetails](shapes-3.md#experimentdetails) |  | The updated details of the experiment. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `UpdateExperiment`, lines 22682-22720 of the model file, verbatim): Set an experiment's baseline run and description

```json
          {
            "title": "Set an experiment's baseline run and description",
            "documentation": "The following example makes a completed run the experiment's baseline and changes its description; omitted fields, including the configuration, are left unchanged. Payloads are shown as JSON; on the wire they are CBOR-encoded.",
            "input": {
              "experimentId": "exp-01JC8Z5V7Q3M9K2T4R6W8Y0ABC",
              "description": "Checks booking accuracy before each release. Baseline is the November release.",
              "baselineRunId": "ci-build-4790"
            },
            "output": {
              "experiment": {
                "experimentId": "exp-01JC8Z5V7Q3M9K2T4R6W8Y0ABC",
                "experimentArn": "arn:aws:cloudwatch:us-east-1:123456789012:experiment/exp-01JC8Z5V7Q3M9K2T4R6W8Y0ABC",
                "name": "Travel agent regression suite",
                "description": "Checks booking accuracy before each release. Baseline is the November release.",
                "target": {
                  "name": "Travel agent",
                  "serviceName": "travel-agent",
                  "environment": "staging",
                  "definition": {
                    "agentCoreRuntime": {
                      "runtimeArn": "arn:aws:bedrock-agentcore:us-east-1:123456789012:runtime/travel_agent-a1B2c3D4e5"
                    }
                  }
                },
                "experimentType": "DATASET",
                "experimentConfig": {
                  "dataset": {
                    "executionRoleArn": "arn:aws:iam::123456789012:role/ExperimentExecutionRole",
                    "resultsLogGroup": "/experiments/travel-agent/results"
                  }
                },
                "runCount": 3,
                "targetRunCount": 3,
                "baselineRunId": "ci-build-4790",
                "createdAt": "2026-11-10T14:22:31Z",
                "updatedAt": "2026-11-11T10:47:55Z"
              }
            }
          }
```

### `UpdateIntegration`

- Updates an existing integration, identified by its id, ARN, or name. Only the fields you provide are changed.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/UpdateIntegration` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni update-integration`
- boto3: `update_integration` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:UpdateIntegration`, `iam:PassRole`
- Idempotent

Request (`UpdateIntegrationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identifier` | [IntegrationIdentifier](shapes-1.md#integrationidentifier) | yes |  | Identifies the integration to update — exactly one of integrationId, integrationArn, or integrationName. |
| `credential` | [IntegrationCredential](shapes-1.md#integrationcredential) | no |  | The replacement credential used to authenticate with the provider. |
| `integrationAttributes` | map<string, string> | no |  | The provider-specific attributes to associate with the integration. |
| `roleArn` | string | no |  | The Amazon Resource Name of the IAM role assumed to access the integration. |

Response (`UpdateIntegrationOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `integration` | [Integration](shapes-2.md#integration) |  | The details of the updated integration. This is the same object returned by GetIntegration and CreateIntegration. Populated on a successful update; absent only if the post-update read-back of the resource did not complete. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `UpdateIntegration`, lines 22807-22832 of the model file, verbatim): Update an integration's attributes

```json
          {
            "title": "Update an integration's attributes",
            "documentation": "The following example replaces the provider-specific attributes of the integration identified by its id. Payloads are shown as JSON; on the wire they are CBOR-encoded.",
            "input": {
              "identifier": {
                "integrationId": "a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d"
              },
              "integrationAttributes": {
                "notificationChannel": "ops-oncall"
              }
            },
            "output": {
              "integration": {
                "integrationId": "a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d",
                "integrationArn": "arn:aws:cloudwatch:us-east-1:123456789012:integration/a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d",
                "integrationType": "AWS_INTEGRATION",
                "name": "my-aws-integration",
                "status": "ACTIVE",
                "integrationAttributes": {
                  "notificationChannel": "ops-oncall"
                },
                "createdAt": "2026-09-16T00:03:00Z",
                "updatedAt": "2026-09-16T12:00:00Z"
              }
            }
          }
```

### `UpdateLookup`

- Replaces a lookup table's content, its description, or both. Only the fields you provide are changed. Replacing the content replaces every row: there is no partial row update.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/UpdateLookup` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni update-lookup`
- boto3: `update_lookup` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:UpdateLookup`

Request (`UpdateLookupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identifier` | string | yes | length 25..25 | The id of the lookup table to update. |
| `description` | string | no | length ..1024 | The new description of the lookup table. Omit to leave the description unchanged, or supply an empty string to remove it, leaving the table with no description. |
| `body` | string | no | length 1..10485760; sensitive | The replacement CSV content of the lookup table. Omit to leave the content unchanged. At most one of body and queryId may be specified. |
| `queryId` | string | no | length 1..256 | The identifier of a query whose results become the lookup table's content. |
| `kmsKeyArn` | string | no | pattern `^arn:aws[a-zA-Z-]*:kms:[a-z0-9-]+:[0-9]{12}:key/(mrk-)?[a-f0-9-]+$` | The ARN of a customer managed KMS key used to encrypt the lookup table's content. |

Response (`UpdateLookupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `arn` | string | length 1..2048; pattern `^arn:.+$` | The ARN of the lookup table. |
| `updatedAt` | timestamp |  | The timestamp when the lookup table's content was last written. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `UpdateLookup`, lines 22917-22928 of the model file, verbatim): Replace a lookup table's content

```json
          {
            "title": "Replace a lookup table's content",
            "documentation": "The following example replaces every row of a lookup table. The omitted description is left unchanged. Call GetLookup to read the table's metadata after the update. Payloads are shown as JSON; on the wire they are CBOR-encoded.",
            "input": {
              "identifier": "3k7f2m9qx4pd8w1n6v0b5j2tz",
              "body": "service,team\ncheckout,payments\nsearch,discovery\ncatalog,retail\n"
            },
            "output": {
              "arn": "arn:aws:cloudwatch:us-east-1:123456789012:lookup/service_owners/3k7f2m9qx4pd8w1n6v0b5j2tz",
              "updatedAt": "2026-10-20T16:04:09Z"
            }
          }
```

### `UpdateOmniDashboard`

- Updates an existing dashboard within a space. Only the provided fields are changed; omitted fields are left unchanged.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/UpdateOmniDashboard` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni update-omni-dashboard`
- boto3: `update_omni_dashboard` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:UpdateOmniDashboard`
- Idempotent

Request (`UpdateOmniDashboardInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `spaceId` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique ID of the space. |
| `dashboardId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique ID of the dashboard. |
| `body` | string | no | length 1..1048576 | The new dashboard definition, as a JSON document. Maximum 1 MiB. Omit to leave unchanged. |
| `name` | string | no | length 1..256; pattern `^[a-zA-Z0-9_.@~()-]+$` | A new name for the dashboard. Omit to leave unchanged. |
| `description` | string | no | length 1..1024 | A new description of the dashboard. Omit to leave unchanged. |

Response (`UpdateOmniDashboardOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `omniDashboard` | [OmniDashboard](shapes-1.md#omnidashboard) |  | The dashboard. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `UpdateOmniDashboard`, lines 23030-23053 of the model file, verbatim): Update a dashboard body

```json
          {
            "title": "Update a dashboard body",
            "documentation": "The following example updates only the body of a dashboard; the name and description are left unchanged. Payloads are shown as JSON; on the wire they are CBOR-encoded.",
            "input": {
              "spaceId": "a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d",
              "dashboardId": "c3d4e5f6-7a8b-4c9d-8e0f-1a2b3c4d5e6f",
              "body": "{\"panels\":[{\"type\":\"markdown\",\"title\":\"Overview\",\"layout\":{\"x\":0,\"y\":0,\"w\":60,\"h\":120},\"config\":{\"content\":\"Service health for OrderProcessor.\"}},{\"type\":\"divider\",\"title\":\"Errors\",\"layout\":{\"x\":0,\"y\":120,\"w\":60,\"h\":40}},{\"type\":\"explore\",\"title\":\"Lambda errors (5-minute rate)\",\"layout\":{\"x\":0,\"y\":160,\"w\":60,\"h\":400},\"config\":{\"queries\":[{\"queryId\":\"A\",\"queryLanguage\":\"promql\",\"queryString\":\"sum(rate(aws_lambda_errors_sum{function_name=\\\"OrderProcessor\\\"}[5m]))\"}],\"visualization\":\"line\"}}]}"
            },
            "output": {
              "omniDashboard": {
                "dashboardId": "c3d4e5f6-7a8b-4c9d-8e0f-1a2b3c4d5e6f",
                "arn": "arn:aws:cloudwatch:us-east-1:123456789012:omni-dashboard/c3d4e5f6-7a8b-4c9d-8e0f-1a2b3c4d5e6f",
                "name": "service-health-overview",
                "body": "{\"panels\":[{\"type\":\"markdown\",\"title\":\"Overview\",\"layout\":{\"x\":0,\"y\":0,\"w\":60,\"h\":120},\"config\":{\"content\":\"Service health for OrderProcessor.\"}},{\"type\":\"divider\",\"title\":\"Errors\",\"layout\":{\"x\":0,\"y\":120,\"w\":60,\"h\":40}},{\"type\":\"explore\",\"title\":\"Lambda errors (5-minute rate)\",\"layout\":{\"x\":0,\"y\":160,\"w\":60,\"h\":400},\"config\":{\"queries\":[{\"queryId\":\"A\",\"queryLanguage\":\"promql\",\"queryString\":\"sum(rate(aws_lambda_errors_sum{function_name=\\\"OrderProcessor\\\"}[5m]))\"}],\"visualization\":\"line\"}}]}",
                "createdBy": "arn:aws:iam::123456789012:role/ObservabilityAdmin",
                "description": "Overview of service health metrics.",
                "tags": {
                  "Team": "observability"
                },
                "createdAt": "2026-09-16T14:22:31Z",
                "updatedAt": "2026-09-17T09:11:52Z"
              }
            }
          }
```

### `UpdateOmniSlo`

- Updates an existing SLO. Omitted members are left unchanged, and a member that is present replaces that block whole, so read the SLO, change it, and write it back. Changing the SLI starts a new revision, which restarts the window totals.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/UpdateOmniSlo` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni update-omni-slo`
- boto3: `update_omni_slo` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:UpdateOmniSlo`
- Idempotent

Request (`UpdateOmniSloInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `spaceId` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique ID of the space that owns the SLO. |
| `sloId` | string | yes | length 32..32; pattern `^[0-9a-f]{32}$` | The SLO to update. |
| `name` | string | no | length 1..256; pattern `^[a-zA-Z0-9_.@~()-]+$` | A new display name. Renaming never changes the sloId or the ARN. |
| `description` | string | no | length 0..1024; pattern `^[\p{L}\p{N} _.,:/=+\-@%~()]*$` | A new description. |
| `serviceAttributes` | [SloServiceAttributes](shapes-2.md#sloserviceattributes) | no |  | Replaces the whole service attributes block, so resend every member to keep. Omit it to leave the stored attributes unchanged. |
| `sli` | [Sli](shapes-2.md#sli) | no |  | Replaces the whole SLI. Starts a new revision. |
| `objective` | [SloObjective](shapes-2.md#sloobjective) | no |  | Replaces the whole objective, including the time window, so resend every member to keep. The error budget is recomputed from the stored window totals; no new revision starts. |

Response (`UpdateOmniSloOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `UpdateOmniSlo`, lines 23160-23177 of the model file, verbatim): Lower the target of an SLO

```json
          {
            "title": "Lower the target of an SLO",
            "documentation": "The following example lowers the target of an SLO from 99.9 to 99.5 percent. A supplied objective is replaced whole, so the warning ratio and the time window to keep are sent again. The SLI is not changed, so no new revision starts and the error budget is recomputed from the stored window totals. Payloads are shown as JSON; on the wire they are CBOR-encoded.",
            "input": {
              "spaceId": "a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d",
              "sloId": "9f8e7d6c5b4a49382716051a2b3c4d5e",
              "objective": {
                "target": 99.5,
                "warningBudgetConsumedRatio": 0.75,
                "timeWindow": {
                  "rolling": {
                    "days": 30
                  }
                }
              }
            },
            "output": {}
          },
```

Example from the model (`smithy.api#examples` of `UpdateOmniSlo`, lines 23178-23199 of the model file, verbatim): Change the SLI of an SLO

```json
          {
            "title": "Change the SLI of an SLO",
            "documentation": "The following example changes the good condition of a time-slice SLI to a p99 latency of at most 250 milliseconds. A supplied SLI is replaced whole, so the period length and the query are sent again. Changing the SLI starts a new revision, and the window totals restart. Payloads are shown as JSON; on the wire they are CBOR-encoded.",
            "input": {
              "spaceId": "a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d",
              "sloId": "7a6b5c4d3e2f41a0b9c8d7e6f5a4b3c2",
              "sli": {
                "periods": {
                  "periodMinutes": 1,
                  "query": {
                    "language": "PROMQL",
                    "expression": "histogram_quantile(0.99, sum by (le) (rate({\"http.server.request.duration_bucket\", \"service.name\"=\"checkout-api\"}[$__interval])))"
                  },
                  "good": {
                    "comparator": "LTE",
                    "threshold": 0.25
                  }
                }
              }
            },
            "output": {}
          }
```

### `UpdateSpace`

- Updates a space. Only the provided fields are changed; omitted fields are left unchanged.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/UpdateSpace` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni update-space`
- boto3: `update_space` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:UpdateSpace`, `iam:PassRole`
- Idempotent

Request (`UpdateSpaceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `spaceId` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique ID of the space to update. |
| `identityCenterConfiguration` | [SpaceIdentityCenterConfiguration](shapes-2.md#spaceidentitycenterconfiguration) | no |  | Identity Center settings for this space. Omit to leave the configuration unchanged. |
| `name` | string | no | length 3..64; pattern `^[a-z0-9]+(-[a-z0-9]+)*$` | A new name for the space. Omit to leave unchanged. Must be 3-64 characters: lowercase letters, numbers, and hyphens. It must begin and end with a letter or number and cannot contain consecutive hyphens. |
| `agentCoreEvaluationRoleArn` | string | no | length 1..2048; pattern `^arn:.+$` | The ARN of the IAM role used by AgentCore online evaluation. Must be in the caller's account. Omit if the space does not use AgentCore online evaluation. |
| `encryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | no |  | How to encrypt the space's data at rest. Omit to leave encryption unchanged. Pass `encryptionStrategy` AWS_OWNED to stop using a customer managed key and revert to service owned encryption. |

Response (`UpdateSpaceOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `space` | [Space](shapes-2.md#space) |  | The updated details of the space. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `UpdateSpace`, lines 23300-23326 of the model file, verbatim): Rename a space

```json
          {
            "title": "Rename a space",
            "documentation": "The following example updates only the name of a space; omitted fields are left unchanged. The response returns the full space with a later updatedAt timestamp. Payloads are shown as JSON; on the wire they are CBOR-encoded.",
            "input": {
              "spaceId": "a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d",
              "name": "prod-observability-team"
            },
            "output": {
              "space": {
                "spaceId": "a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d",
                "name": "prod-observability-team",
                "spaceArn": "arn:aws:cloudwatch:us-east-1:123456789012:space/a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d",
                "domainArn": "arn:aws:cloudwatch:us-east-1:123456789012:domain/d-1a2b3c4d5e",
                "region": "us-east-1",
                "ownerAccountId": "123456789012",
                "dataAccessRoleArn": "arn:aws:iam::123456789012:role/CloudWatchSpaceDataAccessRole",
                "agentCoreEvaluationRoleArn": "arn:aws:iam::123456789012:role/CloudWatchAgentCoreEvaluationRole",
                "createdAt": "2026-09-16T14:22:31Z",
                "updatedAt": "2026-09-17T09:11:52Z",
                "status": "ACTIVE",
                "encryptionConfiguration": {
                  "encryptionStrategy": "CUSTOMER_MANAGED",
                  "kmsKeyArn": "arn:aws:kms:us-east-1:123456789012:key/1a2b3c4d-5e6f-4a3b-8c9d-0e1f2a3b4c5d"
                }
              }
            }
          }
```

### `UpdateView`

- Updates an existing view's definition and/or description. Only the fields you provide are changed. Managed views cannot be updated.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/UpdateView` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni update-view`
- boto3: `update_view` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:UpdateView`
- Idempotent

Request (`UpdateViewRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 6..256; pattern `^view\.[a-z0-9][a-z0-9._-]{0,250}$` | The name of the view to update. |
| `definition` | string | no | length 1..10000 | The new SQL query that defines the view. Omit to leave unchanged. |
| `description` | string | no | length ..1024 | The new description of the view. Omit to leave unchanged. |

Response (`UpdateViewResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `name` | string |  | The name of the view. |
| `type` | [ViewType](shapes-3.md#viewtype) |  | The ownership category of the view. |
| `description` | string |  | The description of the view. |
| `definition` | string |  | The SQL query that defines the view. |
| `createdAt` | timestamp |  | The timestamp when the view was created. |
| `updatedAt` | timestamp |  | The timestamp when the view was last updated. |
| `arn` | string |  | The ARN of the view. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `UpdateView`, lines 23421-23437 of the model file, verbatim): Update a view's definition

```json
          {
            "title": "Update a view's definition",
            "documentation": "The following example changes only the definition; the omitted description is left unchanged. Managed views cannot be updated. The response carries the view's effective configuration. Payloads are shown as JSON; on the wire they are CBOR-encoded.",
            "input": {
              "name": "view.service_errors",
              "definition": "SELECT resource['attributes']['service.name'] AS service, COUNT(*) AS error_count FROM \"logs.default\" WHERE status['code'] IN ('2', 'ERROR') GROUP BY service"
            },
            "output": {
              "name": "view.service_errors",
              "type": "USER",
              "description": "Error counts by service",
              "definition": "SELECT resource['attributes']['service.name'] AS service, COUNT(*) AS error_count FROM \"logs.default\" WHERE status['code'] IN ('2', 'ERROR') GROUP BY service",
              "createdAt": "2026-09-16T14:22:31Z",
              "updatedAt": "2026-09-17T09:11:52Z",
              "arn": "arn:aws:cloudwatch:us-east-1:123456789012:view/view.service_errors"
            }
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudwatchomni/service/2025-01-01/cloudwatchomni-2025-01-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudwatch.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry does not list these actions, but their own entries in the actions table link to the operation's API Reference page. `UpdateExperiment`: `cloudwatch:UpdateExperiment` (linked to https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_UpdateExperiment.html) | `UpdateLookup`: `cloudwatch:UpdateLookup` (linked to https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_UpdateLookup.html) | `UpdateOmniSlo`: `cloudwatch:UpdateOmniSlo` (linked to https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_UpdateOmniSlo.html).
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/cloudwatchomni/2025-01-01/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published (counts for the whole service): the Service Authorization Reference JSON maps 26 operation(s) of this service to IAM actions that the documentation does not map (shown as "not listed"). The JSON states no license, so it is used only for a local cross-check and nothing from it is shown.
- Source: https://docs.aws.amazon.com/cli/latest/reference/cloudwatchomni/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
