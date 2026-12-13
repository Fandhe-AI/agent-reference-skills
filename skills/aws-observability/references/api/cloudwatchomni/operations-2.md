---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudwatchomni/service/2025-01-01/cloudwatchomni-2025-01-01.json
---

# CloudWatch Omni operations (cloudwatchomni) (part 2/4)

## Signature / Usage

Operations of `cloudwatchomni` (sdkId `CloudWatchOmni`, protocol `rpcv2Cbor`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `DeleteView`

- Deletes the specified view. Queries that reference the view fail after it is deleted. Managed views cannot be deleted.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/DeleteView` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni delete-view`
- boto3: `delete_view` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:DeleteView`
- Idempotent

Request (`DeleteViewRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 6..256; pattern `^view\.[a-z0-9][a-z0-9._-]{0,250}$` | The name of the view to delete. |

Response (`DeleteViewResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `DeleteView`, lines 6778-6785 of the model file, verbatim): Delete a view

```json
          {
            "title": "Delete a view",
            "documentation": "The following example deletes a view. The response body is empty. Queries that reference the view fail after it is deleted. Payloads are shown as JSON; on the wire they are CBOR-encoded.",
            "input": {
              "name": "view.service_errors"
            },
            "output": {}
          }
```

### `GetAccessGrant`

- Retrieves the full detail of a single AccessGrant by ID.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/GetAccessGrant` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni get-access-grant`
- boto3: `get_access_grant` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:GetAccessGrant`
- Read-only

Request (`GetAccessGrantInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `grantId` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the access grant to retrieve. |

Response (`GetAccessGrantOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `accessGrant` | [AccessGrant](shapes-2.md#accessgrant) |  | The full details of the access grant. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `GetAccessGrant`, lines 9085-9126 of the model file, verbatim): Get an access grant

```json
          {
            "title": "Get an access grant",
            "documentation": "The following example retrieves the full detail of a single access grant by ID. Payloads are shown as JSON; on the wire they are CBOR-encoded.",
            "input": {
              "grantId": "7f3e9d21-4c8b-4f6a-b1d2-3e4f5a6b7c8d"
            },
            "output": {
              "accessGrant": {
                "grantId": "7f3e9d21-4c8b-4f6a-b1d2-3e4f5a6b7c8d",
                "grantArn": "arn:aws:cloudwatch:us-east-1:123456789012:access-grant/7f3e9d21-4c8b-4f6a-b1d2-3e4f5a6b7c8d",
                "name": "analyst-read-access",
                "accountId": "123456789012",
                "domainId": "d-1a2b3c4d5e",
                "principal": {
                  "principalType": "IDC_USER",
                  "principalId": "94b6c7d8-1a2b-4c3d-9e4f-5a6b7c8d9e0f"
                },
                "permission": "CUSTOM",
                "grantType": "CUSTOMER_MANAGED",
                "createdBy": "arn:aws:iam::123456789012:role/ObservabilityAdmin",
                "createdAt": "2026-09-16T14:22:31Z",
                "updatedAt": "2026-09-16T14:22:31Z",
                "spaceId": "a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d",
                "scopedActions": [
                  {
                    "actions": [
                      "cloudwatch:GetOmniDashboard",
                      "cloudwatch:UpdateOmniDashboard"
                    ],
                    "resources": [
                      {
                        "resourceType": "OmniDashboard",
                        "resourceArns": [
                          "arn:aws:cloudwatch:us-east-1:123456789012:omni-dashboard/c3d4e5f6-7a8b-4c9d-8e0f-1a2b3c4d5e6f"
                        ]
                      }
                    ]
                  }
                ]
              }
            }
          }
```

### `GetAccessProfile`

- Retrieves an access profile by ID. The response indicates whether the calling principal is currently allowed to assume the profile.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/GetAccessProfile` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni get-access-profile`
- boto3: `get_access_profile` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:GetAccessProfile`
- Read-only

Request (`GetAccessProfileInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `spaceId` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique ID of the space. |
| `profileId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | The unique ID of the access profile. |

Response (`GetAccessProfileOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `accessProfile` | [AccessProfile](shapes-1.md#accessprofile) |  | The access profile. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `GetAccessProfile`, lines 9192-9212 of the model file, verbatim): Get an access profile

```json
          {
            "title": "Get an access profile",
            "documentation": "The following example retrieves an access profile by ID, including whether the calling principal is currently allowed to assume it. Payloads are shown as JSON; on the wire they are CBOR-encoded.",
            "input": {
              "spaceId": "a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d",
              "profileId": "analyst-readonly"
            },
            "output": {
              "accessProfile": {
                "profileId": "analyst-readonly",
                "spaceId": "a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d",
                "arn": "arn:aws:cloudwatch:us-east-1:123456789012:access-profile/analyst-readonly",
                "name": "Analyst read-only profile",
                "description": "Read-only access for analysts.",
                "createdAt": "2026-09-16T14:22:31Z",
                "updatedAt": "2026-09-16T14:22:31Z",
                "assumeStatus": "ALLOWED",
                "profileType": "CUSTOMER_MANAGED"
              }
            }
          }
```

### `GetAlert`

- Retrieves a single alert by its identifier. Use ListAlerts to enumerate alerts in the space.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/GetAlert` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni get-alert`
- boto3: `get_alert` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:GetAlert`
- Read-only

Request (`GetAlertInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `spaceId` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique ID of the space. |
| `alertId` | string | yes | length 32..32; pattern `^[0-9a-f]{32}$` | The alert to retrieve. |

Response (`GetAlertOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `alert` | [Alert](shapes-2.md#alert) |  | The full alert entity. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `GetAlert`, lines 9285-9353 of the model file, verbatim): Retrieve an alert

```json
          {
            "title": "Retrieve an alert",
            "documentation": "The following example retrieves an alert by its identifier, including the live evaluation state that CreateAlert does not report. Payloads are shown as JSON; on the wire they are CBOR-encoded.",
            "input": {
              "spaceId": "a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d",
              "alertId": "c3d4e5f67a8b4c9d8e0f1a2b3c4d5e6f"
            },
            "output": {
              "alert": {
                "name": "service-error-count-elevated",
                "alertId": "c3d4e5f67a8b4c9d8e0f1a2b3c4d5e6f",
                "description": "Alerts when a service logs more errors than its accepted rate.",
                "accountId": "123456789012",
                "spaceId": "a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d",
                "profileId": "analyst-readonly",
                "rule": {
                  "telemetryRule": {
                    "query": {
                      "language": "SQL",
                      "expression": "SELECT resource['attributes']['service.name'] AS service, COUNT(*) AS error_count FROM \"logs.default\" WHERE severityText = 'ERROR' GROUP BY service"
                    },
                    "condition": {
                      "thresholdMode": "FIELD_VALUE",
                      "thresholdField": "error_count",
                      "comparator": "GT",
                      "warningThreshold": 50.0,
                      "criticalThreshold": 200.0
                    },
                    "evaluation": {
                      "intervalSeconds": 300,
                      "pendingDurationSeconds": 600,
                      "recoveryDurationSeconds": 300
                    },
                    "noData": {
                      "treatAs": "NODATA"
                    }
                  }
                },
                "notificationStatus": "ENABLED",
                "state": {
                  "value": "CRITICAL",
                  "transitionedAt": "2026-09-17T09:11:52Z",
                  "contributorSummary": {
                    "warningCount": 3,
                    "criticalCount": 1
                  }
                },
                "notificationRules": [
                  {
                    "trigger": {
                      "stateValues": [
                        "CRITICAL"
                      ]
                    },
                    "target": {
                      "type": "slack",
                      "arn": "arn:aws:cloudwatch:us-east-1:123456789012:integration/a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d",
                      "metadata": {
                        "channel": "oncall-alerts"
                      }
                    }
                  }
                ],
                "createdAt": "2026-09-16T14:22:31Z",
                "updatedAt": "2026-09-17T09:11:52Z",
                "alertArn": "arn:aws:cloudwatch:us-east-1:123456789012:alert/c3d4e5f67a8b4c9d8e0f1a2b3c4d5e6f"
              }
            }
          }
```

### `GetContextGraph`

- Queries the context graph with filtering, traversal, and pagination support. Pagination note: nodes and edges are returned together as a coherent subgraph. Pagination cursors advance over nodes (the primary collection); each page includes all edges connecting nodes within that page. Callers should treat nodes as the paginated collection and edges as supplementary relationship data attached to those nodes.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/GetContextGraph` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni get-context-graph`
- boto3: `get_context_graph` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:GetContextGraph`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `nodes`
- Read-only

Request (`GetContextGraphInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nodeFilters` | [NodeFilters](shapes-2.md#nodefilters) | no |  | Criteria restricting which nodes are returned. |
| `edgeFilters` | [EdgeFilters](shapes-2.md#edgefilters) | no |  | Criteria restricting which edges are returned. |
| `startTime` | timestamp | yes |  | Start of the time range (UTC), inclusive. |
| `endTime` | timestamp | yes |  | End of the time range (UTC), inclusive. |
| `depth` | integer | no | range 0..3 | How many hops to traverse out from the nodes matched by nodeFilters. 0 returns only the matched nodes themselves. |
| `maxResults` | integer | no | range 1..1000 | The maximum number of nodes to return in a single page. |
| `maxEdgesPerNode` | integer | no | range 1..50 | The maximum number of edges to return per node, bounding the fan-out of a densely connected node. |
| `includeMetadata` | boolean | no |  | Whether to return the metadata block, semantics included, on each node and edge. Off by default because it costs an extra lookup per returned node. |
| `nextToken` | string | no | length 1..2048 | Pagination token from a previous response, to retrieve the next page. |

Response (`GetContextGraphOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nodes` | list<[Node](shapes-2.md#node)> | length 0..1000 | The page of nodes matching the request. This is the paginated collection. |
| `nextToken` | string | length 1..2048 | Pagination token for the next page; absent when there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `GetContextGraph`, lines 9499-9564 of the model file, verbatim): Return metric aggregation metadata

```json
          {
            "title": "Return metric aggregation metadata",
            "documentation": "The following example returns aggregation metadata for a metric stream observed on a service over a one-hour window. The metric attributes identify its producing service and instrumentation scope; additional data point dimensions can identify multiple time series. The metric lists the operations it measures, and the node's operationDetails gives the dimension sets that select each one. Payloads are shown as JSON; on the wire they are CBOR-encoded.",
            "input": {
              "nodeFilters": {
                "nodeId": "svc:checkout-service"
              },
              "startTime": "2026-09-16T00:00:00Z",
              "endTime": "2026-09-16T01:00:00Z",
              "depth": 0,
              "maxResults": 1,
              "includeMetadata": true
            },
            "output": {
              "nodes": [
                {
                  "nodeId": "svc:checkout-service",
                  "nodeType": "SERVICE",
                  "name": "checkout-service",
                  "nodeProperties": {
                    "region": "us-east-1",
                    "cloudProvider": "aws",
                    "sourceAccountId": "123456789012",
                    "namespace": "ecommerce"
                  },
                  "signalTypes": [
                    "METRICS",
                    "TRACES"
                  ],
                  "sources": [
                    "TELEMETRY"
                  ],
                  "operationDetails": {
                    "POST /checkout": [
                      {
                        "http.request.method": "POST",
                        "http.route": "/checkout"
                      }
                    ]
                  },
                  "metadata": {
                    "metrics": [
                      {
                        "name": "http.server.request.duration",
                        "metricType": "histogram",
                        "attributes": {
                          "@resource.service.name": "checkout-service",
                          "@resource.service.namespace": "ecommerce",
                          "@instrumentation.@name": "io.opentelemetry.tomcat-10.0"
                        },
                        "semantics": {
                          "unit": "s"
                        },
                        "aggregationTemporality": "cumulative",
                        "operations": [
                          "POST /checkout"
                        ]
                      }
                    ]
                  },
                  "firstObservedAt": "2026-09-16T00:03:00Z",
                  "lastObservedAt": "2026-09-16T00:58:00Z"
                }
              ]
            }
          }
```

### `GetDomain`

- Retrieves the details of a domain by ID.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/GetDomain` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni get-domain`
- boto3: `get_domain` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:GetDomain`
- Read-only

Request (`GetDomainInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | yes | pattern `^d-[0-9a-z]{1,25}$` | The unique ID of the domain. |

Response (`GetDomainOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `domain` | [Domain](shapes-1.md#domain) |  | The details of the domain. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `GetDomain`, lines 9705-9735 of the model file, verbatim): Get a domain

```json
          {
            "title": "Get a domain",
            "documentation": "The following example retrieves the configuration and status of an Identity Center domain by its ID. Payloads are shown as JSON; on the wire they are CBOR-encoded.",
            "input": {
              "domainId": "d-1a2b3c4d5e"
            },
            "output": {
              "domain": {
                "domainId": "d-1a2b3c4d5e",
                "domainArn": "arn:aws:cloudwatch:us-east-1:123456789012:domain/d-1a2b3c4d5e",
                "name": "prod-observability",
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
                  "https://prod-observability.cloudwatch-omni.global.app.aws"
                ],
                "identityCenterApplicationArn": "arn:aws:sso::123456789012:application/ssoins-1234567890abcdef/apl-0f9e8d7c6b5a4938",
                "region": "us-east-1",
                "createdAt": "2026-09-16T14:22:31Z",
                "updatedAt": "2026-09-16T14:22:31Z",
                "status": "ACTIVE"
              }
            }
          }
```

### `GetDomainAccessGrantForOrganization`

- Retrieves the full detail of a single organization access grant by ID.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/GetDomainAccessGrantForOrganization` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni get-domain-access-grant-for-organization`
- boto3: `get_domain_access_grant_for_organization` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:GetDomainAccessGrantForOrganization`
- Read-only

Request (`GetDomainAccessGrantForOrganizationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `grantId` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the access grant to retrieve. |

Response (`GetDomainAccessGrantForOrganizationOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `accessGrant` | [OrganizationAccessGrant](shapes-1.md#organizationaccessgrant) |  | The retrieved organization access grant. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `GetDomainAccessGrantForOrganization`, lines 9771-9794 of the model file, verbatim): Get an organization domain access grant

```json
          {
            "title": "Get an organization domain access grant",
            "documentation": "The following example retrieves the full detail of a single organization domain access grant by ID. Payloads are shown as JSON; on the wire they are CBOR-encoded.",
            "input": {
              "grantId": "7f3e9d21-4c8b-4f6a-b1d2-3e4f5a6b7c8d"
            },
            "output": {
              "accessGrant": {
                "grantId": "7f3e9d21-4c8b-4f6a-b1d2-3e4f5a6b7c8d",
                "grantArn": "arn:aws:cloudwatch:us-east-1:123456789012:organization-access-grant/7f3e9d21-4c8b-4f6a-b1d2-3e4f5a6b7c8d",
                "name": "org-domain-admin",
                "domainId": "d-1a2b3c4d5e",
                "principal": {
                  "principalType": "IDC_USER",
                  "principalId": "94b6c7d8-1a2b-4c3d-9e4f-5a6b7c8d9e0f"
                },
                "permission": "ADMIN",
                "grantType": "CUSTOMER_MANAGED",
                "createdBy": "arn:aws:iam::123456789012:role/ObservabilityAdmin",
                "createdAt": "2026-09-16T14:22:31Z",
                "updatedAt": "2026-09-16T14:22:31Z"
              }
            }
          }
```

### `GetDomainForOrganization`

- Retrieves the details of an organization domain by ID.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/GetDomainForOrganization` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni get-domain-for-organization`
- boto3: `get_domain_for_organization` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:GetDomainForOrganization`
- Read-only

Request (`GetDomainForOrganizationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | yes | pattern `^d-[0-9a-z]{1,25}$` | The ID of the organization domain. |

Response (`GetDomainForOrganizationOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `organizationDomain` | [OrganizationDomain](shapes-1.md#organizationdomain) |  | The details of the organization domain. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `GetDomainForOrganization`, lines 9860-9893 of the model file, verbatim): Get an organization domain

```json
          {
            "title": "Get an organization domain",
            "documentation": "The following example retrieves the configuration and status of an organization-scoped domain by its ID. Payloads are shown as JSON; on the wire they are CBOR-encoded.",
            "input": {
              "domainId": "d-9z8y7x6w5v"
            },
            "output": {
              "organizationDomain": {
                "domainId": "d-9z8y7x6w5v",
                "domainArn": "arn:aws:cloudwatch:us-east-1:123456789012:organization-domain/d-9z8y7x6w5v",
                "name": "prod-observability-org",
                "domainEndpointUrl": "https://d-9z8y7x6w5v.cloudwatch-omni.global.app.aws",
                "customEndpointUrls": [
                  "https://prod-observability-org.cloudwatch-omni.global.app.aws"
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
                "updatedAt": "2026-09-16T14:22:31Z"
              }
            }
          }
```

### `GetExperiment`

- Retrieves the details of an experiment by ID. The response includes the experiment's target, type, configuration, run count, latest run, and baseline run. To read the experiment's tags, call ListTagsForResource with its ARN. Use ListExperiments to enumerate experiments.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/GetExperiment` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni get-experiment`
- boto3: `get_experiment` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:GetExperiment`
- Read-only

Request (`GetExperimentInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `experimentId` | string | yes | length 30..30; pattern `^exp-[0-9A-Z]{26}$` | The ID of the experiment. |

Response (`GetExperimentOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `experiment` | [ExperimentDetails](shapes-3.md#experimentdetails) |  | The details of the experiment, including its run count and latest run. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `GetExperiment`, lines 9986-10039 of the model file, verbatim): Get an experiment

```json
          {
            "title": "Get an experiment",
            "documentation": "The following example retrieves an experiment that has three runs. The latest run was reported from a CI build and passed its rule. Payloads are shown as JSON; on the wire they are CBOR-encoded.",
            "input": {
              "experimentId": "exp-01JC8Z5V7Q3M9K2T4R6W8Y0ABC"
            },
            "output": {
              "experiment": {
                "experimentId": "exp-01JC8Z5V7Q3M9K2T4R6W8Y0ABC",
                "experimentArn": "arn:aws:cloudwatch:us-east-1:123456789012:experiment/exp-01JC8Z5V7Q3M9K2T4R6W8Y0ABC",
                "name": "Travel agent regression suite",
                "description": "Checks booking accuracy before each release.",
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
                "latestRun": {
                  "runId": "ci-build-4821",
                  "source": "REPORTED",
                  "status": "COMPLETED",
                  "role": "TARGET",
                  "producerKind": "SDK",
                  "targetVersion": "7",
                  "datasetSource": "AGENTCORE",
                  "datasetId": "travel-bookings-v2",
                  "ruleName": "release-gate",
                  "verdict": "PASSED",
                  "verdictReasonCode": "PASSED",
                  "casesTotal": 50,
                  "passed": 47,
                  "createdAt": "2026-11-11T09:05:12Z",
                  "completedAt": "2026-11-11T09:18:40Z"
                },
                "baselineRunId": "ci-build-4790",
                "createdAt": "2026-11-10T14:22:31Z",
                "updatedAt": "2026-11-10T16:03:08Z"
              }
            }
          }
```

### `GetExperimentRun`

- Retrieves the details of a run. The response includes the run's status, progress, case summary, evaluator metrics and, when it has a rule, its verdict and the checks behind it. For a hosted run, it also includes the batch evaluation's progress.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/GetExperimentRun` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni get-experiment-run`
- boto3: `get_experiment_run` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:GetExperimentRun`
- Read-only

Request (`GetExperimentRunInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `experimentId` | string | yes | length 30..30; pattern `^exp-[0-9A-Z]{26}$` | The ID of the experiment the run belongs to. |
| `runId` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The ID of the run to retrieve. |

Response (`GetExperimentRunOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `run` | [ExperimentRunDetails](shapes-3.md#experimentrundetails) |  | The details of the run in its current state. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `GetExperimentRun`, lines 10102-10224 of the model file, verbatim): Get a completed hosted run

```json
          {
            "title": "Get a completed hosted run",
            "documentation": "The following example returns a hosted run that has completed and passed its rule. Payloads are shown as JSON; on the wire they are CBOR-encoded.",
            "input": {
              "experimentId": "exp-01JD8K3M5N7P9Q2R4S6T8V0W1X",
              "runId": "run-01JD8M2A4C6E8G0J2K4M6P8R0T"
            },
            "output": {
              "run": {
                "experimentId": "exp-01JD8K3M5N7P9Q2R4S6T8V0W1X",
                "runId": "run-01JD8M2A4C6E8G0J2K4M6P8R0T",
                "source": "HOSTED",
                "status": "COMPLETED",
                "role": "TARGET",
                "producerPrincipal": "arn:aws:iam::123456789012:role/ReleaseAutomation",
                "target": {
                  "agentCoreRuntime": {
                    "endpointArn": "arn:aws:bedrock-agentcore:us-east-1:123456789012:runtime/support_agent-a1B2c3D4e5/runtime-endpoint/production",
                    "version": "7"
                  }
                },
                "dataset": {
                  "source": "AGENTCORE",
                  "id": "support-faq-dataset",
                  "version": "3",
                  "caseCount": 120,
                  "contentHash": "sha256:3b7e9f2a1c4d6e8f0a2b4c6d8e0f1a3b5c7d9e1f3a5b7c9d1e3f5a7b9c1d3e5f"
                },
                "evaluators": [
                  {
                    "evaluatorId": "Builtin.Helpfulness",
                    "ratingScale": "NUMERIC"
                  }
                ],
                "rule": {
                  "source": "INLINE",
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
                "metadata": {
                  "modelId": "anthropic.claude-sonnet",
                  "promptVersion": "v3"
                },
                "description": "Release candidate with the v3 support prompt",
                "summary": {
                  "casesTotal": 120,
                  "casesReported": 120,
                  "casesDone": 120,
                  "passed": 114,
                  "failed": 6,
                  "completed": 0,
                  "targetError": 0,
                  "timedOut": 0,
                  "notScored": 0,
                  "notRun": 0,
                  "passRate": 0.95,
                  "notScoredRate": 0.0
                },
                "metrics": [
                  {
                    "evaluatorId": "Builtin.Helpfulness",
                    "average": 0.84,
                    "min": 0.41,
                    "max": 1.0,
                    "scoredCount": 120,
                    "passedCount": 114
                  }
                ],
                "caseRecordsWritten": 120,
                "verdict": "PASSED",
                "verdictReasonCode": "PASSED",
                "verdictReason": "pass rate 95% (required 90%)",
                "checks": [
                  {
                    "metric": {
                      "passRate": {}
                    },
                    "bound": {
                      "min": 0.9
                    },
                    "observed": 0.95,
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
                "createdAt": "2026-11-10T14:22:31Z",
                "startedAt": "2026-11-10T14:22:34Z",
                "completedAt": "2026-11-10T14:41:05Z",
                "updatedAt": "2026-11-10T14:41:05Z"
              }
            }
          }
```

### `GetIntegration`

- Returns the details of a single integration, identified by its identifier, Amazon Resource Name, or name.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/GetIntegration` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni get-integration`
- boto3: `get_integration` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:GetIntegration`
- Read-only

Request (`GetIntegrationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identifier` | [IntegrationIdentifier](shapes-1.md#integrationidentifier) | yes |  | Identifies the integration to return — exactly one of integrationId, integrationArn, or integrationName. |

Response (`GetIntegrationOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `integration` | [Integration](shapes-2.md#integration) |  | The details of the requested integration. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `GetIntegration`, lines 10294-10314 of the model file, verbatim): Get an integration by id

```json
          {
            "title": "Get an integration by id",
            "documentation": "The following example returns the integration with the given id. Payloads are shown as JSON; on the wire they are CBOR-encoded.",
            "input": {
              "identifier": {
                "integrationId": "a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d"
              }
            },
            "output": {
              "integration": {
                "integrationId": "a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d",
                "integrationArn": "arn:aws:cloudwatch:us-east-1:123456789012:integration/a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d",
                "integrationType": "AWS_INTEGRATION",
                "name": "my-aws-integration",
                "status": "ACTIVE",
                "roleArn": "arn:aws:iam::123456789012:role/service-role/CloudWatchIntegrationRole",
                "createdAt": "2026-09-16T00:03:00Z",
                "updatedAt": "2026-09-16T00:03:00Z"
              }
            }
          }
```

### `GetIntelligenceConfiguration`

- Retrieves the intelligence configuration for the calling account in the current Region. The account is the account of the caller's credentials; the request does not name it. If the account has no configuration yet, the response is the default configuration, with intelligenceEnabled set to false.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/GetIntelligenceConfiguration` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni get-intelligence-configuration`
- boto3: `get_intelligence_configuration` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:GetIntelligenceConfiguration`
- Read-only

Request (`GetIntelligenceConfigurationInput`):

(no members)

Response (`GetIntelligenceConfigurationOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `accountId` | string | length 12..12; pattern `^[0-9]{12}$` | The AWS account ID this configuration applies to. |
| `intelligenceEnabled` | boolean |  | Whether Observations, which detects anomalies and correlates them into observations, is enabled for the account. It is false when the account has not enabled it. Observations is in preview release and is subject to change. |
| `kmsKeyArn` | string | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):kms:[a-z0-9-]+:[0-9]{12}:key/(?:(?:mrk-)?[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\|mrk-[0-9a-f]{32})$` | The currently active KMS key ARN for customer-managed encryption, if configured. |
| `updatedAt` | timestamp |  | ISO-8601 timestamp of the last update. |
| `createdAt` | timestamp |  | ISO-8601 timestamp of initial creation. |
| `notificationTargets` | list<[IntelligenceNotificationTargetEntry](shapes-1.md#intelligencenotificationtargetentry)> | length 0..10 | The destinations Intelligence notifications are sent to. Every entry carries its service-assigned targetId. Observations is in preview release and is subject to change. |
| `autoInvestigations` | list<[AutoInvestigationEntry](shapes-1.md#autoinvestigationentry)> | length 0..1 | The automatic-investigation entries for the account in this Region. Absent or empty means automatic investigations are off. Observations is in preview release and is subject to change. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `GetIntelligenceConfiguration`, lines 10376-10419 of the model file, verbatim): Retrieve the intelligence configuration

```json
          {
            "title": "Retrieve the intelligence configuration",
            "documentation": "The following example retrieves the intelligence configuration for the calling account. The request carries no parameters; the account is taken from the caller identity. Payloads are shown as JSON; on the wire they are CBOR-encoded.",
            "input": {},
            "output": {
              "accountId": "123456789012",
              "intelligenceEnabled": true,
              "kmsKeyArn": "arn:aws:kms:us-east-1:123456789012:key/1a2b3c4d-5e6f-4a3b-8c9d-0e1f2a3b4c5d",
              "createdAt": "2026-01-15T08:30:00Z",
              "updatedAt": "2026-09-16T12:05:00Z",
              "notificationTargets": [
                {
                  "targetId": "k3m9q2x7v1",
                  "target": {
                    "type": "slack",
                    "arn": "arn:aws:cloudwatch:us-east-1:123456789012:integration/a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d",
                    "metadata": {
                      "channel": "checkout-oncall",
                      "channelId": "C0123456789"
                    }
                  },
                  "filter": {
                    "services": [
                      "checkout-service"
                    ],
                    "minimumSeverity": "HIGH"
                  }
                },
                {
                  "targetId": "p8w4t6z0n5",
                  "target": {
                    "type": "sns",
                    "arn": "arn:aws:sns:us-east-1:123456789012:checkout-oncall"
                  }
                }
              ],
              "autoInvestigations": [
                {
                  "integrationArn": "arn:aws:cloudwatch:us-east-1:123456789012:integration/f0e1d2c3-b4a5-4968-8776-655443322110",
                  "minimumSeverity": "HIGH"
                }
              ]
            }
          }
```

### `GetLookup`

- Returns the metadata of the specified lookup table.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/GetLookup` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni get-lookup`
- boto3: `get_lookup` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:GetLookup`
- Read-only

Request (`GetLookupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identifier` | string | yes | length 25..25 | The id of the lookup table to return. |

Response (`GetLookupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `name` | string | length 1..128; pattern `^[a-z_][a-z0-9_]*$` | The name of the lookup table. |
| `arn` | string | length 1..2048; pattern `^arn:.+$` | The ARN of the lookup table. |
| `description` | string | length ..1024 | The description of the lookup table. |
| `columns` | list<string> | length ..100 | The column names, in header order. |
| `rowCount` | long |  | The number of data rows, excluding the CSV header record. |
| `sizeBytes` | long |  | The size in bytes of the CSV content the table was last written from. |
| `kmsKeyArn` | string | pattern `^arn:aws[a-zA-Z-]*:kms:[a-z0-9-]+:[0-9]{12}:key/(mrk-)?[a-f0-9-]+$` | The ARN of the customer managed KMS key the lookup table's content is encrypted with, if one was supplied when the table was created. |
| `createdAt` | timestamp |  | The timestamp when the lookup table was created. |
| `updatedAt` | timestamp |  | The timestamp when the lookup table's content was last written. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `GetLookup`, lines 10517-10536 of the model file, verbatim): Get a lookup table

```json
          {
            "title": "Get a lookup table",
            "documentation": "The following example returns a lookup table's metadata. Payloads are shown as JSON; on the wire they are CBOR-encoded.",
            "input": {
              "identifier": "3k7f2m9qx4pd8w1n6v0b5j2tz"
            },
            "output": {
              "name": "service_owners",
              "arn": "arn:aws:cloudwatch:us-east-1:123456789012:lookup/service_owners/3k7f2m9qx4pd8w1n6v0b5j2tz",
              "description": "Owning team per service",
              "columns": [
                "service",
                "team"
              ],
              "rowCount": 2,
              "sizeBytes": 48,
              "createdAt": "2026-10-18T09:05:12Z",
              "updatedAt": "2026-10-20T14:22:31Z"
            }
          }
```

### `GetLookupData`

- Returns the content of the specified lookup table as CSV.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/GetLookupData` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni get-lookup-data`
- boto3: `get_lookup_data` (client `cloudwatchomni`)
- IAM actions: not listed in the Service Authorization Reference
- Read-only

Request (`GetLookupDataRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identifier` | string | yes | length 25..25 | The id of the lookup table whose content to return. |

Response (`GetLookupDataResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `rows` | string | length 1..10485760; sensitive | The content of the lookup table in CSV: a header record of the column names, then one record per row. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `GetLookupData`, lines 10569-10578 of the model file, verbatim): Read a lookup table's content

```json
          {
            "title": "Read a lookup table's content",
            "documentation": "The following example returns every row of a lookup table as CSV, led by a header record of the column names. Payloads are shown as JSON; on the wire they are CBOR-encoded.",
            "input": {
              "identifier": "3k7f2m9qx4pd8w1n6v0b5j2tz"
            },
            "output": {
              "rows": "service,team\ncheckout,payments\nsearch,discovery\n"
            }
          }
```

### `GetOmniDashboard`

- Retrieves a dashboard by ID within a space.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/GetOmniDashboard` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni get-omni-dashboard`
- boto3: `get_omni_dashboard` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:GetOmniDashboard`
- Read-only

Request (`GetOmniDashboardInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `spaceId` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique ID of the space. |
| `dashboardId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique ID of the dashboard. |

Response (`GetOmniDashboardOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `omniDashboard` | [OmniDashboard](shapes-1.md#omnidashboard) |  | The dashboard. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `GetOmniDashboard`, lines 10728-10750 of the model file, verbatim): Get a dashboard

```json
          {
            "title": "Get a dashboard",
            "documentation": "The following example retrieves a dashboard by ID within a space, including its full body. Payloads are shown as JSON; on the wire they are CBOR-encoded.",
            "input": {
              "spaceId": "a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d",
              "dashboardId": "c3d4e5f6-7a8b-4c9d-8e0f-1a2b3c4d5e6f"
            },
            "output": {
              "omniDashboard": {
                "dashboardId": "c3d4e5f6-7a8b-4c9d-8e0f-1a2b3c4d5e6f",
                "arn": "arn:aws:cloudwatch:us-east-1:123456789012:omni-dashboard/c3d4e5f6-7a8b-4c9d-8e0f-1a2b3c4d5e6f",
                "name": "service-health-overview",
                "body": "{\"panels\":[{\"type\":\"markdown\",\"title\":\"Overview\",\"layout\":{\"x\":0,\"y\":0,\"w\":60,\"h\":120},\"config\":{\"content\":\"Service health for OrderProcessor.\"}},{\"type\":\"explore\",\"title\":\"Lambda errors\",\"layout\":{\"x\":0,\"y\":120,\"w\":60,\"h\":400},\"config\":{\"queries\":[{\"queryId\":\"A\",\"queryLanguage\":\"promql\",\"queryString\":\"sum(rate(aws_lambda_errors_sum{function_name=\\\"OrderProcessor\\\"}[5m]))\"}],\"visualization\":\"line\"}}]}",
                "createdBy": "arn:aws:iam::123456789012:role/ObservabilityAdmin",
                "description": "Overview of service health metrics.",
                "tags": {
                  "Team": "observability"
                },
                "createdAt": "2026-09-16T14:22:31Z",
                "updatedAt": "2026-09-16T14:22:31Z"
              }
            }
          }
```

### `GetOmniSlo`

- Retrieves a single service level objective (SLO) by its identifier, including its definition and its current state. The state reports the measurement taken when the state last changed, not a live figure. Use ListOmniSlos to enumerate the SLOs in a space.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/GetOmniSlo` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni get-omni-slo`
- boto3: `get_omni_slo` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:GetOmniSlo`
- Read-only

Request (`GetOmniSloInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `spaceId` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique ID of the space that owns the SLO. |
| `sloId` | string | yes | length 32..32; pattern `^[0-9a-f]{32}$` | The identifier of the SLO to retrieve. |

Response (`GetOmniSloOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `slo` | [OmniSlo](shapes-2.md#omnislo) |  | The full SLO entity, including its current state. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `GetOmniSlo`, lines 10823-10884 of the model file, verbatim): Retrieve an SLO

```json
          {
            "title": "Retrieve an SLO",
            "documentation": "The following example retrieves a request-based SLO by its identifier. The state reports the measurement taken when the state last changed: 75.1 percent of the error budget, counted in events, had been consumed, which reached the warning ratio of 0.75, so the SLO entered the WARNING state. Payloads are shown as JSON; on the wire they are CBOR-encoded.",
            "input": {
              "spaceId": "a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d",
              "sloId": "9f8e7d6c5b4a49382716051a2b3c4d5e"
            },
            "output": {
              "slo": {
                "name": "checkout-api-availability",
                "sloId": "9f8e7d6c5b4a49382716051a2b3c4d5e",
                "description": "99.9 percent of checkout API requests succeed over a rolling 30 days.",
                "accountId": "123456789012",
                "spaceId": "a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d",
                "serviceAttributes": {
                  "serviceName": "checkout-api",
                  "serviceNamespace": "retail",
                  "cloudProvider": "aws",
                  "cloudAccountId": "123456789012",
                  "cloudRegion": "us-east-1",
                  "deploymentEnvironmentName": "prod"
                },
                "sli": {
                  "events": {
                    "good": {
                      "language": "PROMQL",
                      "expression": "sum(increase({\"http.server.request.duration_count\", \"service.name\"=\"checkout-api\", \"http.response.status_code\"!~\"5..\"}[$__interval]))"
                    },
                    "total": {
                      "language": "PROMQL",
                      "expression": "sum(increase({\"http.server.request.duration_count\", \"service.name\"=\"checkout-api\"}[$__interval]))"
                    }
                  }
                },
                "objective": {
                  "target": 99.9,
                  "warningBudgetConsumedRatio": 0.75,
                  "timeWindow": {
                    "rolling": {
                      "days": 30
                    }
                  }
                },
                "revision": 1,
                "state": {
                  "value": "WARNING",
                  "transitionedAt": "2026-11-15T21:04:00Z",
                  "stateTransitionMeasurement": {
                    "attainment": 99.925,
                    "errorBudgetConsumedRatio": 0.751,
                    "errorBudget": {
                      "unit": "EVENTS",
                      "total": 1240.0,
                      "consumed": 931.0
                    }
                  }
                },
                "updatedAt": "2026-11-02T09:15:42Z",
                "sloArn": "arn:aws:cloudwatch:us-east-1:123456789012:omni-slo/9f8e7d6c5b4a49382716051a2b3c4d5e"
              }
            }
          }
```

### `GetSpace`

- Retrieves the details of a space by ID.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/GetSpace` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni get-space`
- boto3: `get_space` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:GetSpace`
- Read-only

Request (`GetSpaceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `spaceId` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique ID of the space. |

Response (`GetSpaceOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `space` | [Space](shapes-2.md#space) |  | The details of the space. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `GetSpace`, lines 10957-10982 of the model file, verbatim): Get a space

```json
          {
            "title": "Get a space",
            "documentation": "The following example retrieves the details of a space by ID. Payloads are shown as JSON; on the wire they are CBOR-encoded.",
            "input": {
              "spaceId": "a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d"
            },
            "output": {
              "space": {
                "spaceId": "a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d",
                "name": "prod-observability",
                "spaceArn": "arn:aws:cloudwatch:us-east-1:123456789012:space/a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d",
                "domainArn": "arn:aws:cloudwatch:us-east-1:123456789012:domain/d-1a2b3c4d5e",
                "region": "us-east-1",
                "ownerAccountId": "123456789012",
                "dataAccessRoleArn": "arn:aws:iam::123456789012:role/CloudWatchSpaceDataAccessRole",
                "agentCoreEvaluationRoleArn": "arn:aws:iam::123456789012:role/CloudWatchAgentCoreEvaluationRole",
                "createdAt": "2026-09-16T14:22:31Z",
                "updatedAt": "2026-09-16T14:22:31Z",
                "status": "ACTIVE",
                "encryptionConfiguration": {
                  "encryptionStrategy": "CUSTOMER_MANAGED",
                  "kmsKeyArn": "arn:aws:kms:us-east-1:123456789012:key/1a2b3c4d-5e6f-4a3b-8c9d-0e1f2a3b4c5d"
                }
              }
            }
          }
```

### `GetSpaceCredentialsForOrganization`

- Returns temporary credentials for a space in an organization member account. The credentials are valid for one hour. The caller must be the organization's management account or a delegated administrator with access to the target space. The target account must be an active member of the same organization as the domain, and the space must already exist.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/GetSpaceCredentialsForOrganization` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni get-space-credentials-for-organization`
- boto3: `get_space_credentials_for_organization` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:GetSpaceCredentialsForOrganization`

Request (`GetSpaceCredentialsForOrganizationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `context` | [SpaceCredentialRequestContext](shapes-2.md#spacecredentialrequestcontext) | yes |  | Context for credential resolution. |
| `credentialType` | [OrganizationCredentialType](shapes-1.md#organizationcredentialtype) | yes |  | Selects which member-account credential to return. |

Response (`GetSpaceCredentialsForOrganizationOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `credentials` | [AwsCredentials](shapes-1.md#awscredentials) | sensitive | The temporary AWS credentials for the space. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `GetSpaceCredentialsForOrganization`, lines 11033-11050 of the model file, verbatim): Get space credentials for an organization member account

```json
          {
            "title": "Get space credentials for an organization member account",
            "documentation": "The following example returns temporary, space-scoped AWS credentials for an existing space in an organization member account, selected by spaceId. The credentials are valid for one hour, as reflected by the expiration timestamp. Payloads are shown as JSON; on the wire they are CBOR-encoded.",
            "input": {
              "context": {
                "spaceId": "a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d"
              },
              "credentialType": "SPACE_OPERATION"
            },
            "output": {
              "credentials": {
                "accessKeyId": "ASIAIOSFODNN7EXAMPLE",
                "secretAccessKey": "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY",
                "sessionToken": "IQoJb3JpZ2luX2VjEXAMPLESESSIONTOKEN1234567890",
                "expiration": "2026-09-16T15:22:31Z"
              }
            }
          }
```

### `GetSpaceDataAccess`

- Returns temporary credentials for working with data in a space, limited to the actions you request. The credentials allow only the requested actions that can be granted in the space and that your access grants allow. Requested actions that cannot be conferred are ignored rather than rejected.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/GetSpaceDataAccess` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni get-space-data-access`
- boto3: `get_space_data_access` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:GetSpaceDataAccess`

Request (`GetSpaceDataAccessInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `spaceId` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique ID of the space to return credentials for. |
| `targetScopes` | list<[DataAccessTarget](shapes-1.md#dataaccesstarget)> | yes | length 1..10 | The actions to include in the credentials, grouped by service. |
| `durationSeconds` | integer | no | range 900..3600 | The lifetime of the credentials, in seconds. Defaults to 3600. |
| `auditContext` | map<string, string> | no | length ..10 | Caller-supplied key-value pairs that are recorded for auditing. They do not affect authorization or the permissions of the credentials. |

Response (`GetSpaceDataAccessOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `credentials` | [AwsCredentials](shapes-1.md#awscredentials) | sensitive | The temporary AWS credentials for the space. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`PolicyTooLargeException`](shapes-1.md#policytoolargeexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `GetSpaceDataAccess`, lines 11125-11156 of the model file, verbatim): Get data credentials for log queries

```json
          {
            "title": "Get data credentials for log queries",
            "documentation": "The following example requests credentials that allow running log queries and reading metric data in a space. Payloads are shown as JSON; on the wire they are CBOR-encoded.",
            "input": {
              "spaceId": "a1b2c3d4-5e6f-4a3b-8c9d-0e1f2a3b4c5d",
              "targetScopes": [
                {
                  "actions": [
                    "logs:StartQuery",
                    "logs:GetQueryResults"
                  ]
                },
                {
                  "actions": [
                    "cloudwatch:GetMetricData"
                  ]
                }
              ],
              "durationSeconds": 3600,
              "auditContext": {
                "source": "logs-console"
              }
            },
            "output": {
              "credentials": {
                "accessKeyId": "ASIAIOSFODNN7EXAMPLE",
                "secretAccessKey": "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY",
                "sessionToken": "EXAMPLE-SESSION-TOKEN",
                "expiration": "2026-10-20T19:22:31Z"
              }
            }
          }
```

### `GetTelemetryQueryResults`

- Returns the results for the specified query.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/GetTelemetryQueryResults` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni get-telemetry-query-results`
- boto3: `get_telemetry_query_results` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:GetTelemetryQueryResults`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `rows`

Request (`GetTelemetryQueryResultsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `queryId` | string | yes | length 1..64; pattern `^[a-z0-9-]+$` | The unique ID of the query. |
| `nextToken` | string | no |  | A token to retrieve the next page of results. |
| `maxResults` | integer | no | range 1..1000 | The maximum number of result rows to return per page. |

Response (`GetTelemetryQueryResultsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `status` | [QueryStatus](shapes-2.md#querystatus) |  | The current execution status of the query. |
| `rows` | list<map<string, string>> |  | The result rows returned by the query. |
| `nextToken` | string |  | A token to retrieve the next page of results, or null if there are no more results. |
| `statistics` | [QueryStatistics](shapes-2.md#querystatistics) |  | Statistics about the query execution. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `GetTelemetryQueryResults`, lines 11271-11300 of the model file, verbatim): Get telemetry query results

```json
          {
            "title": "Get telemetry query results",
            "documentation": "The following example retrieves a page of results for a completed query, along with execution statistics. Payloads are shown as JSON; on the wire they are CBOR-encoded.",
            "input": {
              "queryId": "3b2a1c0d-7e6f-4a5b-8c9d-0e1f2a3b4c5d",
              "maxResults": 100
            },
            "output": {
              "status": "Complete",
              "rows": [
                {
                  "service.name": "checkout-service",
                  "error_count": "42"
                },
                {
                  "service.name": "payments-service",
                  "error_count": "7"
                }
              ],
              "statistics": {
                "bytesScanned": 1048576.0,
                "recordsScanned": 20000,
                "recordsMatched": 49,
                "percentComplete": 100,
                "partialResults": {
                  "partialResultsDetected": false
                }
              }
            }
          }
```

### `GetView`

- Returns the definition and metadata of the specified view.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/GetView` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni get-view`
- boto3: `get_view` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:GetView`
- Read-only

Request (`GetViewRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 6..256; pattern `^view\.[a-z0-9][a-z0-9._-]{0,250}$` | The name of the view. |

Response (`GetViewResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `name` | string |  | The name of the view. |
| `type` | [ViewType](shapes-3.md#viewtype) |  | The ownership category of the view. |
| `description` | string |  | The description of the view. |
| `definition` | string |  | The SQL query that defines the view. |
| `createdAt` | timestamp |  | The timestamp when the view was created. |
| `updatedAt` | timestamp |  | The timestamp when the view was last updated. |
| `arn` | string |  | The ARN of the view. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `GetView`, lines 11404-11419 of the model file, verbatim): Get a view

```json
          {
            "title": "Get a view",
            "documentation": "The following example returns the definition and metadata of a view. Payloads are shown as JSON; on the wire they are CBOR-encoded.",
            "input": {
              "name": "view.service_errors"
            },
            "output": {
              "name": "view.service_errors",
              "type": "USER",
              "description": "Error counts by service",
              "definition": "SELECT resource['attributes']['service.name'] AS service, COUNT(*) AS error_count FROM \"logs.default\" WHERE severityText = 'ERROR' GROUP BY service",
              "createdAt": "2026-09-16T14:22:31Z",
              "updatedAt": "2026-09-16T14:22:31Z",
              "arn": "arn:aws:cloudwatch:us-east-1:123456789012:view/view.service_errors"
            }
          }
```

### `ListAccessGrants`

- Returns AccessGrants, with optional filtering by domain, space, principal, or permission. A grant is returned only when it matches every filter supplied. With no filters, returns the grants for the current account and Region.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/ListAccessGrants` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni list-access-grants`
- boto3: `list_access_grants` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:ListAccessGrants`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListAccessGrantsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainId` | string | no | pattern `^d-[0-9a-z]{1,25}$` | Filter by domain ID. |
| `spaceId` | string | no | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | Filter by space ID. |
| `principalId` | string | no | length 1..2048; pattern `^[a-zA-Z0-9][a-zA-Z0-9:/_+=,.@-]*$` | Filter by principal ID. |
| `principalType` | [AccessGrantPrincipalType](shapes-1.md#accessgrantprincipaltype) | no |  | Filter by principal type. |
| `permission` | [AccessGrantPermission](shapes-1.md#accessgrantpermission) | no |  | Filter by permission level. |
| `nextToken` | string | no | length 1..2048 | A token to retrieve the next page of results. Supply the same filters used on the request that returned it. Tokens expire after 24 hours. |
| `maxResults` | integer | no | range 1..100 | The maximum number of access grants to return per page. Defaults to 100. A page can contain fewer results than this value even when more results remain; continue while nextToken is present. |

Response (`ListAccessGrantsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `items` | list<[AccessGrantSummary](shapes-1.md#accessgrantsummary)> |  | The list of access grant summaries. |
| `nextToken` | string | length 1..2048 | A token to retrieve the next page of results, or null if there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListAccessProfiles`

- Returns the access profiles in a space.
- HTTP: `POST /service/CloudWatchOmniFrontend/operation/ListAccessProfiles` with `Smithy-Protocol: rpc-v2-cbor`
- CLI: `aws cloudwatchomni list-access-profiles`
- boto3: `list_access_profiles` (client `cloudwatchomni`)
- IAM actions: `cloudwatch:ListAccessProfiles`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListAccessProfilesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `spaceId` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique ID of the space. |
| `nextToken` | string | no | length 1..2048 | A token to retrieve the next page of results. |
| `maxResults` | integer | no | range 1..100 | The maximum number of access profiles to return per page. Defaults to 100. |

Response (`ListAccessProfilesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `items` | list<[AccessProfileSummary](shapes-1.md#accessprofilesummary)> |  | The list of access profile summaries. |
| `nextToken` | string | length 1..2048 | A token to retrieve the next page of results, or null if there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudwatchomni/service/2025-01-01/cloudwatchomni-2025-01-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudwatch.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry does not list these actions, but their own entries in the actions table link to the operation's API Reference page. `GetExperiment`: `cloudwatch:GetExperiment` (linked to https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_GetExperiment.html) | `GetExperimentRun`: `cloudwatch:GetExperimentRun` (linked to https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_GetExperimentRun.html) | `GetLookup`: `cloudwatch:GetLookup` (linked to https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_GetLookup.html) | `GetOmniSlo`: `cloudwatch:GetOmniSlo` (linked to https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_GetOmniSlo.html).
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/cloudwatchomni/2025-01-01/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published (counts for the whole service): the Service Authorization Reference JSON maps 26 operation(s) of this service to IAM actions that the documentation does not map (shown as "not listed"). The JSON states no license, so it is used only for a local cross-check and nothing from it is shown.
- 3 official example(s) of the operations on this page are not shown: the secret-pattern gate matched a value that is neither one of the documented AWS example credentials on its allowlist nor a value containing the uppercase placeholder marker `EXAMPLE`.
- Source: https://docs.aws.amazon.com/cli/latest/reference/cloudwatchomni/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
