---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudwatchomni/service/2025-01-01/cloudwatchomni-2025-01-01.json
---

# CloudWatch Omni operations (cloudwatchomni) (part 1/4)

## Signature / Usage

Operations of `cloudwatchomni` (sdkId `CloudWatchOmni`, protocol `rpcv2Cbor`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `BatchGetOmniSloReport`

- Returns the current measurements of up to 50 SLOs in one space: state, attainment, error budget consumed, burn rate over one recent window, and the estimated time the budget runs out. GetOmniSlo and ListOmniSlos report the measurement taken when the state last changed; this operation reports it as of now. Each requested SLO appears exactly once, in reports or in errors. An SLO that does not exist in the space is a NOT_FOUND entry in errors, not a failure of the call.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/BatchGetOmniSloReport` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni batch-get-omni-slo-report`
- boto3: `batch_get_omni_slo_report` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:BatchGetOmniSloReport`
- Read-only

Request (`BatchGetOmniSloReportInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `spaceId` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique ID of the space that owns the SLOs. |
| `sloIds` | list<string> | yes | length 1..50 | The SLOs to report on: 1 to 50 identifiers, each at most once. |
| `burnRate` | [SloReportBurnRateInput](shapes-2.md#sloreportburnrateinput) | no |  | The burn-rate window. Omitted means a 60-minute window. |

Response (`BatchGetOmniSloReportOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `reports` | list<[SloReport](shapes-2.md#sloreport)> |  | One report for each requested SLO that exists in the space. |
| `errors` | list<[SloReportError](shapes-2.md#sloreporterror)> |  | One entry for each requested SLO that could not be reported on. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `BatchGetOmniSloReport`, lines 1591-1640 of the model file, verbatim): Report on several SLOs

```json
          {
            "title": "Report on several SLOs",
            "documentation": "The following example reports on three SLOs with a 60-minute burn-rate window. Every report carries the same measuredAt. The first SLO is spending its error budget 2.4 times faster than the pace that would use it up over its 30-day window, and estimatedExhaustionTime is when the remaining budget runs out at that rate. The second is in the NODATA state, so its report has the state and measuredAt but no figures. The third does not exist in the space, so it appears in errors instead of failing the request. Payloads are shown as JSON; on the wire they are CBOR-encoded.",
            "input": {
              "spaceId": "a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d",
              "sloIds": [
                "9f8e7d6c5b4a49382716051a2b3c4d5e",
                "5e4d3c2b1a0f49e8d7c6b5a4f3e2d1c0",
                "0123456789abcdef0123456789abcdef"
              ],
              "burnRate": {
                "windowMinutes": 60
              }
            },
            "output": {
              "reports": [
                {
                  "sloId": "9f8e7d6c5b4a49382716051a2b3c4d5e",
                  "state": {
                    "value": "WARNING",
                    "transitionedAt": "2026-11-15T21:04:00Z"
                  },
                  "measuredAt": "2026-11-16T10:00:00Z",
                  "attainment": 99.922,
                  "errorBudgetConsumedRatio": 0.78,
                  "burnRate": {
                    "windowMinutes": 60,
                    "value": 2.4,
                    "estimatedExhaustionTime": "2026-11-19T04:00:00Z"
                  }
                },
                {
                  "sloId": "5e4d3c2b1a0f49e8d7c6b5a4f3e2d1c0",
                  "state": {
                    "value": "NODATA",
                    "noDataReason": "NO_SLI_DATA",
                    "transitionedAt": "2026-11-16T00:12:00Z"
                  },
                  "measuredAt": "2026-11-16T10:00:00Z"
                }
              ],
              "errors": [
                {
                  "sloId": "0123456789abcdef0123456789abcdef",
                  "errorCode": "NOT_FOUND",
                  "message": "The SLO does not exist in this space."
                }
              ]
            }
          }
```

### `CompleteExperimentRun`

- Completes a run that is reported from the caller's code. Call this after reporting the run's cases with PutExperimentRunResults. The run's status becomes COMPLETED, and the service computes its summary and, when it has a rule, its verdict. Cases that were never reported count as not run. The run record is written to the run's log stream in the experiment's results log group. After the run ends, PutExperimentRunResults calls for it fail with a ConflictException (RUN_TERMINAL).
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/CompleteExperimentRun` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni complete-experiment-run`
- boto3: `complete_experiment_run` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:CompleteExperimentRun`
- Idempotent

Request (`CompleteExperimentRunInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `experimentId` | string | yes | length 30..30; pattern `^exp-[0-9A-Z]{26}$` | The ID of the experiment the run belongs to. |
| `runId` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The ID of the run to complete. |

Response (`CompleteExperimentRunOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `run` | [ExperimentRunDetails](shapes-3.md#experimentrundetails) |  | The details of the completed run, with its summary, evaluator metrics, and its verdict when it has a rule. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `CompleteExperimentRun`, lines 2727-2848 of the model file, verbatim): Complete a reported run

```json
          {
            "title": "Complete a reported run",
            "documentation": "The following example completes a run reported from the caller's code whose 50 cases were all reported. The run has a rule, so it gets a verdict. Payloads are shown as JSON; on the wire they are CBOR-encoded.",
            "input": {
              "experimentId": "exp-01JD8K3M5N7P9Q2R4S6T8V0W1X",
              "runId": "ci-build-4821"
            },
            "output": {
              "run": {
                "experimentId": "exp-01JD8K3M5N7P9Q2R4S6T8V0W1X",
                "runId": "ci-build-4821",
                "source": "REPORTED",
                "status": "COMPLETED",
                "role": "TARGET",
                "producer": {
                  "kind": "CUSTOM",
                  "name": "release-eval-harness",
                  "version": "1.4.0",
                  "externalId": "4821"
                },
                "producerPrincipal": "arn:aws:iam::123456789012:role/ReleaseAutomation",
                "target": {
                  "agentCoreRuntime": {
                    "endpointArn": "arn:aws:bedrock-agentcore:us-east-1:123456789012:runtime/support_agent-a1B2c3D4e5/runtime-endpoint/production",
                    "version": "7"
                  }
                },
                "dataset": {
                  "source": "FILE",
                  "name": "support-faq.jsonl",
                  "caseCount": 50
                },
                "evaluators": [
                  {
                    "evaluatorId": "Builtin.Helpfulness",
                    "ratingScale": "NUMERIC"
                  }
                ],
                "rule": {
                  "source": "FILE",
                  "name": "release-gate",
                  "caseCriteria": [
                    {
                      "evaluator": {
                        "evaluatorId": "Builtin.Helpfulness",
                        "threshold": {
                          "minScore": 0.7
                        }
                      }
                    }
                  ],
                  "gates": [
                    {
                      "metric": {
                        "passRate": {}
                      },
                      "bound": {
                        "min": 0.9
                      }
                    }
                  ],
                  "contentHash": "sha256:9a8b7c6d5e4f30211203f4e5d6c7b8a99a8b7c6d5e4f30211203f4e5d6c7b8a9"
                },
                "summary": {
                  "casesTotal": 50,
                  "casesReported": 50,
                  "casesDone": 50,
                  "passed": 47,
                  "failed": 3,
                  "completed": 0,
                  "targetError": 0,
                  "timedOut": 0,
                  "notScored": 0,
                  "notRun": 0,
                  "passRate": 0.94,
                  "notScoredRate": 0.0
                },
                "metrics": [
                  {
                    "evaluatorId": "Builtin.Helpfulness",
                    "average": 0.86,
                    "min": 0.52,
                    "max": 1.0,
                    "scoredCount": 50,
                    "passedCount": 47
                  }
                ],
                "caseRecordsWritten": 50,
                "verdict": "PASSED",
                "verdictReasonCode": "PASSED",
                "verdictReason": "pass rate 94% (required 90%)",
                "checks": [
                  {
                    "metric": {
                      "passRate": {}
                    },
                    "bound": {
                      "min": 0.9
                    },
                    "observed": 0.94,
                    "passed": true,
                    "decisive": false
                  },
                  {
                    "metric": {
                      "notScoredRate": {}
                    },
                    "bound": {
                      "max": 0.05
                    },
                    "observed": 0.0,
                    "passed": true,
                    "decisive": false
                  }
                ],
                "createdAt": "2026-11-10T15:02:10Z",
                "startedAt": "2026-11-10T15:02:10Z",
                "completedAt": "2026-11-10T15:18:37Z",
                "updatedAt": "2026-11-10T15:18:37Z"
              }
            }
          }
```

### `CreateAccessGrant`

- Creates an AccessGrant that authorizes a principal to perform a set of actions on resources in a space. Optionally narrow the grant with scoped actions that limit it to specific resources and fields. Use ListAccessGrants and GetAccessGrant to retrieve grants, and DeleteAccessGrant to remove them.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/CreateAccessGrant` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni create-access-grant`
- boto3: `create_access_grant` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:CreateAccessGrant`, `cloudwatch:TagResource`

Request (`CreateAccessGrantInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | yes | pattern `^d-[0-9a-z]{1,25}$` | The ID of the domain that contains the space. |
| `spaceId` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the space to scope the grant to. |
| `name` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | A name that identifies the access grant. |
| `principal` | [AccessGrantPrincipal](shapes-1.md#accessgrantprincipal) | yes |  | The principal receiving the grant. |
| `permission` | [AccessGrantPermission](shapes-1.md#accessgrantpermission) | yes |  | The permission to grant. Exactly one permission is granted per request. |
| `scopedActions` | list<[ScopedActions](shapes-2.md#scopedactions)> | no | length ..20 | Groups of actions to allow, each with the resource scopes and conditions that limit those actions. |
| `tags` | map<string, string> | no | length ..50 | The tags to associate with the access grant. |
| `clientToken` | string | no | length 1..64; pattern `^[!-~]+$` | Idempotency token for safe retries. Repeated requests with the same token return the original result instead of creating a duplicate. |

Response (`CreateAccessGrantOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `accessGrant` | [AccessGrant](shapes-2.md#accessgrant) |  | The details of the created access grant. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateAccessProfile`

- Creates an access profile in a space. Use GetAccessProfile and ListAccessProfiles to retrieve profiles, and UpdateAccessProfile to modify one.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/CreateAccessProfile` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni create-access-profile`
- boto3: `create_access_profile` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:CreateAccessProfile`, `cloudwatch:TagResource`

Request (`CreateAccessProfileInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `spaceId` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique ID of the space to create the profile in. |
| `name` | string | yes | length 1..256; pattern `^[a-zA-Z0-9 _.:/=+@-]+$` | A name that identifies the access profile. |
| `description` | string | no | length ..1024 | An optional description of the access profile. |
| `tags` | map<string, string> | no | length ..50 | The tags to associate with the access profile. |
| `clientToken` | string | no | length 1..64; pattern `^[!-~]+$` | Idempotency token for safe retries. Repeated requests with the same token return the original result instead of creating a duplicate. |

Response (`CreateAccessProfileOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `accessProfile` | [AccessProfile](shapes-1.md#accessprofile) |  | The access profile. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateAlert`

- Creates a new alert within a space. Use GetAlert and ListAlerts to retrieve alerts, UpdateAlert to modify one, and DeleteAlert to remove it.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/CreateAlert` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni create-alert`
- boto3: `create_alert` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:CreateAlert`

Request (`CreateAlertInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `spaceId` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique ID of the space to create the alert in. |
| `profileId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | The ID of the access profile the alert uses to evaluate its query and execute notifications. The caller supplies it: there is no managed alert profile, and the service does not pick one on the caller's behalf. |
| `name` | string | yes | length 1..256; pattern `^[a-zA-Z0-9_.@~()-]+$` | Alert name, for display. Max 256 (the AlarmName budget). Not the alert's identity: the backend mints a separate uuid as the {@link AlertId}, so the name need not be unique within a space and addressing an alert never depends on it. UpdateAlert accepts a new name to rename the alert. |
| `description` | string | no | length ..1024 | An optional description of the alert. |
| `rule` | [Rule](shapes-2.md#rule) | yes |  | The rule that defines how the alert is evaluated. |
| `notificationsEnabled` | boolean | no |  | Whether actions (notifications) are enabled for this alert. Defaults to true when omitted. |
| `tags` | map<string, string> | no | length ..50 | The tags to associate with the alert. |
| `notificationRules` | list<[NotificationRule](shapes-1.md#notificationrule)> | no | length 0..5 | The notification rules that determine when and where notifications are sent. |
| `clientToken` | string | no | length 1..64; pattern `^[\u0021-\u007E]+$` | Idempotency token for safe retries. Retrying with the same token within the idempotency window returns the original alert instead of creating a duplicate. |

Response (`CreateAlertOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `alertArn` | string | length 1..2048; pattern `^arn:.+$` | Deprecated. Use `alert.alertArn`, which carries the same value. Kept so an existing caller keeps working while it moves to `alert`. |
| `alert` | [Alert](shapes-2.md#alert) |  | The alert that was created. The same `Alert` shape GetAlert returns, so a caller need not read the alert back to learn its timestamps or its minted alert id. {@code alert.state} is absent here — see the `state` member of `Alert`. Every other member is populated exactly as GetAlert populates it. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `CreateAlert`, lines 3531-3597 of the model file, verbatim): Create an alert on the number of matching rows

```json
          {
            "title": "Create an alert on the number of matching rows",
            "documentation": "The following example creates an alert whose threshold is compared against how many rows the query returns, rather than a value within them. COUNT_OF_RESULTS takes no thresholdField. Notifications are created disabled, so the alert evaluates and records state without sending anything, and an empty result set is treated as OK rather than as missing data. Payloads are shown as JSON; on the wire they are CBOR-encoded.",
            "input": {
              "spaceId": "a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d",
              "profileId": "analyst-readonly",
              "name": "service-checkout-5xx-responses",
              "description": "Counts checkout responses that returned a server error.",
              "rule": {
                "telemetryRule": {
                  "query": {
                    "language": "SQL",
                    "expression": "SELECT * FROM \"logs.default\" WHERE resource['attributes']['service.name'] = 'checkout' AND attributes['http.response.status_code'] >= 500"
                  },
                  "condition": {
                    "thresholdMode": "COUNT_OF_RESULTS",
                    "comparator": "GT",
                    "warningThreshold": 10.0,
                    "criticalThreshold": 50.0
                  },
                  "evaluation": {
                    "intervalSeconds": 60,
                    "pendingDurationSeconds": 120
                  },
                  "noData": {
                    "treatAs": "OK"
                  }
                }
              },
              "notificationsEnabled": false
            },
            "output": {
              "alert": {
                "name": "service-checkout-5xx-responses",
                "alertId": "d4e5f6a78b9c4d0e9f1a2b3c4d5e6f70",
                "description": "Counts checkout responses that returned a server error.",
                "accountId": "123456789012",
                "spaceId": "a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d",
                "profileId": "analyst-readonly",
                "rule": {
                  "telemetryRule": {
                    "query": {
                      "language": "SQL",
                      "expression": "SELECT * FROM \"logs.default\" WHERE resource['attributes']['service.name'] = 'checkout' AND attributes['http.response.status_code'] >= 500"
                    },
                    "condition": {
                      "thresholdMode": "COUNT_OF_RESULTS",
                      "comparator": "GT",
                      "warningThreshold": 10.0,
                      "criticalThreshold": 50.0
                    },
                    "evaluation": {
                      "intervalSeconds": 60,
                      "pendingDurationSeconds": 120
                    },
                    "noData": {
                      "treatAs": "OK"
                    }
                  }
                },
                "notificationStatus": "DISABLED",
                "createdAt": "2026-09-16T14:22:31Z",
                "updatedAt": "2026-09-16T14:22:31Z",
                "alertArn": "arn:aws:cloudwatch:us-east-1:123456789012:alert/d4e5f6a78b9c4d0e9f1a2b3c4d5e6f70"
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `CreateAlert`, lines 3598-3693 of the model file, verbatim): Create an alert from a PromQL query

```json
          {
            "title": "Create an alert from a PromQL query",
            "documentation": "The following example creates an alert from a PromQL expression instead of SQL. A PromQL rule compares against the series value, which is carried as the `value` field, so the condition is FIELD_VALUE with thresholdField set to `value`. Notifications go to an Amazon SNS topic, whose ARN is the topic itself rather than an integration. Payloads are shown as JSON; on the wire they are CBOR-encoded.",
            "input": {
              "spaceId": "a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d",
              "profileId": "analyst-readonly",
              "name": "checkout-error-rate-promql",
              "description": "Alerts on the checkout server error rate over a five-minute window.",
              "rule": {
                "telemetryRule": {
                  "query": {
                    "language": "PROMQL",
                    "expression": "sum by (service_name) (rate(http_server_errors_total{service_name=\"checkout\"}[5m]))"
                  },
                  "condition": {
                    "thresholdMode": "FIELD_VALUE",
                    "thresholdField": "value",
                    "comparator": "GT",
                    "warningThreshold": 0.05,
                    "criticalThreshold": 0.1
                  },
                  "evaluation": {
                    "intervalSeconds": 300,
                    "pendingDurationSeconds": 300
                  },
                  "noData": {
                    "treatAs": "NODATA"
                  }
                }
              },
              "notificationRules": [
                {
                  "trigger": {
                    "stateValues": [
                      "WARNING",
                      "CRITICAL"
                    ]
                  },
                  "target": {
                    "type": "sns",
                    "arn": "arn:aws:sns:us-east-1:123456789012:checkout-oncall"
                  }
                }
              ]
            },
            "output": {
              "alert": {
                "name": "checkout-error-rate-promql",
                "alertId": "e5f6a78b9c0d4e1f8a2b3c4d5e6f7081",
                "description": "Alerts on the checkout server error rate over a five-minute window.",
                "accountId": "123456789012",
                "spaceId": "a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d",
                "profileId": "analyst-readonly",
                "rule": {
                  "telemetryRule": {
                    "query": {
                      "language": "PROMQL",
                      "expression": "sum by (service_name) (rate(http_server_errors_total{service_name=\"checkout\"}[5m]))"
                    },
                    "condition": {
                      "thresholdMode": "FIELD_VALUE",
                      "thresholdField": "value",
                      "comparator": "GT",
                      "warningThreshold": 0.05,
                      "criticalThreshold": 0.1
                    },
                    "evaluation": {
                      "intervalSeconds": 300,
                      "pendingDurationSeconds": 300
                    },
                    "noData": {
                      "treatAs": "NODATA"
                    }
                  }
                },
                "notificationStatus": "ENABLED",
                "notificationRules": [
                  {
                    "trigger": {
                      "stateValues": [
                        "WARNING",
                        "CRITICAL"
                      ]
                    },
                    "target": {
                      "type": "sns",
                      "arn": "arn:aws:sns:us-east-1:123456789012:checkout-oncall"
                    }
                  }
                ],
                "createdAt": "2026-09-16T14:22:31Z",
                "updatedAt": "2026-09-16T14:22:31Z",
                "alertArn": "arn:aws:cloudwatch:us-east-1:123456789012:alert/e5f6a78b9c0d4e1f8a2b3c4d5e6f7081"
              }
            }
          }
```

### `CreateDomain`

- Creates a domain with identity provider configuration. Use GetDomain to retrieve the domain, UpdateDomain to change its configuration, and CreateSpace to add spaces within it.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/CreateDomain` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni create-domain`
- boto3: `create_domain` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:CreateDomain`, `cloudwatch:TagResource`

Request (`CreateDomainInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 3..63; pattern `^[a-z0-9]+(-[a-z0-9]+)*$` | A name that identifies the domain. Must be 3-63 characters: lowercase letters, numbers, and hyphens. It must begin and end with a letter or number and cannot contain consecutive hyphens. |
| `identityProviders` | list<[IdentityProvider](shapes-1.md#identityprovider)> | yes | length 1..2 | The identity providers to configure for the domain. |
| `identityProviderConfiguration` | [IdentityProviderConfiguration](shapes-1.md#identityproviderconfiguration) | no |  | Identity provider configuration for the domain. |
| `tags` | map<string, string> | no | length ..50 | The tags to associate with the domain. |
| `clientToken` | string | no | length 1..64; pattern `^[!-~]+$` | Idempotency token for safe retries. Repeated requests with the same token return the original result instead of creating a duplicate. |

Response (`CreateDomainOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `domain` | [Domain](shapes-1.md#domain) |  | The details of the created domain. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateDomainAccessGrantForOrganization`

- Creates an AccessGrant that authorizes a principal to administer an organization domain.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/CreateDomainAccessGrantForOrganization` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni create-domain-access-grant-for-organization`
- boto3: `create_domain_access_grant_for_organization` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:CreateDomainAccessGrantForOrganization`, `cloudwatch:TagResource`

Request (`CreateDomainAccessGrantForOrganizationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | yes | pattern `^d-[0-9a-z]{1,25}$` | The ID of the organization domain to create the grant on. |
| `name` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | A name that identifies the access grant. |
| `principal` | [OrganizationAccessGrantPrincipal](shapes-1.md#organizationaccessgrantprincipal) | yes |  | The principal receiving the grant. |
| `permission` | [OrganizationGrantPermission](shapes-1.md#organizationgrantpermission) | yes |  | The permission to grant. |
| `tags` | map<string, string> | no | length ..50 | The tags to associate with the access grant. |
| `clientToken` | string | no | length 1..64; pattern `^[!-~]+$` | Idempotency token for safe retries. Repeated requests with the same token return the original result instead of creating a duplicate. |

Response (`CreateDomainAccessGrantForOrganizationOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `accessGrant` | [OrganizationAccessGrant](shapes-1.md#organizationaccessgrant) |  | The details of the created organization access grant. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateDomainForOrganization`

- Creates an organization-scoped domain for the caller's AWS Organization. Only the organization's management account can call this operation.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/CreateDomainForOrganization` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni create-domain-for-organization`
- boto3: `create_domain_for_organization` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:CreateDomainForOrganization`, `cloudwatch:TagResource`, `iam:PassRole`

Request (`CreateDomainForOrganizationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 3..63; pattern `^[a-z0-9]+(-[a-z0-9]+)*$` | A name that identifies the organization domain. Must be 3-63 characters: lowercase letters, numbers, and hyphens. It must begin and end with a letter or number and cannot contain consecutive hyphens. |
| `identityProviders` | list<[IdentityProvider](shapes-1.md#identityprovider)> | yes | length 1..2 | The identity providers to configure for the domain. |
| `identityProviderConfiguration` | [IdentityProviderConfiguration](shapes-1.md#identityproviderconfiguration) | no |  | Identity provider configuration for the domain. |
| `domainAccessRoleArn` | string | yes | length 20..2048; pattern `^arn:aws[a-zA-Z-]*:iam::[0-9]{12}:role/.+$` | The ARN of an IAM role in the management account used for domain access. You must create this role, and its trust policy must allow the service principal to assume it. |
| `tags` | map<string, string> | no | length ..50 | The tags to associate with the domain. |
| `clientToken` | string | no | length 1..64; pattern `^[!-~]+$` | Idempotency token for safe retries. Repeated requests with the same token return the original result instead of creating a duplicate. |

Response (`CreateDomainForOrganizationOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `organizationDomain` | [OrganizationDomain](shapes-1.md#organizationdomain) |  | The details of the created organization domain. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateExperiment`

- Creates an experiment. An experiment defines the target its runs are tested against and the configuration for its type; each run specifies the dataset it tests and the evaluators it is scored with. The name, description, and configuration can be changed later, but the target and type cannot. Use GetExperiment to retrieve the experiment, ListExperiments to enumerate experiments, UpdateExperiment to modify it, and DeleteExperiment to remove it.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/CreateExperiment` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni create-experiment`
- boto3: `create_experiment` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:CreateExperiment`
- Idempotent

Request (`CreateExperimentInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clientToken` | string | no | length 1..64; pattern `^[!-~]+$` | Idempotency token for safe retries. Repeated requests with the same token return the original result instead of creating a second experiment. |
| `name` | string | no | length 1..256; pattern `^[^\p{C}]*$` | The name of the experiment. |
| `description` | string | no | length 0..1024; pattern `^[^\p{C}]*$`; sensitive | An optional description of the experiment. Up to 1,024 characters, with no control characters. |
| `target` | [ExperimentTarget](shapes-2.md#experimenttarget) | yes |  | The target that the experiment tests, including its service name, environment, and definition. Cannot be changed after the experiment is created. |
| `experimentType` | [ExperimentType](shapes-1.md#experimenttype) | yes |  | The type of the experiment. Cannot be changed after the experiment is created. |
| `experimentConfig` | [ExperimentConfig](shapes-1.md#experimentconfig) | yes |  | The configuration for the experiment's type. Its member must match experimentType: a DATASET experiment takes experimentConfig.dataset. The caller must have iam:PassRole on the execution role, the role must be assumable, and the results log group must exist and use the Standard log class. |
| `tags` | map<string, string> | no | length ..50 | The tags to associate with the experiment. Tag keys that begin with the reserved `aws:` prefix are rejected with a ValidationException. |

Response (`CreateExperimentOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `experiment` | [ExperimentDetails](shapes-3.md#experimentdetails) |  | The details of the created experiment. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateIntegration`

- Creates an integration with a third-party provider. Returns the integration identifier and its initial status; when the provider requires interactive consent, an authorization URL is returned for the user to complete setup.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/CreateIntegration` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni create-integration`
- boto3: `create_integration` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:CreateIntegration`, `cloudwatch:TagResource`, `iam:PassRole`
- Idempotent

Request (`CreateIntegrationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `integrationType` | [IntegrationType](shapes-1.md#integrationtype) | yes |  | The type of third-party provider to integrate with. |
| `name` | string | yes | length 1..256 | The name for the new integration; unique within the account. |
| `credential` | [IntegrationCredential](shapes-1.md#integrationcredential) | no |  | The credential used to authenticate with the third-party provider. |
| `integrationAttributes` | map<string, string> | no | length ..50 | Provider-specific attributes to associate with the integration. |
| `roleArn` | string | no |  | The Amazon Resource Name of the IAM role assumed to access the integration. |
| `tags` | map<string, string> | no | length ..50 | Tags to apply to the integration at creation time (Tagris tag-on-create). |
| `clientToken` | string | no | length 1..64; pattern `^[!-~]+$` | Idempotency token for safe retries. Retrying with the same token returns the original integration instead of creating a duplicate. |

Response (`CreateIntegrationOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `integration` | [Integration](shapes-2.md#integration) |  | The details of the created integration. This is the same object returned by GetIntegration and UpdateIntegration. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateLookup`

- Creates a lookup table from CSV content. A lookup table is a named set of rows that telemetry queries can join against. Every column is stored as a string. Lookup table names must be unique within the account and Region.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/CreateLookup` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni create-lookup`
- boto3: `create_lookup` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:CreateLookup`

Request (`CreateLookupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..128; pattern `^[a-z_][a-z0-9_]*$` | The name of the lookup table. Lookup table names must be unique within the account and Region. |
| `description` | string | no | length ..1024 | A description of the lookup table. An empty string is equivalent to omitting this field: the table is created with no description. |
| `body` | string | no | length 1..10485760; sensitive | The CSV content of the lookup table. Exactly one of body and queryId must be specified. |
| `queryId` | string | no | length 1..256 | The identifier of a query whose results become the lookup table's content. |
| `kmsKeyArn` | string | no | pattern `^arn:aws[a-zA-Z-]*:kms:[a-z0-9-]+:[0-9]{12}:key/(mrk-)?[a-f0-9-]+$` | The ARN of a customer managed KMS key used to encrypt the lookup table's content. |
| `tags` | map<string, string> | no | length ..50 | Resource tags. |
| `clientToken` | string | no | length 1..64; pattern `^[!-~]+$` | Idempotency token for safe retries. Retrying with the same token returns the original lookup table instead of creating a duplicate. |

Response (`CreateLookupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `arn` | string | length 1..2048; pattern `^arn:.+$` | The ARN of the lookup table. |
| `createdAt` | timestamp |  | The timestamp when the lookup table was created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateOmniDashboard`

- Creates a new dashboard within a space. Use GetOmniDashboard and ListOmniDashboards to retrieve dashboards, UpdateOmniDashboard to modify one, and DeleteOmniDashboard to remove it.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/CreateOmniDashboard` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni create-omni-dashboard`
- boto3: `create_omni_dashboard` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:CreateOmniDashboard`, `cloudwatch:TagResource`

Request (`CreateOmniDashboardInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `spaceId` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique ID of the space to create the dashboard in. |
| `name` | string | yes | length 1..256; pattern `^[a-zA-Z0-9_.@~()-]+$` | A name that identifies the dashboard. |
| `body` | string | yes | length 1..1048576 | The dashboard definition, as a JSON document. Maximum 1 MiB. |
| `description` | string | no | length 1..1024 | An optional description of the dashboard. |
| `tags` | map<string, string> | no | length ..50 | The tags to associate with the dashboard. |
| `clientToken` | string | no | length 1..64; pattern `^[!-~]+$` | Idempotency token for safe retries. Repeated requests with the same token return the original result instead of creating a duplicate. |

Response (`CreateOmniDashboardOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `omniDashboard` | [OmniDashboard](shapes-1.md#omnidashboard) |  | The dashboard. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateOmniSlo`

- Creates a service level objective (SLO) within a space. The SLO measures a service against a reliability target over a time window.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/CreateOmniSlo` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni create-omni-slo`
- boto3: `create_omni_slo` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:CreateOmniSlo`

Request (`CreateOmniSloInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `spaceId` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique ID of the space to create the SLO in. |
| `name` | string | yes | length 1..256; pattern `^[a-zA-Z0-9_.@~()-]+$` | The display name of the SLO. Not unique within a space; the sloId returned in the response identifies the SLO. |
| `description` | string | no | length 0..1024; pattern `^[\p{L}\p{N} _.,:/=+\-@%~()]*$` | An optional description of the SLO. |
| `serviceAttributes` | [SloServiceAttributes](shapes-2.md#sloserviceattributes) | yes |  | The service the SLO is about. Descriptive only: it is not checked against the SLI and never used for authorization. |
| `sli` | [Sli](shapes-2.md#sli) | yes |  | What the SLO measures. |
| `objective` | [SloObjective](shapes-2.md#sloobjective) | yes |  | The reliability target, the warning threshold and the window the target is measured over. |
| `tags` | map<string, string> | no | length ..50 | The tags to associate with the SLO. |
| `clientToken` | string | no | length 1..64; pattern `^[!-~]+$` | Idempotency token for safe retries. Retrying with the same token returns the original SLO instead of creating a duplicate. |

Response (`CreateOmniSloOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `slo` | [OmniSlo](shapes-2.md#omnislo) |  | The SLO that was created, in the same shape GetOmniSlo returns. The state is absent, because a new SLO has not been evaluated yet. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `CreateOmniSlo`, lines 4923-4995 of the model file, verbatim): Create a time-slice SLO over a calendar week

```json
          {
            "title": "Create a time-slice SLO over a calendar week",
            "documentation": "The following example creates an SLO that judges each 1-minute period good when its p99 latency is at most 300 milliseconds, with a target of 99.9 percent of periods in each calendar week, starting on Monday in the America/New_York time zone. The error budget is counted in periods and restarts at each week boundary. No warning ratio is set, so the SLO is never in the WARNING state. A new SLO has not been evaluated yet, so the response has no state. Payloads are shown as JSON; on the wire they are CBOR-encoded.",
            "input": {
              "spaceId": "a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d",
              "name": "checkout-api-latency-p99",
              "serviceAttributes": {
                "serviceName": "checkout-api",
                "deploymentEnvironmentName": "prod"
              },
              "sli": {
                "periods": {
                  "periodMinutes": 1,
                  "query": {
                    "language": "PROMQL",
                    "expression": "histogram_quantile(0.99, sum by (le) (rate({\"http.server.request.duration_bucket\", \"service.name\"=\"checkout-api\"}[$__interval])))"
                  },
                  "good": {
                    "comparator": "LTE",
                    "threshold": 0.3
                  }
                }
              },
              "objective": {
                "target": 99.9,
                "timeWindow": {
                  "calendar": {
                    "unit": "WEEK",
                    "weekStartDay": "MONDAY",
                    "timeZone": "America/New_York"
                  }
                }
              }
            },
            "output": {
              "slo": {
                "name": "checkout-api-latency-p99",
                "sloId": "7a6b5c4d3e2f41a0b9c8d7e6f5a4b3c2",
                "accountId": "123456789012",
                "spaceId": "a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d",
                "serviceAttributes": {
                  "serviceName": "checkout-api",
                  "deploymentEnvironmentName": "prod"
                },
                "sli": {
                  "periods": {
                    "periodMinutes": 1,
                    "query": {
                      "language": "PROMQL",
                      "expression": "histogram_quantile(0.99, sum by (le) (rate({\"http.server.request.duration_bucket\", \"service.name\"=\"checkout-api\"}[$__interval])))"
                    },
                    "good": {
                      "comparator": "LTE",
                      "threshold": 0.3
                    }
                  }
                },
                "objective": {
                  "target": 99.9,
                  "timeWindow": {
                    "calendar": {
                      "unit": "WEEK",
                      "weekStartDay": "MONDAY",
                      "timeZone": "America/New_York"
                    }
                  }
                },
                "revision": 1,
                "updatedAt": "2026-11-02T09:20:05Z",
                "sloArn": "arn:aws:cloudwatch:us-east-1:123456789012:omni-slo/7a6b5c4d3e2f41a0b9c8d7e6f5a4b3c2"
              }
            }
          }
```

### `CreateOneTimeDeepLinkCode`

- Generates a one-time code for deep-link authentication. Direct the user's browser to the returned deepLinkUrl before it expires. The code is exchanged for an authenticated, domain-scoped session and can be used only once.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/CreateOneTimeDeepLinkCode` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni create-one-time-deep-link-code`
- boto3: `create_one_time_deep_link_code` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:CreateOneTimeDeepLinkCode`

Request (`CreateOneTimeDeepLinkCodeInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | yes | pattern `^d-[0-9a-z]{1,25}$` | The ID of the domain to generate the code for. |
| `ttlSeconds` | integer | no | range 60..600 | How long the code remains valid, in seconds. Defaults to 300. |
| `redirectUrl` | string | no |  | The URL to redirect to after the deep-link code is used. Must be an HTTPS URL in the domain with a path of /auth/callback, and cannot include a query string or fragment. If omitted, no redirect is applied. |

Response (`CreateOneTimeDeepLinkCodeOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `code` | string | sensitive | The one-time deep-link code. |
| `deepLinkUrl` | string | sensitive | The deep-link URL containing the one-time code. |
| `expiresAt` | timestamp |  | The timestamp when the code expires. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `CreateOneTimeDeepLinkCode`, lines 5107-5120 of the model file, verbatim): Create a one-time deep-link code

```json
          {
            "title": "Create a one-time deep-link code",
            "documentation": "The following example creates a one-time deep-link code for a domain that remains valid for 300 seconds and, once used, redirects the browser to the domain's /auth/callback path. Direct the user's browser to the returned deepLinkUrl before it expires; the code can be used only once. Payloads are shown as JSON; on the wire they are CBOR-encoded.",
            "input": {
              "domainId": "d-1a2b3c4d5e",
              "ttlSeconds": 300,
              "redirectUrl": "https://d-1a2b3c4d5e.cloudwatch-omni.global.app.aws/auth/callback"
            },
            "output": {
              "code": "dlc-EXAMPLE1234567890",
              "deepLinkUrl": "https://d-1a2b3c4d5e.cloudwatch-omni.global.app.aws/deeplink?code=EXAMPLE1234567890",
              "expiresAt": "2026-09-16T14:27:31Z"
            }
          }
```

### `CreateProvisioningRolesForOrganization`

- Creates the IAM roles that an organization member account needs before a space can be set up in it: the provisioning role, the space data access role, and the dataset integration role. It also creates an AgentCore evaluation role when `agentCoreEvaluationRoleConfiguration` is set. The provisioning role is reused when it already exists in the target account. The other roles are created once per `clientToken`: retrying with the same token and input returns the same roles. The caller must be the organization's management account or a delegated administrator with an access grant on the organization domain. The target account must be an active member of the same organization as the domain, and must not be the management account. Fails with ServiceQuotaExceededException when the target member account already has the maximum number of roles of a type the call creates, or has reached an IAM quota.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/CreateProvisioningRolesForOrganization` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni create-provisioning-roles-for-organization`
- boto3: `create_provisioning_roles_for_organization` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:CreateProvisioningRolesForOrganization`
- Idempotent

Request (`CreateProvisioningRolesForOrganizationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | yes | pattern `^d-[0-9a-z]{1,25}$` | The ID of the organization domain. |
| `targetAccountId` | string | yes | length 12..12; pattern `^[0-9]{12}$` | The ID of the member account to create the roles in. |
| `spaceDataAccessRoleConfiguration` | [SpaceDataAccessRoleConfiguration](shapes-2.md#spacedataaccessroleconfiguration) | no |  | Settings for the space data access role, which is always created. Omit for the default: only CloudWatchOmniSpaceAccessPolicy is attached. |
| `agentCoreEvaluationRoleConfiguration` | [AgentCoreEvaluationRoleConfiguration](shapes-1.md#agentcoreevaluationroleconfiguration) | no |  | Settings for the AgentCore evaluation role. Omit this to create none. |
| `clientToken` | string | no | length 1..64; pattern `^[!-~]+$` | A unique token that makes retries create a single set of roles. Reusing a token with different input is an error. A concurrent request with the same token returns a ConflictException and can be retried. |

Response (`CreateProvisioningRolesForOrganizationOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `provisioningRole` | [ProvisioningRole](shapes-2.md#provisioningrole) |  | The provisioning role in the target account. |
| `spaceDataAccessRole` | [SpaceDataAccessRole](shapes-2.md#spacedataaccessrole) |  | The space data access role in the target account. |
| `datasetIntegrationRole` | [DatasetIntegrationRole](shapes-1.md#datasetintegrationrole) |  | The dataset integration role in the target account. |
| `agentCoreEvaluationRole` | [AgentCoreEvaluationRole](shapes-1.md#agentcoreevaluationrole) |  | The AgentCore evaluation role in the target account, for the service's Region. Present only when `agentCoreEvaluationRoleConfiguration` is set. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `CreateProvisioningRolesForOrganization`, lines 5221-5250 of the model file, verbatim): Create the default provisioning role and other roles required to set up an Omni space and enable dataset forwarding in a member account

```json
          {
            "title": "Create the default provisioning role and other roles required to set up an Omni space and enable dataset forwarding in a member account",
            "documentation": "The following example creates the provisioning role, the space data access role, the dataset integration role, and an AgentCore evaluation role in an organization member account. CloudWatchOmniSpaceAccessPolicy is always attached to the space data access role and is not configurable; the example also attaches the optional model inference, DevOps agent, and AWS integration policies to it. Payloads are shown as JSON; on the wire they are CBOR-encoded.",
            "input": {
              "domainId": "d-1a2b3c4d5e",
              "targetAccountId": "123456789012",
              "spaceDataAccessRoleConfiguration": {
                "includePolicies": [
                  "MODEL_INFERENCE",
                  "DEVOPS_AGENT",
                  "AWS_INTEGRATION"
                ]
              },
              "agentCoreEvaluationRoleConfiguration": {}
            },
            "output": {
              "provisioningRole": {
                "arn": "arn:aws:iam::123456789012:role/service-role/CloudWatchOmniProvisioningRole"
              },
              "spaceDataAccessRole": {
                "arn": "arn:aws:iam::123456789012:role/service-role/CloudWatchOmniSpaceDataAccessRole-Org-1767225600123"
              },
              "datasetIntegrationRole": {
                "arn": "arn:aws:iam::123456789012:role/service-role/CloudWatchOmniDatasetIntegrationRole-Org-1767225600123"
              },
              "agentCoreEvaluationRole": {
                "arn": "arn:aws:iam::123456789012:role/service-role/AgentCoreEvaluationRole-Org-us-east-1-1767225600123"
              }
            }
          }
```

### `CreateSpace`

- Creates a space in a domain. Use GetSpace to retrieve the space, ListSpaces to enumerate spaces, UpdateSpace to modify it, and DeleteSpace to remove it.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/CreateSpace` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni create-space`
- boto3: `create_space` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:CreateSpace`, `cloudwatch:TagResource`, `iam:PassRole`

Request (`CreateSpaceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 3..64; pattern `^[a-z0-9]+(-[a-z0-9]+)*$` | A name that identifies the space. Must be 3-64 characters: lowercase letters, numbers, and hyphens. It must begin and end with a letter or number and cannot contain consecutive hyphens. |
| `domainId` | string | yes | pattern `^d-[0-9a-z]{1,25}$` | The ID of the domain to create the space in. |
| `identityCenterConfiguration` | [SpaceIdentityCenterConfiguration](shapes-2.md#spaceidentitycenterconfiguration) | no |  | Identity Center settings for this space. Omit to use the space's Region. |
| `dataAccessRoleArn` | string | yes | length 1..2048; pattern `^arn:.+$` | The ARN of the IAM role used for data access. The role must be in the caller's account. |
| `agentCoreEvaluationRoleArn` | string | no | length 1..2048; pattern `^arn:.+$` | The ARN of the IAM role used by AgentCore online evaluation. Must be in the caller's account. Omit if the space does not use AgentCore online evaluation. |
| `encryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | no |  | How to encrypt the space's data at rest. Omit for service owned encryption, which is equivalent to passing `encryptionStrategy` AWS_OWNED. |
| `tags` | map<string, string> | no | length ..50 | The tags to associate with the space. |
| `clientToken` | string | no | length 1..64; pattern `^[!-~]+$` | Idempotency token for safe retries. Repeated requests with the same token return the original result instead of creating a duplicate. |

Response (`CreateSpaceOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `space` | [Space](shapes-2.md#space) |  | The details of the created space. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateView`

- Creates a new SQL view. A view is a named, reusable SQL query that can be referenced from telemetry queries. View names must be unique within the account and region. Only USER views can be created — MANAGED views are provisioned by AWS.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/CreateView` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni create-view`
- boto3: `create_view` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:CreateView`, `cloudwatch:TagResource`

Request (`CreateViewRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 6..256; pattern `^view\.[a-z0-9][a-z0-9._-]{0,250}$` | The name of the view. Must begin with the "view." prefix. View names must be unique within the account and region. |
| `definition` | string | yes | length 1..10000 | The SQL query that defines the view. |
| `description` | string | no | length ..1024 | A description of the view. |
| `tags` | map<string, string> | no | length ..50 | Resource tags. |
| `clientToken` | string | no | length 1..64; pattern `^[!-~]+$` | Idempotency token for safe retries. Retrying with the same token returns the original view instead of creating a duplicate. |

Response (`CreateViewResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `name` | string |  | The name of the view. |
| `type` | [ViewType](shapes-3.md#viewtype) |  | The ownership category of the view. |
| `description` | string |  | The description of the view. |
| `definition` | string |  | The SQL query that defines the view. |
| `createdAt` | timestamp |  | The timestamp when the view was created. |
| `updatedAt` | timestamp |  | The timestamp when the view was last updated. |
| `arn` | string |  | The ARN of the view. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteAccessGrant`

- Removes an existing AccessGrant, revoking the access it granted. A service-managed grant cannot be deleted.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/DeleteAccessGrant` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni delete-access-grant`
- boto3: `delete_access_grant` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:DeleteAccessGrant`
- Idempotent

Request (`DeleteAccessGrantInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `grantId` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the access grant to delete. |

Response (`DeleteAccessGrantOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `DeleteAccessGrant`, lines 5888-5895 of the model file, verbatim): Delete an access grant

```json
          {
            "title": "Delete an access grant",
            "documentation": "The following example deletes an access grant by ID, revoking the access it granted. Payloads are shown as JSON; on the wire they are CBOR-encoded.",
            "input": {
              "grantId": "7f3e9d21-4c8b-4f6a-b1d2-3e4f5a6b7c8d"
            },
            "output": {}
          }
```

### `DeleteAccessProfile`

- Removes an access profile. An access profile cannot be deleted while access grants reference it.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/DeleteAccessProfile` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni delete-access-profile`
- boto3: `delete_access_profile` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:DeleteAccessProfile`
- Idempotent

Request (`DeleteAccessProfileInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `spaceId` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique ID of the space. |
| `profileId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | The unique ID of the access profile to delete. |

Response (`DeleteAccessProfileOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `DeleteAccessProfile`, lines 5953-5961 of the model file, verbatim): Delete an access profile

```json
          {
            "title": "Delete an access profile",
            "documentation": "The following example deletes an access profile from a space. An access profile cannot be deleted while access grants reference it. Payloads are shown as JSON; on the wire they are CBOR-encoded.",
            "input": {
              "spaceId": "a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d",
              "profileId": "analyst-readonly"
            },
            "output": {}
          }
```

### `DeleteAlert`

- Deletes an alert by its identifier. Idempotent: deleting an alert that has already been removed succeeds without error.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/DeleteAlert` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni delete-alert`
- boto3: `delete_alert` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:DeleteAlert`
- Idempotent

Request (`DeleteAlertInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `spaceId` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique ID of the space. |
| `alertId` | string | yes | length 32..32; pattern `^[0-9a-f]{32}$` | The alert to delete. |

Response (`DeleteAlertOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `DeleteAlert`, lines 6023-6031 of the model file, verbatim): Delete an alert

```json
          {
            "title": "Delete an alert",
            "documentation": "The following example removes an alert from a space. Deleting an alert that has already been removed succeeds without error. Payloads are shown as JSON; on the wire they are CBOR-encoded.",
            "input": {
              "spaceId": "a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d",
              "alertId": "c3d4e5f67a8b4c9d8e0f1a2b3c4d5e6f"
            },
            "output": {}
          }
```

### `DeleteDomain`

- Removes a domain and all of its resources. Call this operation in the Region where the domain was created. A domain cannot be deleted while it contains spaces.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/DeleteDomain` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni delete-domain`
- boto3: `delete_domain` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:DeleteDomain`
- Idempotent

Request (`DeleteDomainInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | yes | pattern `^d-[0-9a-z]{1,25}$` | The unique ID of the domain to delete. |

Response (`DeleteDomainOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `DeleteDomain`, lines 6096-6103 of the model file, verbatim): Delete a domain

```json
          {
            "title": "Delete a domain",
            "documentation": "The following example deletes a domain in the Region where it was created. The domain must not contain any spaces. A successful response returns an empty body. Payloads are shown as JSON; on the wire they are CBOR-encoded.",
            "input": {
              "domainId": "d-1a2b3c4d5e"
            },
            "output": {}
          }
```

### `DeleteDomainAccessGrantForOrganization`

- Removes an existing organization access grant, revoking the access it granted. A service-managed grant cannot be deleted.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/DeleteDomainAccessGrantForOrganization` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni delete-domain-access-grant-for-organization`
- boto3: `delete_domain_access_grant_for_organization` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:DeleteDomainAccessGrantForOrganization`
- Idempotent

Request (`DeleteDomainAccessGrantForOrganizationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `grantId` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the access grant to delete. |

Response (`DeleteDomainAccessGrantForOrganizationOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `DeleteDomainAccessGrantForOrganization`, lines 6139-6146 of the model file, verbatim): Delete an organization domain access grant

```json
          {
            "title": "Delete an organization domain access grant",
            "documentation": "The following example deletes an organization domain access grant by ID, revoking the access it granted. Payloads are shown as JSON; on the wire they are CBOR-encoded.",
            "input": {
              "grantId": "7f3e9d21-4c8b-4f6a-b1d2-3e4f5a6b7c8d"
            },
            "output": {}
          }
```

### `DeleteDomainForOrganization`

- Removes an organization domain and all of its resources. Call this operation in the Region where the domain was created. A domain cannot be deleted while it contains spaces.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/DeleteDomainForOrganization` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni delete-domain-for-organization`
- boto3: `delete_domain_for_organization` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:DeleteDomainForOrganization`
- Idempotent

Request (`DeleteDomainForOrganizationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | yes | pattern `^d-[0-9a-z]{1,25}$` | The ID of the organization domain to delete. |

Response (`DeleteDomainForOrganizationOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `DeleteDomainForOrganization`, lines 6204-6211 of the model file, verbatim): Delete an organization domain

```json
          {
            "title": "Delete an organization domain",
            "documentation": "The following example deletes an organization domain in the Region where it was created. The domain must not contain any spaces. A successful response returns an empty body. Payloads are shown as JSON; on the wire they are CBOR-encoded.",
            "input": {
              "domainId": "d-9z8y7x6w5v"
            },
            "output": {}
          }
```

### `DeleteExperiment`

- Deletes an experiment and its runs. The runs' stored results and cases are also deleted; records in the caller's log group are kept. Fails with a ConflictException while a run is RUNNING or STOPPING; stop the runs first. Deleting an experiment that does not exist or was already deleted succeeds. A large experiment can take more than one call: while the delete is still in progress, the call fails with a ConflictException (DELETE_IN_PROGRESS), and repeating the call continues it.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/DeleteExperiment` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni delete-experiment`
- boto3: `delete_experiment` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:DeleteExperiment`
- Idempotent

Request (`DeleteExperimentInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `experimentId` | string | yes | length 30..30; pattern `^exp-[0-9A-Z]{26}$` | The ID of the experiment to delete. |

Response (`DeleteExperimentOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `DeleteExperiment`, lines 6288-6295 of the model file, verbatim): Delete an experiment

```json
          {
            "title": "Delete an experiment",
            "documentation": "The following example deletes an experiment that has no RUNNING or STOPPING runs. The response is empty. Payloads are shown as JSON; on the wire they are CBOR-encoded.",
            "input": {
              "experimentId": "exp-01JC8Z5V7Q3M9K2T4R6W8Y0ABC"
            },
            "output": {}
          }
```

### `DeleteExperimentRun`

- Deletes a run that has ended. Also deletes the run's stored results and cases, and the live control run of a target run. Records in the experiment's results log group, in the log stream {experimentId}/{runId}, are kept, so a deleted run's ID cannot be reused: PutExperimentRunResults fails with a ConflictException (RUN_ID_DELETED). Deleting a run that does not exist or was already deleted succeeds, but the experiment must exist. Fails with a ConflictException (RUN_ACTIVE) while the run is RUNNING or STOPPING; stop or complete it first. Also fails with RUN_REFERENCED for a live control run while its target run exists, and for the control of a RUNNING or STOPPING run. A run with many cases can need more than one call: DELETE_IN_PROGRESS means the delete is still in progress, and repeating the call continues it.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/DeleteExperimentRun` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni delete-experiment-run`
- boto3: `delete_experiment_run` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:DeleteExperimentRun`
- Idempotent

Request (`DeleteExperimentRunInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `experimentId` | string | yes | length 30..30; pattern `^exp-[0-9A-Z]{26}$` | The ID of the experiment the run belongs to. The experiment must exist. |
| `runId` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The ID of the run to delete. |

Response (`DeleteExperimentRunOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `DeleteExperimentRun`, lines 6356-6364 of the model file, verbatim): Delete a run

```json
          {
            "title": "Delete a run",
            "documentation": "The following example deletes a reported run that has ended. Payloads are shown as JSON; on the wire they are CBOR-encoded.",
            "input": {
              "experimentId": "exp-01JD8K3M5N7P9Q2R4S6T8V0W1X",
              "runId": "ci-build-4821"
            },
            "output": {}
          }
```

### `DeleteIntegration`

- Deletes an integration. Returns the resulting status.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/DeleteIntegration` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni delete-integration`
- boto3: `delete_integration` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:DeleteIntegration`
- Idempotent

Request (`DeleteIntegrationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identifier` | [IntegrationIdentifier](shapes-1.md#integrationidentifier) | yes |  | Identifies the integration to delete — exactly one of integrationId, integrationArn, or integrationName. |

Response (`DeleteIntegrationOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `DeleteIntegration`, lines 6423-6432 of the model file, verbatim): Delete an integration by id

```json
          {
            "title": "Delete an integration by id",
            "documentation": "The following example deletes the integration identified by its id. DeleteIntegration is idempotent and returns an empty response. Payloads are shown as JSON; on the wire they are CBOR-encoded.",
            "input": {
              "identifier": {
                "integrationId": "a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d"
              }
            },
            "output": {}
          }
```

### `DeleteLookup`

- Deletes the specified lookup table. Queries that join against the lookup table fail after it is deleted.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/DeleteLookup` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni delete-lookup`
- boto3: `delete_lookup` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:DeleteLookup`
- Idempotent

Request (`DeleteLookupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identifier` | string | yes | length 25..25 | The id of the lookup table to delete. |

Response (`DeleteLookupResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `DeleteLookup`, lines 6489-6496 of the model file, verbatim): Delete a lookup table

```json
          {
            "title": "Delete a lookup table",
            "documentation": "The following example deletes one specific lookup table by its id. The response body is empty. Queries that join against it fail after it is deleted. Payloads are shown as JSON; on the wire they are CBOR-encoded.",
            "input": {
              "identifier": "3k7f2m9qx4pd8w1n6v0b5j2tz"
            },
            "output": {}
          }
```

### `DeleteOmniDashboard`

- Removes a dashboard from a space.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/DeleteOmniDashboard` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni delete-omni-dashboard`
- boto3: `delete_omni_dashboard` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:DeleteOmniDashboard`
- Idempotent

Request (`DeleteOmniDashboardInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `spaceId` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique ID of the space. |
| `dashboardId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique ID of the dashboard. |

Response (`DeleteOmniDashboardOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `DeleteOmniDashboard`, lines 6554-6562 of the model file, verbatim): Delete a dashboard

```json
          {
            "title": "Delete a dashboard",
            "documentation": "The following example removes a dashboard from a space. Payloads are shown as JSON; on the wire they are CBOR-encoded.",
            "input": {
              "spaceId": "a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d",
              "dashboardId": "c3d4e5f6-7a8b-4c9d-8e0f-1a2b3c4d5e6f"
            },
            "output": {}
          }
```

### `DeleteOmniSlo`

- Deletes an SLO by its identifier and stops its evaluation. Idempotent: deleting an SLO that has already been removed succeeds without error. An SLO that alerts reference is refused with a ConflictException (conflictType RESOURCE_IN_USE) unless force is true. The error does not name the alerts; ListAlerts with filterCriteria.sloIds lists them. With force, the alerts are not changed: the SLO's metrics stop being published, so they report their noData state (NODATA by default) until they are deleted or pointed at another SLO.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/DeleteOmniSlo` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni delete-omni-slo`
- boto3: `delete_omni_slo` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:DeleteOmniSlo`
- Idempotent

Request (`DeleteOmniSloInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `spaceId` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique ID of the space that owns the SLO. |
| `sloId` | string | yes | length 32..32; pattern `^[0-9a-f]{32}$` | The SLO to delete. |
| `force` | boolean | no |  | Delete the SLO even when alerts reference it. Those alerts go to their noData state. Defaults to false. |

Response (`DeleteOmniSloOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `DeleteOmniSlo`, lines 6627-6635 of the model file, verbatim): Delete an SLO

```json
          {
            "title": "Delete an SLO",
            "documentation": "The following example deletes an SLO that no alert references. Deleting an SLO that has already been removed succeeds without error. Payloads are shown as JSON; on the wire they are CBOR-encoded.",
            "input": {
              "spaceId": "a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d",
              "sloId": "9f8e7d6c5b4a49382716051a2b3c4d5e"
            },
            "output": {}
          },
```

Example from the model (`smithy.api#examples` of `DeleteOmniSlo`, lines 6636-6645 of the model file, verbatim): Delete an SLO that alerts reference

```json
          {
            "title": "Delete an SLO that alerts reference",
            "documentation": "The following example deletes an SLO even though alerts reference it. Because force is true, the delete succeeds; without force, it would fail with a ConflictException. The referencing alerts are not changed: they report their noData state until they are deleted or pointed at another SLO. Payloads are shown as JSON; on the wire they are CBOR-encoded.",
            "input": {
              "spaceId": "a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d",
              "sloId": "7a6b5c4d3e2f41a0b9c8d7e6f5a4b3c2",
              "force": true
            },
            "output": {}
          }
```

### `DeleteSpace`

- Removes a space and all of its resources.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/DeleteSpace` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni delete-space`
- boto3: `delete_space` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:DeleteSpace`
- Idempotent

Request (`DeleteSpaceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `spaceId` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique ID of the space to delete. |

Response (`DeleteSpaceOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `DeleteSpace`, lines 6716-6723 of the model file, verbatim): Delete a space

```json
          {
            "title": "Delete a space",
            "documentation": "The following example removes a space and all of its resources. Payloads are shown as JSON; on the wire they are CBOR-encoded.",
            "input": {
              "spaceId": "a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d"
            },
            "output": {}
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudwatchomni/service/2025-01-01/cloudwatchomni-2025-01-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: output members of the operation `CreateAlert`: the model description of `alertArn` says "Deprecated. Use `alert.alertArn`, which carries the same value. Kept so an existing caller keeps working while it moves to `alert`.".
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudwatch.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry does not list these actions, but their own entries in the actions table link to the operation's API Reference page. `BatchGetOmniSloReport`: `cloudwatch:BatchGetOmniSloReport` (linked to https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_BatchGetOmniSloReport.html) | `CompleteExperimentRun`: `cloudwatch:CompleteExperimentRun` (linked to https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_CompleteExperimentRun.html) | `CreateAlert`: `cloudwatch:CreateAlert` (linked to https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_CreateAlert.html) | `CreateExperiment`: `cloudwatch:CreateExperiment` (linked to https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_CreateExperiment.html) | `CreateLookup`: `cloudwatch:CreateLookup` (linked to https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_CreateLookup.html) | `CreateOmniSlo`: `cloudwatch:CreateOmniSlo` (linked to https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_CreateOmniSlo.html) | `CreateProvisioningRolesForOrganization`: `cloudwatch:CreateProvisioningRolesForOrganization` (linked to https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_CreateProvisioningRolesForOrganization.html) | `DeleteExperiment`: `cloudwatch:DeleteExperiment` (linked to https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_DeleteExperiment.html) | `DeleteExperimentRun`: `cloudwatch:DeleteExperimentRun` (linked to https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_DeleteExperimentRun.html) | `DeleteLookup`: `cloudwatch:DeleteLookup` (linked to https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_DeleteLookup.html) | `DeleteOmniSlo`: `cloudwatch:DeleteOmniSlo` (linked to https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_DeleteOmniSlo.html).
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/cloudwatchomni/2025-01-01/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published (counts for the whole service): the Service Authorization Reference JSON maps 26 operation(s) of this service to IAM actions that the documentation does not map (shown as "not listed"). The JSON states no license, so it is used only for a local cross-check and nothing from it is shown.
- 13 official example(s) of the operations on this page are not shown: the secret-pattern gate matched a value that is neither one of the documented AWS example credentials on its allowlist nor a value containing the uppercase placeholder marker `EXAMPLE`.
- Source: https://docs.aws.amazon.com/cli/latest/reference/cloudwatchomni/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
