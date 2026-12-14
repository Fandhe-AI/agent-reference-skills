---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudwatchomni/service/2025-01-01/cloudwatchomni-2025-01-01.json
---

# CloudWatch Omni operations (cloudwatchomni) (part 3/4)

## Signature / Usage

Operations of `cloudwatchomni` (sdkId `CloudWatchOmni`, protocol `rpcv2Cbor`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `ListAlerts`

- Lists alerts within a space, optionally filtered by exact name(s), a single name prefix, or exact alertId(s), with pagination. Use GetAlert to retrieve a single alert's full detail.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/ListAlerts` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni list-alerts`
- boto3: `list_alerts` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:ListAlerts`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListAlertsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `spaceId` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique ID of the space. |
| `filterCriteria` | [AlertFilterCriteria](shapes-1.md#alertfiltercriteria) | no |  | Filter criteria narrowing which alerts are returned. All members are optional; the three name/id filters are mutually exclusive. |
| `sortBy` | [AlertSortField](shapes-1.md#alertsortfield) | no |  | The field to sort results by. |
| `sortOrder` | [AlertSortOrder](shapes-1.md#alertsortorder) | no |  | The order in which to sort results. |
| `nextToken` | string | no | length 1..2048 | A token to retrieve the next page of results. |
| `maxResults` | integer | no | range 1..100 | The maximum number of alerts to return per page. |

Response (`ListAlertsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `items` | list<[AlertSummary](shapes-1.md#alertsummary)> |  | The list of alert summaries. |
| `nextToken` | string | length 1..2048 | A token to retrieve the next page of results, or null if there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListAnomalies`

- This operation is part of Observations, which is in preview release for Amazon CloudWatch Omni and is subject to change. Retrieves the anomalies matching the given filters.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/ListAnomalies` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni list-anomalies`
- boto3: `list_anomalies` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:ListAnomalies`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListAnomaliesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `timeRange` | [IntelligenceTimeRange](shapes-1.md#intelligencetimerange) | no |  | Time window to scope the anomaly search. |
| `services` | list<string> | no | length 0..50 | Filter by service names. |
| `signalTypes` | list<[AnomalySignalType](shapes-1.md#anomalysignaltype)> | no | length 0..3 | Filter by signal types (e.g. logs, metrics, traces). |
| `maxResults` | integer | no | range 1..100 | Maximum number of anomalies to return per page. |
| `nextToken` | string | no | length 1..2048 | Pagination token from a previous response. |
| `severity` | [Severity](shapes-2.md#severity) | no |  | Filter by severity level. Anomaly severities are lowercase, so send "high", not "HIGH". One level only; there is no severity list and no minimum-severity filter. |
| `sourceAccountId` | list<string> | no | length 1..100 | Filter by the accounts that produced the signal. |
| `anomalyIds` | list<string> | no | length 1..100 | Optional batch-get filter. When set, anomalies are fetched by ID under the caller's account. Pagination still applies: maxResults bounds the returned anomalies per page; nextToken cursors through the input ID list. An ID that does not exist, or that the caller is not permitted to read, is omitted from items; compare the IDs you requested against the IDs returned across all pages to find them. anomalyIds is mutually exclusive with the other filters (timeRange, services, signalTypes, severity, sourceAccountId) — passing any of them alongside anomalyIds returns a ValidationException. Use a follow-up ListAnomalies call without anomalyIds for filtered queries. |

Response (`ListAnomaliesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `items` | list<[Anomaly](shapes-2.md#anomaly)> | length 0..100 | The anomalies matching the request, up to maxResults. |
| `nextToken` | string | length 1..2048 | Opaque cursor for fetching the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `ListAnomalies`, lines 12808-12837 of the model file, verbatim): Retrieve anomalies by ID

```json
          {
            "title": "Retrieve anomalies by ID",
            "documentation": "The following example retrieves two anomalies by their IDs, for example the anomalies an observation correlates. An ID that does not exist or that the caller cannot read is left out of the response. Payloads are shown as JSON; on the wire they are CBOR-encoded.",
            "input": {
              "anomalyIds": [
                "3f6c1a4b8e0d2f5a7c9e1b3d5f7a9c0e2b4d6f8a0c2e4a6b8d0f2a4c6e8b0d2f",
                "7b2e4d6f8a0c1e3a5c7e9b1d3f5a7c9e0b2d4f6a8c0e2a4c6e8b0d2f4a6c8e0b"
              ]
            },
            "output": {
              "items": [
                {
                  "anomalyId": "3f6c1a4b8e0d2f5a7c9e1b3d5f7a9c0e2b4d6f8a0c2e4a6b8d0f2a4c6e8b0d2f",
                  "service": "checkout-service",
                  "signalType": "logs",
                  "severity": "high",
                  "firstSeenAt": "2026-09-16T00:05:00Z",
                  "lastSeenAt": "2026-09-16T00:41:00Z"
                },
                {
                  "anomalyId": "7b2e4d6f8a0c1e3a5c7e9b1d3f5a7c9e0b2d4f6a8c0e2a4c6e8b0d2f4a6c8e0b",
                  "service": "payments-service",
                  "signalType": "metrics",
                  "severity": "medium",
                  "firstSeenAt": "2026-09-16T00:03:00Z",
                  "lastSeenAt": "2026-09-16T00:39:00Z"
                }
              ]
            }
          },
```

Example from the model (`smithy.api#examples` of `ListAnomalies`, lines 12838-12910 of the model file, verbatim): Read what accounted for a trace anomaly

```json
          {
            "title": "Read what accounted for a trace anomaly",
            "documentation": "The following example lists trace anomalies for a service. Each occurrence states what it measured and what accounted for the anomalous excess. The error rate carries no statistic because nothing aggregated it in CloudWatch's sense \u2014 it is a ratio the detector derived from counts. The shares have different bases and must not be summed across dimensions: a tool share is a share of the anomalous excess, while an error-class share is a share of the total failures. Payloads are shown as JSON; on the wire they are CBOR-encoded.",
            "input": {
              "timeRange": {
                "start": "2026-09-16T00:00:00Z",
                "end": "2026-09-16T01:00:00Z"
              },
              "services": [
                "payments-service"
              ],
              "signalTypes": [
                "traces"
              ],
              "maxResults": 25
            },
            "output": {
              "items": [
                {
                  "anomalyId": "9d4f2b6a8c0e1f3a5b7d9f1c3e5a7b9d0f2c4e6a8b0d2f4c6e8a0b2d4f6c8e0a",
                  "service": "payments-service",
                  "signalType": "traces",
                  "severity": "high",
                  "title": "Authorize: error rate increased",
                  "description": "The error rate of the Authorize operation rose well above its usual level, concentrated in one tool.",
                  "firstSeenAt": "2026-09-16T00:12:00Z",
                  "lastSeenAt": "2026-09-16T00:47:00Z",
                  "occurrenceCount": 8,
                  "evidenceSamples": [
                    {
                      "startedAt": "2026-09-16T00:42:00Z",
                      "endedAt": "2026-09-16T00:47:00Z",
                      "detector": "sequential",
                      "source": "span_metrics_xray",
                      "sampledFraction": 0.05,
                      "measurement": {
                        "quantity": "errorRate",
                        "unit": "Ratio",
                        "currentValue": 0.42,
                        "expectedValue": 0.01,
                        "threshold": 0.25,
                        "sampleCount": 200,
                        "periodMinutes": 5
                      },
                      "topContributors": [
                        {
                          "dimension": "tool",
                          "name": "chargeCard",
                          "share": 0.68
                        },
                        {
                          "dimension": "errorClass",
                          "name": "PaymentTimeoutException",
                          "share": 0.42
                        }
                      ],
                      "omittedContributors": 2,
                      "signalDetails": {
                        "trace": {
                          "errorCount": 84,
                          "alarmedTools": [
                            "chargeCard",
                            "lookupPolicy"
                          ],
                          "alarmedToolsOmitted": 1
                        }
                      }
                    }
                  ]
                }
              ]
            }
          },
```

Example from the model (`smithy.api#examples` of `ListAnomalies`, lines 12911-12981 of the model file, verbatim): Read a metric anomaly, including one that measures no figure

```json
          {
            "title": "Read a metric anomaly, including one that measures no figure",
            "documentation": "The following example lists metric anomalies. The first states the figure it compared, in the unit CloudWatch published the metric as; a metric occurrence carries no quantity, because the anomaly already names the metric. The second is a presence anomaly: it measures nothing, so it carries no measurement at all, and what it found is in signalDetails instead. Both still state the window their findings cover. Payloads are shown as JSON; on the wire they are CBOR-encoded.",
            "input": {
              "timeRange": {
                "start": "2026-09-16T00:00:00Z",
                "end": "2026-09-16T01:00:00Z"
              },
              "signalTypes": [
                "metrics"
              ],
              "maxResults": 25
            },
            "output": {
              "items": [
                {
                  "anomalyId": "2c8e0a4f6b8d1e3a5c7f9b1d3e5a7c9f0b2d4e6a8c0f2b4d6e8a0c2f4b6d8e0a",
                  "service": "checkout-service",
                  "signalType": "metrics",
                  "severity": "medium",
                  "title": "AllocatorFragmentationRatio moved outside its expected range",
                  "firstSeenAt": "2026-09-16T00:09:00Z",
                  "lastSeenAt": "2026-09-16T00:31:00Z",
                  "occurrenceCount": 5,
                  "evidenceSamples": [
                    {
                      "startedAt": "2026-09-16T00:26:00Z",
                      "endedAt": "2026-09-16T00:31:00Z",
                      "detector": "mas_conformal_ks",
                      "measurement": {
                        "statistic": "Average",
                        "unit": "Percent",
                        "transform": "stddev_30m",
                        "currentValue": 1.44,
                        "expectedLower": 1.45,
                        "expectedUpper": 1.46,
                        "periodMinutes": 5,
                        "baselineIsNew": true
                      }
                    }
                  ]
                },
                {
                  "anomalyId": "4a6c8e0b2d4f6a8c0e2b4d6f8a0c2e4b6d8f0a2c4e6b8d0f2a4c6e8b0d2f4a6c",
                  "service": "payments-service",
                  "signalType": "metrics",
                  "severity": "high",
                  "title": "SystemErrors stopped reporting",
                  "firstSeenAt": "2026-09-16T00:24:00Z",
                  "lastSeenAt": "2026-09-16T00:24:00Z",
                  "occurrenceCount": 1,
                  "evidenceSamples": [
                    {
                      "startedAt": "2026-09-16T00:23:00Z",
                      "endedAt": "2026-09-16T00:24:00Z",
                      "detector": "presence",
                      "signalDetails": {
                        "metric": {
                          "signalLoss": {
                            "lastReportedAt": "2026-09-16T00:17:00Z",
                            "missingMinutes": 7,
                            "lastValue": 5021
                          }
                        }
                      }
                    }
                  ]
                }
              ]
            }
          }
```

### `ListDomainAccessGrantsForOrganization`

- Returns organization-level domain access grants, with optional filtering by domain, principal, or permission. A grant is returned only when it matches every filter supplied. With no filters, returns the grants for the caller's organization.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/ListDomainAccessGrantsForOrganization` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni list-domain-access-grants-for-organization`
- boto3: `list_domain_access_grants_for_organization` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:ListDomainAccessGrantsForOrganization`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListDomainAccessGrantsForOrganizationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | no | pattern `^d-[0-9a-z]{1,25}$` | Filter by domain ID. |
| `principalId` | string | no | length 1..2048; pattern `^[a-zA-Z0-9][a-zA-Z0-9:/_+=,.@-]*$` | Filter by principal ID. |
| `principalType` | [OrganizationGrantPrincipalType](shapes-1.md#organizationgrantprincipaltype) | no |  | Filter by principal type. |
| `permission` | [OrganizationGrantPermission](shapes-1.md#organizationgrantpermission) | no |  | Filter by permission level. |
| `nextToken` | string | no | length 1..2048 | A token to retrieve the next page of results. Supply the same filters used on the request that returned it. Tokens expire after 24 hours. |
| `maxResults` | integer | no | range 1..100 | The maximum number of access grants to return per page. Defaults to 100. A page can contain fewer results than this value even when more results remain; continue while nextToken is present. |

Response (`ListDomainAccessGrantsForOrganizationOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `items` | list<[OrganizationAccessGrantSummary](shapes-1.md#organizationaccessgrantsummary)> |  | The list of organization access grant summaries. |
| `nextToken` | string | length 1..2048 | A token to retrieve the next page of results, or null if there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListDomains`

- Returns the caller's domains: the account-scoped domain and the organization-scoped domain, if either exists. At most two domains are returned.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/ListDomains` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni list-domains`
- boto3: `list_domains` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:ListDomains`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListDomainsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | no | length 1..2048 | A token to retrieve the next page of results. Tokens expire after 24 hours. |
| `maxResults` | integer | no | range 1..100 | The maximum number of domains to return per page. Defaults to 100. |

Response (`ListDomainsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `items` | list<[DomainSummary](shapes-1.md#domainsummary)> |  | The list of domain summaries. |
| `nextToken` | string | length 1..2048 | A token to retrieve the next page of results, or null if there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `ListDomains`, lines 13255-13283 of the model file, verbatim): List domains

```json
          {
            "title": "List domains",
            "documentation": "The following example lists the caller's domains. At most two are returned \u2014 the account-scoped domain and the organization-scoped domain \u2014 so there is no nextToken. Payloads are shown as JSON; on the wire they are CBOR-encoded.",
            "input": {},
            "output": {
              "items": [
                {
                  "domainId": "d-1a2b3c4d5e",
                  "domainArn": "arn:aws:cloudwatch:us-east-1:123456789012:domain/d-1a2b3c4d5e",
                  "name": "prod-observability",
                  "identityCenterInstanceArn": "arn:aws:sso:::instance/ssoins-1234567890abcdef",
                  "region": "us-east-1",
                  "createdAt": "2026-09-16T14:22:31Z",
                  "updatedAt": "2026-09-16T14:22:31Z",
                  "status": "ACTIVE"
                },
                {
                  "domainId": "d-9z8y7x6w5v",
                  "domainArn": "arn:aws:cloudwatch:us-east-1:123456789012:organization-domain/d-9z8y7x6w5v",
                  "name": "prod-observability-org",
                  "identityCenterInstanceArn": "arn:aws:sso:::instance/ssoins-1234567890abcdef",
                  "region": "us-east-1",
                  "createdAt": "2026-09-16T14:22:31Z",
                  "updatedAt": "2026-09-16T14:22:31Z",
                  "status": "ACTIVE"
                }
              ]
            }
          }
```

### `ListExperimentRuns`

- Lists the runs of an experiment. Returns a summary for each run, newest first. Use GetExperimentRun to retrieve a single run's full details.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/ListExperimentRuns` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni list-experiment-runs`
- boto3: `list_experiment_runs` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:ListExperimentRuns`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListExperimentRunsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `experimentId` | string | yes | length 30..30; pattern `^exp-[0-9A-Z]{26}$` | The ID of the experiment to list runs for. |
| `maxResults` | integer | no | range 1..100; model default `50` | The maximum number of runs to return in one page, from 1 to 100. Defaults to 50. |
| `nextToken` | string | no | length 1..2048 | A token to retrieve the next page of results. |

Response (`ListExperimentRunsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `items` | list<[ExperimentRunSummary](shapes-3.md#experimentrunsummary)> | length ..100 | The summaries of the experiment's runs on this page, newest first. |
| `nextToken` | string | length 1..2048 | A token to retrieve the next page of results, or null if there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `ListExperimentRuns`, lines 13380-13436 of the model file, verbatim): List an experiment's runs

```json
          {
            "title": "List an experiment's runs",
            "documentation": "The following example lists the runs of an experiment: a run reported from the caller's code and a hosted run, newest first. Payloads are shown as JSON; on the wire they are CBOR-encoded.",
            "input": {
              "experimentId": "exp-01JD8K3M5N7P9Q2R4S6T8V0W1X",
              "maxResults": 10
            },
            "output": {
              "items": [
                {
                  "runId": "ci-build-4821",
                  "source": "REPORTED",
                  "status": "COMPLETED",
                  "role": "TARGET",
                  "producerKind": "CUSTOM",
                  "targetVersion": "7",
                  "datasetSource": "FILE",
                  "datasetName": "support-faq.jsonl",
                  "ruleName": "release-gate",
                  "ruleContentHash": "sha256:9a8b7c6d5e4f30211203f4e5d6c7b8a99a8b7c6d5e4f30211203f4e5d6c7b8a9",
                  "verdict": "PASSED",
                  "verdictReasonCode": "PASSED",
                  "verdictReason": "pass rate 94% (required 90%)",
                  "passRate": 0.94,
                  "casesTotal": 50,
                  "passed": 47,
                  "createdAt": "2026-11-10T15:02:10Z",
                  "completedAt": "2026-11-10T15:18:37Z"
                },
                {
                  "runId": "run-01JD8M2A4C6E8G0J2K4M6P8R0T",
                  "source": "HOSTED",
                  "status": "COMPLETED",
                  "role": "TARGET",
                  "targetVersion": "7",
                  "datasetSource": "AGENTCORE",
                  "datasetId": "support-faq-dataset",
                  "datasetVersion": "3",
                  "ruleName": "release-gate",
                  "ruleContentHash": "sha256:9a8b7c6d5e4f30211203f4e5d6c7b8a99a8b7c6d5e4f30211203f4e5d6c7b8a9",
                  "metadata": {
                    "modelId": "anthropic.claude-sonnet",
                    "promptVersion": "v3"
                  },
                  "description": "Release candidate with the v3 support prompt",
                  "verdict": "PASSED",
                  "verdictReasonCode": "PASSED",
                  "verdictReason": "pass rate 95% (required 90%)",
                  "passRate": 0.95,
                  "casesTotal": 120,
                  "passed": 114,
                  "createdAt": "2026-11-10T14:22:31Z",
                  "completedAt": "2026-11-10T14:41:05Z"
                }
              ]
            }
          }
```

### `ListExperiments`

- Lists the experiments in the caller's account. Returns a summary for each experiment, newest first. Results can be filtered by experiment type, target service name, and creation time. An experiment is returned only when it matches every specified filter. Use GetExperiment to retrieve a single experiment's full detail. To find experiments by tag, use the Resource Groups Tagging API.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/ListExperiments` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni list-experiments`
- boto3: `list_experiments` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:ListExperiments`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListExperimentsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxResults` | integer | no | range 1..100; model default `50` | The maximum number of experiments to return in one page, from 1 to 100. Defaults to 50. |
| `nextToken` | string | no | length 1..2048 | A token to retrieve the next page of results. |
| `experimentType` | [ExperimentType](shapes-1.md#experimenttype) | no |  | Filter by experiment type. |
| `targetServiceName` | string | no | length 1..256 | Filter by target service name. |
| `createdAfter` | timestamp | no |  | Returns only experiments created after this time. |
| `createdBefore` | timestamp | no |  | Returns only experiments created before this time. |

Response (`ListExperimentsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `items` | list<[ExperimentSummary](shapes-3.md#experimentsummary)> | length ..100 | The list of experiment summaries on this page, newest first. |
| `nextToken` | string | length 1..2048 | A token to retrieve the next page of results, or null if there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `ListExperiments`, lines 13525-13562 of the model file, verbatim): List DATASET experiments

```json
          {
            "title": "List DATASET experiments",
            "documentation": "The following example lists the DATASET experiments. One experiment matches, and there are no more pages. Payloads are shown as JSON; on the wire they are CBOR-encoded.",
            "input": {
              "maxResults": 10,
              "experimentType": "DATASET"
            },
            "output": {
              "items": [
                {
                  "experimentId": "exp-01JC8Z5V7Q3M9K2T4R6W8Y0ABC",
                  "experimentArn": "arn:aws:cloudwatch:us-east-1:123456789012:experiment/exp-01JC8Z5V7Q3M9K2T4R6W8Y0ABC",
                  "name": "Travel agent regression suite",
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
                  "createdAt": "2026-11-10T14:22:31Z"
                }
              ]
            }
          }
```

### `ListIntegrations`

- Lists the integrations in the account, optionally filtered by type, status, or name. Results are paginated.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/ListIntegrations` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni list-integrations`
- boto3: `list_integrations` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:ListIntegrations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListIntegrationsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `integrationType` | [IntegrationType](shapes-1.md#integrationtype) | no |  | Returns only integrations of this provider type. |
| `status` | [IntegrationStatus](shapes-1.md#integrationstatus) | no |  | Returns only integrations in this status. |
| `name` | string | no |  | Returns only the integration with this exact name. |
| `nextToken` | string | no |  | Pagination token from a previous response; omit for the first page. |
| `maxResults` | integer | no | range 1..100 | Maximum number of integrations to return in one page. |

Response (`ListIntegrationsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `items` | list<[Integration](shapes-2.md#integration)> |  | The page of integrations. |
| `nextToken` | string |  | Pagination token for the next page; absent when there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListLookups`

- Lists the lookup tables in the caller's account and Region. Returns a summary for each table. Content is not included.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/ListLookups` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni list-lookups`
- boto3: `list_lookups` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:ListLookups`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListLookupsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxResults` | integer | no | range 1..100 | The maximum number of lookup tables to return per page. |
| `nextToken` | string | no |  | A token to retrieve the next page of results. |

Response (`ListLookupsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `items` | list<[LookupSummary](shapes-1.md#lookupsummary)> |  | The list of lookup table summaries. |
| `nextToken` | string |  | A token to retrieve the next page of results, or null if there are no more results. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListObservations`

- This operation is part of Observations, which is in preview release for Amazon CloudWatch Omni and is subject to change. Lists observations matching the given filters.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/ListObservations` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni list-observations`
- boto3: `list_observations` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:ListObservations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListObservationsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `filters` | [ObservationFilters](shapes-1.md#observationfilters) | no |  | Criteria restricting which observations are returned. |
| `maxResults` | integer | no | range 1..100 | The maximum number of observations to return in a single page. Valid range is 1 to 100. When omitted, the service defaults to 50. |
| `nextToken` | string | no | length 1..2048 | Pagination token from a previous response, to retrieve the next page. |
| `observationIds` | list<string> | no | length 1..100 | Optional batch-get filter. When set, observations are fetched by ID under the caller's account. Pagination still applies: maxResults bounds the returned observations per page; nextToken cursors through the input ID list. An ID that does not exist, or that the caller is not permitted to read, is omitted from items; compare the IDs you requested against the IDs returned across all pages to find them. observationIds is mutually exclusive with filters: passing filters alongside observationIds returns a ValidationException. Use a follow-up ListObservations call without observationIds for filtered queries. |

Response (`ListObservationsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `items` | list<[Observation](shapes-2.md#observation)> | length 0..100 | The observations matching the request, most recently updated first. |
| `nextToken` | string | length 1..2048 | Pagination token for the next page; absent when there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListOmniDashboards`

- Returns the dashboards in a space, optionally filtered by name prefix.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/ListOmniDashboards` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni list-omni-dashboards`
- boto3: `list_omni_dashboards` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:ListOmniDashboards`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListOmniDashboardsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `spaceId` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique ID of the space. |
| `namePrefix` | string | no | length 1..256; pattern `^[a-zA-Z0-9_.@~()-]+$` | Filter to dashboards whose name starts with this prefix. |
| `nextToken` | string | no | length 1..2048 | A token to retrieve the next page of results. |
| `maxResults` | integer | no | range 1..100 | The maximum number of dashboards to return per page. Defaults to 100. A page can contain fewer results than this value even when more results remain; continue while nextToken is present. |

Response (`ListOmniDashboardsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `items` | list<[OmniDashboardSummary](shapes-1.md#omnidashboardsummary)> |  | The list of dashboard summaries. |
| `nextToken` | string | length 1..2048 | A token to retrieve the next page of results, or null if there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListOmniSlos`

- Lists the SLOs in a space, with their current state, optionally filtered and sorted, with pagination. Each item reports the measurement taken when its state last changed.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/ListOmniSlos` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni list-omni-slos`
- boto3: `list_omni_slos` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:ListOmniSlos`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListOmniSlosInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `spaceId` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique ID of the space. |
| `filterCriteria` | [SloFilterCriteria](shapes-2.md#slofiltercriteria) | no |  | Filters that narrow which SLOs are returned. All members are optional; the names, namePrefix and ids filters are mutually exclusive. |
| `sortBy` | [SloSortField](shapes-2.md#slosortfield) | no |  | The field to sort results by. Defaults to NAME. |
| `sortOrder` | [SloSortOrder](shapes-2.md#slosortorder) | no |  | The order in which to sort results. |
| `nextToken` | string | no | length 1..2048 | A token to retrieve the next page of results. |
| `maxResults` | integer | no | range 1..100 | The maximum number of SLOs to return per page. Defaults to 50. |

Response (`ListOmniSlosOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `items` | list<[OmniSloSummary](shapes-2.md#omnislosummary)> |  | The SLO summaries on this page. |
| `nextToken` | string | length 1..2048 | A token to retrieve the next page of results, or absent if there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListSpaces`

- Returns the spaces in the account, optionally filtered by domain.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/ListSpaces` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni list-spaces`
- boto3: `list_spaces` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:ListSpaces`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListSpacesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | no | pattern `^d-[0-9a-z]{1,25}$` | Filter by domain ID. |
| `nextToken` | string | no | length 1..2048 | A token to retrieve the next page of results. Supply the same filters used on the request that returned it. Tokens expire after 24 hours. |
| `maxResults` | integer | no | range 1..100 | The maximum number of spaces to return per page. Defaults to 100. A page can contain fewer results than this value even when more results remain; continue while nextToken is present. |

Response (`ListSpacesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `items` | list<[SpaceSummary](shapes-2.md#spacesummary)> |  | The list of space summaries. |
| `nextToken` | string | length 1..2048 | A token to retrieve the next page of results, or null if there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListSpacesForOrganization`

- Returns the spaces across all member accounts in the organization.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/ListSpacesForOrganization` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni list-spaces-for-organization`
- boto3: `list_spaces_for_organization` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:ListSpacesForOrganization`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListSpacesForOrganizationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | no | length 1..2048 | A token to retrieve the next page of results. Tokens expire after 24 hours. |
| `maxResults` | integer | no | range 1..100 | The maximum number of spaces to return per page. Defaults to 100. |

Response (`ListSpacesForOrganizationOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `items` | list<[SpaceSummary](shapes-2.md#spacesummary)> |  | The list of space summaries. |
| `nextToken` | string | length 1..2048 | A token to retrieve the next page of results, or null if there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListTelemetryFields`

- Lists fields available for telemetry queries. Returns a list of fields included in the specified dataset, granular to telemetry type. Returned field names reflect the exact stored casing and are case-sensitive when referenced in query expressions; the query engine does not normalize identifier case.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/ListTelemetryFields` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni list-telemetry-fields`
- boto3: `list_telemetry_fields` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:GetRecords`, `cloudwatch:ListMetrics`, `cloudwatch:ListTelemetryFields`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `fields`

Request (`ListTelemetryFieldsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dataSetName` | string | yes | length 1..128 | The name of the dataset to list fields for. |
| `telemetryType` | [TelemetryType](shapes-2.md#telemetrytype) | no |  | The type of telemetry to filter fields by. |
| `startTime` | timestamp | no |  | Inclusive start of the lookback window. When omitted, the service defaults to the configured lookback before endTime. |
| `endTime` | timestamp | no |  | Inclusive end of the lookback window. When omitted, the service defaults to the current time. |
| `nextToken` | string | no |  | A token to retrieve the next page of results. Reserved for future pagination; the service does not paginate at this time and returns null. |

Response (`ListTelemetryFieldsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `fields` | list<[Field](shapes-1.md#field)> |  | The list of fields available for queries. |
| `nextToken` | string |  | A token to retrieve the next page of results, or null if there are no more results. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `ListTelemetryFields`, lines 14639-14667 of the model file, verbatim): List fields for a dataset

```json
          {
            "title": "List fields for a dataset",
            "documentation": "The following example lists the log fields available in the specified dataset. Payloads are shown as JSON; on the wire they are CBOR-encoded.",
            "input": {
              "dataSetName": "default",
              "telemetryType": "LOGS"
            },
            "output": {
              "fields": [
                {
                  "name": "@timestamp"
                },
                {
                  "name": "@message"
                },
                {
                  "name": "attributes",
                  "children": [
                    {
                      "name": "http.method"
                    },
                    {
                      "name": "http.status_code"
                    }
                  ]
                }
              ]
            }
          }
```

### `ListTelemetryQuerySessions`

- Lists telemetry query sessions. Returns a list of telemetry query sessions owned by the caller.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/ListTelemetryQuerySessions` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni list-telemetry-query-sessions`
- boto3: `list_telemetry_query_sessions` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:ListTelemetryQuerySessions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `sessions`

Request (`ListTelemetryQuerySessionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | no |  | A token to retrieve the next page of results. |
| `maxResults` | integer | no | range 1..100 | The maximum number of sessions to return per page. |

Response (`ListTelemetryQuerySessionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `sessions` | list<[SessionSummary](shapes-2.md#sessionsummary)> |  | The list of session summaries. |
| `nextToken` | string |  | A token to retrieve the next page of results, or null if there are no more results. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListViews`

- Lists the views in the caller's account and region. Returns a summary for each view, optionally filtered by view type. View definitions are not included — use GetView to retrieve them.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/ListViews` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni list-views`
- boto3: `list_views` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:ListViews`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListViewsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [ViewType](shapes-3.md#viewtype) | no |  | Return only views of this ownership category. |
| `maxResults` | integer | no | range 1..100 | The maximum number of views to return per page. |
| `nextToken` | string | no |  | A token to retrieve the next page of results. |

Response (`ListViewsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `items` | list<[ViewSummary](shapes-3.md#viewsummary)> |  | The list of view summaries. |
| `nextToken` | string |  | A token to retrieve the next page of results, or null if there are no more results. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `PutExperimentRunResults`

- Reports a batch of scored cases for a run. Applies to runs reported from the caller's code (REPORTED runs). Each call reports up to 25 cases. The first call with a new runId creates the run and must include the run block. Repeat the call to report more cases, then call CompleteExperimentRun to end the run. Fails with a ConflictException (RUN_TERMINAL) for a run that has ended, and (RUN_ID_DELETED) for the runId of a deleted run. The batch is atomic: an invalid item fails the whole request with a ValidationException that names the item and field (for example, results[3].caseId), and nothing is written. A request is at most 1 MB, and each results item at most 256 KB as canonical JSON. A larger item fails with a ValidationException, and a larger request is rejected before it reaches the API.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/PutExperimentRunResults` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni put-experiment-run-results`
- boto3: `put_experiment_run_results` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:PutExperimentRunResults`
- Idempotent

Request (`PutExperimentRunResultsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `experimentId` | string | yes | length 30..30; pattern `^exp-[0-9A-Z]{26}$` | The ID of the experiment the run belongs to. |
| `runId` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The ID of the run, chosen by the caller. A runId that is new to the experiment creates a run. A call that fails validation does not create the run. |
| `clientToken` | string | no | length 1..64; pattern `^[!-~]+$` | Idempotency token for safe retries. Repeated requests with the same token and identical input return the recorded response. A call that fails validation frees the token, so the corrected batch can be resent with the same token. |
| `run` | [ReportedRunInfo](shapes-2.md#reportedruninfo) | no |  | The details of the run. Required on the call that creates the run; optional afterwards, and must match the run when present. |
| `results` | list<[ExperimentCaseResult](shapes-2.md#experimentcaseresult)> | yes | length 1..25 | The cases to report: up to 25 distinct cases, written atomically so that all are accepted or none are. Each item is at most 256 KB as canonical JSON. |

Response (`PutExperimentRunResultsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `experimentId` | string | length 30..30; pattern `^exp-[0-9A-Z]{26}$` | The ID of the experiment the run belongs to. |
| `runId` | string | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The ID of the run the cases were reported for. |
| `caseWrites` | list<[CaseWriteResult](shapes-1.md#casewriteresult)> | length ..25 | One entry for each reported case, with the status the service derived from its scores and the run's rule. |
| `runCreated` | boolean |  | Whether this call created the run. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `PutIntelligenceConfiguration`

- Creates or updates the intelligence configuration for the calling account in the current Region. The account is the account of the caller's credentials; the request does not name it. Set intelligenceEnabled to true to enable Observations, or to false to disable it. A request that sets no setting fails with ValidationException. Each setting that the request sends replaces the stored value, and each setting that it omits stays unchanged. An automatic-investigation entry for the stored integration sent without minimumSeverity keeps the stored minimumSeverity. The service does not check whether the configuration changed after the caller last read it. The request carries no version, so a request based on an earlier GetIntelligenceConfiguration response replaces any change saved after that read, and no error is returned. One exception is a notification target sent with a targetId that is no longer stored, for example because another save removed it, which fails with ValidationException. ConflictException means only that another update was saved while this request was being processed, after the service read the configuration for this request and before it saved the result. The service checks for such a change to the notification targets when the request carries notificationTargets, to the automatic-investigation entries when it carries autoInvestigations, and to the KMS key when it sets a new key or removes the key. A request that adds a notification target or changes its filter also fails with ConflictException if Observations is turned off while the request is being processed. Other updates saved while the request is being processed can also cause ConflictException. When the request fails with ConflictException, nothing is saved. To lower the chance of replacing another caller's change, call GetIntelligenceConfiguration right before saving, and omit each setting that you do not mean to change. The service does not use clientToken to recognize a retry, so a retried request is processed again like a new one (see clientToken).
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/PutIntelligenceConfiguration` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni put-intelligence-configuration`
- boto3: `put_intelligence_configuration` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:PutIntelligenceConfiguration`
- Idempotent

Request (`PutIntelligenceConfigurationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `intelligenceEnabled` | boolean | no |  | Whether to enable Observations, which detects anomalies and correlates them into observations, for the calling account. Set it to true to enable and to false to disable. Observations is in preview release and is subject to change. |
| `kmsKeyArn` | string | no | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):kms:[a-z0-9-]+:[0-9]{12}:key/(?:(?:mrk-)?[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\|mrk-[0-9a-f]{32})$` | Optional KMS key ARN to configure customer-managed encryption for anomaly data. The key must be in the calling account and in the current Region. A key in another account or another Region fails with ValidationException and nothing is saved. |
| `removeKmsKey` | boolean | no |  | Set to true to disassociate the configured KMS key. Mutually exclusive with kmsKeyArn; the service returns ValidationException if both are provided. |
| `clientToken` | string | no | length 1..64; pattern `^[!-~]+$` | A token that identifies the request: 1 to 64 printable ASCII characters, with no spaces. For this operation, the token does not make a retry safe: the service checks only its format, and does not store the token or compare it with earlier requests, so a request sent again with the same token is processed again as a new request, not answered with the first result. Sending the same settings again saves them again, and a notification target sent without a targetId is added again with a new targetId. A retry fails with ConflictException only if another update of the configuration is saved while the retry is being processed. To find out whether an earlier attempt was saved, call GetIntelligenceConfiguration. |
| `notificationTargets` | list<[IntelligenceNotificationTargetEntry](shapes-1.md#intelligencenotificationtargetentry)> | no | length 0..10 | The destinations Intelligence notifications are sent to. Omit it to leave the stored targets unchanged, send an empty list to remove all targets, and send any other list to replace the stored list in full. Send a new entry without a targetId; the service assigns one. For an existing entry, echo its targetId and its target, including metadata, unchanged; its filter may change. Every write that changes the list re-validates all of its targets, and if any target fails, the request fails with ValidationException and nothing is stored. A save that adds a target, or changes the filter of a stored target, needs Intelligence already enabled on the account and not turned off by the same request, permission to view observations (cloudwatch:ListObservations), and kms:Decrypt on the configuration's customer managed key when one is set. A save that adds a slack or pagerduty target, or changes its filter, also needs cloudwatch:InvokeIntegration on its integration. A save that adds an sns target also needs sns:GetTopicAttributes on its topic. Removing targets and sending an empty list need none of these. The list replaces the targets stored when the service reads the configuration for this request, so of two requests that change the targets one after the other, the later one replaces the list the earlier one saved. If the stored targets change while the request is being saved, the request fails with ConflictException and nothing is stored, so the caller reads the configuration again and retries. There is no version member to send for the targets: the service compares against the targets it read for this request. Observations is in preview release and is subject to change. |
| `autoInvestigations` | list<[AutoInvestigationEntry](shapes-1.md#autoinvestigationentry)> | no | length 0..1 | The automatic-investigation entries for the account in this Region. Omit it to leave the stored entries unchanged, send an empty list to turn automatic investigations off, and send any other list to replace the stored entries in full. An entry for the stored integration sent without minimumSeverity keeps the stored minimumSeverity. Each entry names the ARN of an active AWS DevOps Agent integration in the account and Region. For each entry that the request adds, or whose integration or effective minimumSeverity it changes, the caller needs permission to view and to invoke that integration. At most one entry is accepted, and it covers the entire account. If any check fails, the request fails and nothing is stored. If the stored entries change while the request is being saved, the request fails with ConflictException and nothing is stored, so the caller reads the configuration again and retries. There is no version member to send for these entries: the service compares against the entries it read for this request. Observations is in preview release and is subject to change. |

Response (`PutIntelligenceConfigurationOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `accountId` | string | length 12..12; pattern `^[0-9]{12}$` | The AWS account ID this configuration applies to. |
| `intelligenceEnabled` | boolean |  | Whether Observations, which detects anomalies and correlates them into observations, is enabled for the account. It is false when the account has not enabled it. Observations is in preview release and is subject to change. |
| `kmsKeyArn` | string | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):kms:[a-z0-9-]+:[0-9]{12}:key/(?:(?:mrk-)?[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\|mrk-[0-9a-f]{32})$` | The currently active KMS key ARN for customer-managed encryption, if configured. |
| `updatedAt` | timestamp |  | ISO-8601 timestamp of the last update. |
| `createdAt` | timestamp |  | ISO-8601 timestamp of initial creation. |
| `notificationTargets` | list<[IntelligenceNotificationTargetEntry](shapes-1.md#intelligencenotificationtargetentry)> | length 0..10 | The destinations Intelligence notifications are sent to. Every entry carries its service-assigned targetId. Observations is in preview release and is subject to change. |
| `autoInvestigations` | list<[AutoInvestigationEntry](shapes-1.md#autoinvestigationentry)> | length 0..1 | The automatic-investigation entries for the account in this Region. Absent or empty means automatic investigations are off. Observations is in preview release and is subject to change. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `SearchPrincipals`

- Searches Identity Center for users and groups in a domain. The domain must be configured with Identity Center. To grant access to a result, pass its principalId to CreateAccessGrant with a principalType of IDC_USER for a user or IDC_GROUP for a group.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/SearchPrincipals` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni search-principals`
- boto3: `search_principals` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:SearchPrincipals`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `results`
- Read-only

Request (`SearchPrincipalsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | yes | pattern `^d-[0-9a-z]{1,25}$` | The ID of the domain to search within. |
| `searchQuery` | string | yes | length 1..128 | A search term to match against user names, display names, and IDs. Pass \* to list all principals. Maximum 128 characters. |
| `maxResults` | integer | no | range 1..100 | The maximum number of results to return. Defaults to 100. |
| `nextToken` | string | no |  | A token to retrieve the next page of results. Supply the same searchQuery used on the request that returned it. Tokens expire after 24 hours. |

Response (`SearchPrincipalsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `results` | list<[PrincipalSearchResult](shapes-1.md#principalsearchresult)> |  | The list of matching principals. |
| `nextToken` | string |  | A token to retrieve the next page of results, or null if there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `SearchPrincipals`, lines 18894-18916 of the model file, verbatim): Search principals by name

```json
          {
            "title": "Search principals by name",
            "documentation": "The following example searches a domain for principals whose name matches a text query. No nextToken is returned, so there are no more results. To grant access to a result, pass its principalId to CreateAccessGrant with a principalType of IDC_USER for a user or IDC_GROUP for a group. Payloads are shown as JSON; on the wire they are CBOR-encoded.",
            "input": {
              "domainId": "d-1a2b3c4d5e",
              "searchQuery": "jane"
            },
            "output": {
              "results": [
                {
                  "principalId": "94b6c7d8-1a2b-4c3d-9e4f-5a6b7c8d9e0f",
                  "principalType": "USER",
                  "displayName": "Jane Doe",
                  "userName": "jane.doe"
                },
                {
                  "principalId": "2f5a8c1b-6d3e-4f7a-8b9c-0d1e2f3a4b5c",
                  "principalType": "GROUP",
                  "displayName": "Jane's Analysts"
                }
              ]
            }
          }
```

### `StartExperimentRun`

- Starts a hosted run of an experiment. The service runs the dataset's cases against the given version of the experiment's target with an Amazon Bedrock AgentCore batch evaluation and scores them with the given evaluators. The run starts as RUNNING and ends as COMPLETED, or as DID_NOT_FINISH when it is stopped or fails. Use GetExperimentRun to check the run's progress. When the run has a rule, it gets a verdict when it ends. A target control starts a second, live control run alongside this one.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/StartExperimentRun` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni start-experiment-run`
- boto3: `start_experiment_run` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:StartExperimentRun`
- Idempotent

Request (`StartExperimentRunInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `experimentId` | string | yes | length 30..30; pattern `^exp-[0-9A-Z]{26}$` | The ID of the experiment to start the run in. |
| `clientToken` | string | no | length 1..64; pattern `^[!-~]+$` | Idempotency token for safe retries. Repeated requests with the same token return the original run instead of starting another. |
| `rule` | [ExperimentRule](shapes-2.md#experimentrule) | no |  | An optional rule. When present, the run gets a verdict when it ends. |
| `evaluators` | list<[ExperimentEvaluator](shapes-2.md#experimentevaluator)> | yes | length 1..20 | The evaluators to score the run with, from 1 to 10 for a hosted run. The run's rule can reference only these evaluators. |
| `target` | [TargetConfig](shapes-2.md#targetconfig) | yes |  | The version of the experiment's target to run. Hosted runs support only agentCoreRuntime. |
| `dataset` | [ExperimentRunDataset](shapes-1.md#experimentrundataset) | yes |  | The dataset to run, with source AGENTCORE, an id and a published version. Fails with FIELD_REQUIRED without a version, and the version cannot be DRAFT. Omit caseCount and contentHash. |
| `control` | [ControlSource](shapes-2.md#controlsource) | no |  | An optional control to compare the run with. A target control starts a second run on the same dataset alongside this one, which uses a second AgentCore batch evaluation and counts toward the experiment's run quota. Required by rules that use vsControl or paired metrics (RULE_CONTROL_REQUIRED). |
| `metadata` | map<string, string> | no | length ..50 | Additional details about what the run tested, beyond the target and dataset versions. |
| `description` | string | no | length 0..1024; pattern `^[^\p{C}]*$`; sensitive | An optional description of the run, up to 1024 characters with no control characters. Cannot be changed after the run starts. |

Response (`StartExperimentRunOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `run` | [ExperimentRunDetails](shapes-3.md#experimentrundetails) |  | The details of the started run, including its service-generated runId. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `StartTelemetryQuery`

- Starts a telemetry query within a session. Submits the provided query string for execution in the specified session. Use GetTelemetryQueryResults to poll for results and check query status.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/StartTelemetryQuery` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni start-telemetry-query`
- boto3: `start_telemetry_query` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:GetMetricData`, `cloudwatch:GetRecords`, `cloudwatch:ListMetrics`, `cloudwatch:StartTelemetryQuery`

Request (`StartTelemetryQueryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `queryString` | string | yes | length 1..64000 | The query string to execute. |
| `sessionId` | string | yes | length 1..64; pattern `^[a-z0-9-]+$` | The unique ID of the session. |

Response (`StartTelemetryQueryResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `queryId` | string | length 1..64; pattern `^[a-z0-9-]+$` | The unique ID of the query. |
| `sessionId` | string | length 1..64; pattern `^[a-z0-9-]+$` | The unique ID of the session. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `StartTelemetryQuery`, lines 20873-20884 of the model file, verbatim): Start a telemetry query

```json
          {
            "title": "Start a telemetry query",
            "documentation": "The following example submits a SQL query within a session and returns the query ID used to poll for results. Payloads are shown as JSON; on the wire they are CBOR-encoded.",
            "input": {
              "sessionId": "9f8c7d6e-5b4a-4c3d-9e2f-1a0b2c3d4e5f",
              "queryString": "SELECT `@timestamp`, `@message` FROM \"logs.default\" WHERE `@timestamp` BETWEEN NOW() - INTERVAL '1 HOUR' AND NOW() ORDER BY `@timestamp` DESC LIMIT 100"
            },
            "output": {
              "queryId": "3b2a1c0d-7e6f-4a5b-8c9d-0e1f2a3b4c5d",
              "sessionId": "9f8c7d6e-5b4a-4c3d-9e2f-1a0b2c3d4e5f"
            }
          }
```

### `StartTelemetryQuerySession`

- Starts a new telemetry query session. A session provides a logical grouping for one or more telemetry queries. The returned session ID is required when starting queries via StartTelemetryQuery.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/StartTelemetryQuerySession` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni start-telemetry-query-session`
- boto3: `start_telemetry_query_session` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:StartTelemetryQuerySession`

Request (`StartTelemetryQuerySessionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sessionName` | string | no | length 1..128; pattern `^([a-zA-Z0-9_-]+\|/aws/[a-zA-Z0-9_-]+(/[a-zA-Z0-9_-]+)?)$` | A human-readable name for the session. Names under `/aws/` are reserved for service integrations. |

Response (`StartTelemetryQuerySessionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `sessionId` | string | length 1..64; pattern `^[a-z0-9-]+$` | The unique ID of the session. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `StartTelemetryQuerySession`, lines 20979-20988 of the model file, verbatim): Start a telemetry query session

```json
          {
            "title": "Start a telemetry query session",
            "documentation": "The following example starts a session for grouping telemetry queries and returns its session ID. Payloads are shown as JSON; on the wire they are CBOR-encoded.",
            "input": {
              "sessionName": "prod-latency-investigation"
            },
            "output": {
              "sessionId": "9f8c7d6e-5b4a-4c3d-9e2f-1a0b2c3d4e5f"
            }
          }
```

### `StopExperimentRun`

- Stops a run. Applies to runs reported from the caller's code and to hosted runs. The run ends as DID_NOT_FINISH with statusReason STOPPED; a hosted run is STOPPING until its batch evaluation has stopped. Stopping a run that is STOPPING or has ended returns its current state. Fails with a ConflictException (RUN_TERMINAL) while a CompleteExperimentRun call is finishing the run; retry CompleteExperimentRun instead.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/StopExperimentRun` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni stop-experiment-run`
- boto3: `stop_experiment_run` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:StopExperimentRun`
- Idempotent

Request (`StopExperimentRunInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `experimentId` | string | yes | length 30..30; pattern `^exp-[0-9A-Z]{26}$` | The ID of the experiment the run belongs to. |
| `runId` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The ID of the run to stop. |
| `detail` | string | no | length ..1024; sensitive | An optional reason for stopping the run, stored as the run's statusDetail. For example, "agent unreachable after 5 consecutive errors". |

Response (`StopExperimentRunOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `run` | [ExperimentRunDetails](shapes-3.md#experimentrundetails) |  | The details of the run after the stop request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `StopExperimentRun`, lines 21065-21126 of the model file, verbatim): Stop a reported run

```json
          {
            "title": "Stop a reported run",
            "documentation": "The following example stops a run reported from the caller's code after the agent under test became unreachable. The run ends as DID_NOT_FINISH, and cases that were never reported count as not run. Payloads are shown as JSON; on the wire they are CBOR-encoded.",
            "input": {
              "experimentId": "exp-01JD8K3M5N7P9Q2R4S6T8V0W1X",
              "runId": "ci-build-4821",
              "detail": "agent unreachable after 5 consecutive errors"
            },
            "output": {
              "run": {
                "experimentId": "exp-01JD8K3M5N7P9Q2R4S6T8V0W1X",
                "runId": "ci-build-4821",
                "source": "REPORTED",
                "status": "DID_NOT_FINISH",
                "statusReason": "STOPPED",
                "statusDetail": "agent unreachable after 5 consecutive errors",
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
                "summary": {
                  "casesTotal": 50,
                  "casesReported": 20,
                  "casesDone": 20,
                  "passed": 0,
                  "failed": 0,
                  "completed": 20,
                  "targetError": 0,
                  "timedOut": 0,
                  "notScored": 0,
                  "notRun": 30,
                  "notScoredRate": 0.0
                },
                "caseRecordsWritten": 20,
                "createdAt": "2026-11-10T15:02:10Z",
                "startedAt": "2026-11-10T15:02:10Z",
                "completedAt": "2026-11-10T15:09:44Z",
                "updatedAt": "2026-11-10T15:09:44Z"
              }
            }
          }
```

### `StopTelemetryQuery`

- Stops a running telemetry query.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/StopTelemetryQuery` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni stop-telemetry-query`
- boto3: `stop_telemetry_query` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:StopTelemetryQuery`
- Idempotent

Request (`StopTelemetryQueryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `queryId` | string | yes | length 1..64; pattern `^[a-z0-9-]+$` | The unique ID of the query. |

Response (`StopTelemetryQueryResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `StopTelemetryQuery`, lines 21202-21209 of the model file, verbatim): Stop a running telemetry query

```json
          {
            "title": "Stop a running telemetry query",
            "documentation": "The following example stops a running query by its ID. Payloads are shown as JSON; on the wire they are CBOR-encoded.",
            "input": {
              "queryId": "3b2a1c0d-7e6f-4a5b-8c9d-0e1f2a3b4c5d"
            },
            "output": {}
          }
```

### `StopTelemetryQuerySession`

- Stops a telemetry query session. Terminates the specified session. After a session is stopped it cannot be reused.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/StopTelemetryQuerySession` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni stop-telemetry-query-session`
- boto3: `stop_telemetry_query_session` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:StopTelemetryQuerySession`
- Idempotent

Request (`StopTelemetryQuerySessionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sessionId` | string | yes | length 1..64; pattern `^[a-z0-9-]+$` | The unique ID of the session. |

Response (`StopTelemetryQuerySessionResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `StopTelemetryQuerySession`, lines 21266-21273 of the model file, verbatim): Stop a telemetry query session

```json
          {
            "title": "Stop a telemetry query session",
            "documentation": "The following example terminates the specified session. Payloads are shown as JSON; on the wire they are CBOR-encoded.",
            "input": {
              "sessionId": "9f8c7d6e-5b4a-4c3d-9e2f-1a0b2c3d4e5f"
            },
            "output": {}
          }
```

### `SubmitFeedback`

- This operation is in preview release for Amazon CloudWatch Omni and is subject to change. Sends feedback about the CloudWatch Omni observability experience. Describe what was helpful, wrong, or missing in the `text` member. The feedback is recorded against the calling account, which is taken from the caller's identity rather than from the request.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/SubmitFeedback` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni submit-feedback`
- boto3: `submit_feedback` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:SubmitFeedback`

Request (`SubmitFeedbackInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | string | yes | length 1..8192; sensitive | The feedback to record, as free text — what was helpful, wrong, or missing. A request that omits it, or whose value is only whitespace, returns a ValidationException. |

Response (`SubmitFeedbackOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `SubmitFeedback`, lines 21371-21378 of the model file, verbatim): Send free-text feedback

```json
          {
            "title": "Send free-text feedback",
            "documentation": "The following example sends a free-text comment about an observability finding. Payloads are shown as JSON; on the wire they are CBOR-encoded.",
            "input": {
              "text": "The observation for the checkout service identified the wrong root cause."
            },
            "output": {}
          }
```

### `UpdateAccessProfile`

- Updates the name or description of an access profile. Only the provided fields are changed; omitted fields are left unchanged.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/UpdateAccessProfile` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni update-access-profile`
- boto3: `update_access_profile` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:UpdateAccessProfile`
- Idempotent

Request (`UpdateAccessProfileInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `spaceId` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique ID of the space. |
| `profileId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | The unique ID of the access profile to update. |
| `name` | string | no | length 1..256; pattern `^[a-zA-Z0-9 _.:/=+@-]+$` | A new name for the access profile. Omit to leave unchanged. |
| `description` | string | no | length ..1024 | A new description of the access profile. Omit to leave unchanged. |

Response (`UpdateAccessProfileOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `accessProfile` | [AccessProfile](shapes-1.md#accessprofile) |  | The access profile. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `UpdateAccessProfile`, lines 22188-22208 of the model file, verbatim): Update an access profile description

```json
          {
            "title": "Update an access profile description",
            "documentation": "The following example updates only the description of an access profile; the name is left unchanged. Payloads are shown as JSON; on the wire they are CBOR-encoded.",
            "input": {
              "spaceId": "a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d",
              "profileId": "analyst-readonly",
              "description": "Read-only access for analysts and on-call responders."
            },
            "output": {
              "accessProfile": {
                "profileId": "analyst-readonly",
                "spaceId": "a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d",
                "arn": "arn:aws:cloudwatch:us-east-1:123456789012:access-profile/analyst-readonly",
                "name": "Analyst read-only profile",
                "description": "Read-only access for analysts and on-call responders.",
                "createdAt": "2026-09-16T14:22:31Z",
                "updatedAt": "2026-09-17T09:11:52Z",
                "profileType": "CUSTOMER_MANAGED"
              }
            }
          }
```

### `UpdateAlert`

- Updates an existing alert. Only non-null fields overwrite existing values.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/UpdateAlert` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni update-alert`
- boto3: `update_alert` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:UpdateAlert`
- Idempotent

Request (`UpdateAlertInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `spaceId` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique ID of the space. |
| `alertId` | string | yes | length 32..32; pattern `^[0-9a-f]{32}$` | The alert to update. |
| `profileId` | string | no | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | The ID of the access profile associated with the alert. |
| `name` | string | no | length 1..256; pattern `^[a-zA-Z0-9_.@~()-]+$` | A new display name for the alert. Omit to leave the name unchanged (apply-if-present / PATCH). Same constraints as CreateAlert.name; the name is not the alert's identity, so a rename never changes the alertId. |
| `description` | string | no | length ..1024 | A new description of the alert. Omit to leave unchanged. |
| `rule` | [Rule](shapes-2.md#rule) | no |  | The rule that defines how the alert is evaluated. Omit to leave unchanged. For a telemetryRule, each of {@code query}, {@code condition}, {@code evaluation} and {@code noData} is replaced whole when present. For an sloRule, each of {@code sloId}, {@code condition}, {@code evaluation} and {@code noData} is applied only when supplied; omitted members keep their stored value, and a supplied block is replaced whole. Within any supplied block, an omitted optional member is cleared to unset (null/absent), not preserved from the stored alert or defaulted. The rule kind cannot change: supplying a sloRule for a telemetry alert, or a telemetryRule for an SLO alert, is a validation error. |
| `notificationsEnabled` | boolean | no |  | Whether actions (notifications) are enabled for this alert. Omitted = leave existing value unchanged. |
| `notificationRules` | list<[NotificationRule](shapes-1.md#notificationrule)> | no | length 0..5 | Replaces the entire notification rule list when present; full-replace, not merge. Omitted = leave existing rules unchanged. An empty list clears all rules (the alert keeps evaluating; only notifications stop). |

Response (`UpdateAlertOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `UpdateAlert`, lines 22299-22318 of the model file, verbatim): Raise an alert's thresholds

```json
          {
            "title": "Raise an alert's thresholds",
            "documentation": "The following example replaces only the condition of an alert's rule; the query, the evaluation cadence and the notification rules are left unchanged. A supplied condition is replaced whole rather than merged, so every threshold to keep is sent again. Payloads are shown as JSON; on the wire they are CBOR-encoded.",
            "input": {
              "spaceId": "a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d",
              "alertId": "c3d4e5f67a8b4c9d8e0f1a2b3c4d5e6f",
              "rule": {
                "telemetryRule": {
                  "condition": {
                    "thresholdMode": "FIELD_VALUE",
                    "thresholdField": "error_count",
                    "comparator": "GT",
                    "warningThreshold": 100.0,
                    "criticalThreshold": 400.0
                  }
                }
              }
            },
            "output": {}
          }
```

### `UpdateDomain`

- Updates a domain's name or identity provider configuration. Only the provided fields are changed; omitted fields are left unchanged. Renaming a domain also changes the endpoint URLs derived from its name.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/UpdateDomain` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni update-domain`
- boto3: `update_domain` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:UpdateDomain`
- Idempotent

Request (`UpdateDomainInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | yes | pattern `^d-[0-9a-z]{1,25}$` | The unique ID of the domain to update. |
| `name` | string | no | length 3..63; pattern `^[a-z0-9]+(-[a-z0-9]+)*$` | A new name for the domain. Omit to leave unchanged. Must be 3-63 characters: lowercase letters, numbers, and hyphens. It must begin and end with a letter or number and cannot contain consecutive hyphens. |
| `identityProviders` | list<[IdentityProvider](shapes-1.md#identityprovider)> | no | length 1..2 | The identity providers to configure for the domain. |
| `identityProviderConfiguration` | [IdentityProviderConfiguration](shapes-1.md#identityproviderconfiguration) | no |  | Identity provider configuration for the domain. |

Response (`UpdateDomainOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `domain` | [Domain](shapes-1.md#domain) |  | The details of the updated domain. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `UpdateDomain`, lines 22433-22464 of the model file, verbatim): Rename a domain

```json
          {
            "title": "Rename a domain",
            "documentation": "The following example performs a partial update that changes only the domain name; the omitted fields are left unchanged. Renaming the domain also updates the endpoint URLs derived from its name, and updatedAt advances past createdAt. Payloads are shown as JSON; on the wire they are CBOR-encoded.",
            "input": {
              "domainId": "d-1a2b3c4d5e",
              "name": "prod-observability-metrics"
            },
            "output": {
              "domain": {
                "domainId": "d-1a2b3c4d5e",
                "domainArn": "arn:aws:cloudwatch:us-east-1:123456789012:domain/d-1a2b3c4d5e",
                "name": "prod-observability-metrics",
                "identityProviders": [
                  "IDC"
                ],
                "identityProviderConfiguration": {
                  "identityCenterConfiguration": {
                    "identityCenterInstanceArn": "arn:aws:sso:::instance/ssoins-1234567890abcdef"
                  }
                },
                "domainEndpointUrl": "https://d-1a2b3c4d5e.cloudwatch-omni.global.app.aws",
                "customEndpointUrls": [
                  "https://prod-observability-metrics.cloudwatch-omni.global.app.aws"
                ],
                "identityCenterApplicationArn": "arn:aws:sso::123456789012:application/ssoins-1234567890abcdef/apl-0f9e8d7c6b5a4938",
                "region": "us-east-1",
                "createdAt": "2026-09-16T14:22:31Z",
                "updatedAt": "2026-09-17T09:11:52Z",
                "status": "ACTIVE"
              }
            }
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudwatchomni/service/2025-01-01/cloudwatchomni-2025-01-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudwatch.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry does not list these actions, but their own entries in the actions table link to the operation's API Reference page. `ListAnomalies`: `cloudwatch:ListAnomalies` (linked to https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_ListAnomalies.html) | `ListExperimentRuns`: `cloudwatch:ListExperimentRuns` (linked to https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_ListExperimentRuns.html) | `ListExperiments`: `cloudwatch:ListExperiments` (linked to https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_ListExperiments.html) | `ListLookups`: `cloudwatch:ListLookups` (linked to https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_ListLookups.html) | `ListObservations`: `cloudwatch:ListObservations` (linked to https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_ListObservations.html) | `ListOmniSlos`: `cloudwatch:ListOmniSlos` (linked to https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_ListOmniSlos.html) | `ListTelemetryFields`: `cloudwatch:ListTelemetryFields` (linked to https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_ListTelemetryFields.html) | `PutExperimentRunResults`: `cloudwatch:PutExperimentRunResults` (linked to https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_PutExperimentRunResults.html) | `StartExperimentRun`: `cloudwatch:StartExperimentRun` (linked to https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_StartExperimentRun.html) | `StartTelemetryQuery`: `cloudwatch:StartTelemetryQuery` (linked to https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_StartTelemetryQuery.html) | `StopExperimentRun`: `cloudwatch:StopExperimentRun` (linked to https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_StopExperimentRun.html) | `SubmitFeedback`: `cloudwatch:SubmitFeedback` (linked to https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_SubmitFeedback.html).
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/cloudwatchomni/2025-01-01/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published (counts for the whole service): the Service Authorization Reference JSON maps 26 operation(s) of this service to IAM actions that the documentation does not map (shown as "not listed"). The JSON states no license, so it is used only for a local cross-check and nothing from it is shown.
- 16 official example(s) of the operations on this page are not shown: the secret-pattern gate matched a value that is neither one of the documented AWS example credentials on its allowlist nor a value containing the uppercase placeholder marker `EXAMPLE`.
- Source: https://docs.aws.amazon.com/cli/latest/reference/cloudwatchomni/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
