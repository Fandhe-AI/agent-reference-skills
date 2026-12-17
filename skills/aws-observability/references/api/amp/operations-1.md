---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/amp/service/2020-08-01/amp-2020-08-01.json
---

# Amazon Prometheus Service operations (amp)

## Signature / Usage

Operations of `amp` (sdkId `amp`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `CreateAlertManagerDefinition`

- The `CreateAlertManagerDefinition` operation creates the alert manager definition in a workspace. If a workspace already has an alert manager definition, don't use this operation to update it. Instead, use `PutAlertManagerDefinition`.
- HTTP: `POST /workspaces/{workspaceId}/alertmanager/definition` (success 202)
- CLI: `aws amp create-alert-manager-definition`
- boto3: `create_alert_manager_definition` (client `amp`)
- IAM actions: `aps:CreateAlertManagerDefinition`
- Idempotent

Request (`CreateAlertManagerDefinitionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workspaceId` | string | uri | yes | length 1..64; pattern `[0-9A-Za-z][-.0-9A-Z_a-z]*` | The ID of the workspace to add the alert manager definition to. |
| `data` | blob | body | yes |  | The alert manager definition to add. A base64-encoded version of the YAML alert manager definition file.<br>For details about the alert manager definition, see [AlertManagedDefinitionData](https://docs.aws.amazon.com/prometheus/latest/APIReference/yaml-AlertManagerDefinitionData.html). |
| `clientToken` | string | body | no | length 1..64; pattern `^[!-~]+$` | A unique identifier that you can provide to ensure the idempotency of the request. Case-sensitive. |

Response (`CreateAlertManagerDefinitionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `status` | [AlertManagerDefinitionStatus](shapes-1.md#alertmanagerdefinitionstatus) | body |  | A structure that displays the current status of the alert manager definition. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateAnomalyDetector`

- Creates an anomaly detector within a workspace using the Random Cut Forest algorithm for time-series analysis. The anomaly detector analyzes Amazon Managed Service for Prometheus metrics to identify unusual patterns and behaviors.
- HTTP: `POST /workspaces/{workspaceId}/anomalydetectors` (success 202)
- CLI: `aws amp create-anomaly-detector`
- boto3: `create_anomaly_detector` (client `amp`)
- IAM actions: `aps:CreateAnomalyDetector`, `aps:TagResource`
- Idempotent

Request (`CreateAnomalyDetectorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workspaceId` | string | uri | yes | length 1..64; pattern `[0-9A-Za-z][-.0-9A-Z_a-z]*` | The identifier of the workspace where the anomaly detector will be created. |
| `alias` | string | body | yes | length 1..64; pattern `^[0-9A-Za-z][-.0-9A-Z_a-z]*$` | A user-friendly name for the anomaly detector. |
| `evaluationIntervalInSeconds` | integer | body | no | range 30..86400; model default `60` | The frequency, in seconds, at which the anomaly detector evaluates metrics. The default value is 60 seconds. |
| `missingDataAction` | [AnomalyDetectorMissingDataAction](shapes-1.md#anomalydetectormissingdataaction) | body | no |  | Specifies the action to take when data is missing during evaluation. |
| `configuration` | [AnomalyDetectorConfiguration](shapes-1.md#anomalydetectorconfiguration) | body | yes |  | The algorithm configuration for the anomaly detector. |
| `labels` | map<string, string> | body | no | length ..140 | The Amazon Managed Service for Prometheus metric labels to associate with the anomaly detector. |
| `clientToken` | string | body | no | length 1..64; pattern `^[!-~]+$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |
| `tags` | map<string, string> | body | no | length ..50 | The metadata to apply to the anomaly detector to assist with categorization and organization. |

Response (`CreateAnomalyDetectorResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `anomalyDetectorId` | string | body | length 1..64; pattern `^ad-[0-9A-Za-z][-.0-9A-Z_a-z]*$` | The unique identifier of the created anomaly detector. |
| `arn` | string | body | pattern `^arn:aws[-a-z]*:aps:[-a-z0-9]+:[0-9]{12}:anomalydetector/ws-.+/ad-.+$` | The Amazon Resource Name (ARN) of the created anomaly detector. |
| `status` | [AnomalyDetectorStatus](shapes-1.md#anomalydetectorstatus) | body |  | The status information of the created anomaly detector. |
| `tags` | map<string, string> | body | length ..50 | The tags applied to the created anomaly detector. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateLoggingConfiguration`

- The `CreateLoggingConfiguration` operation creates rules and alerting logging configuration for the workspace. Use this operation to set the CloudWatch log group to which the logs will be published to.<br>Note:<br>These logging configurations are only for rules and alerting logs.
- HTTP: `POST /workspaces/{workspaceId}/logging` (success 202)
- CLI: `aws amp create-logging-configuration`
- boto3: `create_logging_configuration` (client `amp`)
- IAM actions: `aps:CreateLoggingConfiguration`
- Idempotent

Request (`CreateLoggingConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workspaceId` | string | uri | yes | length 1..64; pattern `[0-9A-Za-z][-.0-9A-Z_a-z]*` | The ID of the workspace to create the logging configuration for. |
| `logGroupArn` | string | body | yes | pattern `^arn:aws[a-z0-9-]*:logs:[a-z0-9-]+:[0-9]{12}:log-group:[A-Za-z0-9\.\-\_\#/]{1,512}\:\*$` | The ARN of the CloudWatch log group to which the vended log data will be published. This log group must exist prior to calling this operation. |
| `clientToken` | string | body | no | length 1..64; pattern `^[!-~]+$` | A unique identifier that you can provide to ensure the idempotency of the request. Case-sensitive. |

Response (`CreateLoggingConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `status` | [LoggingConfigurationStatus](shapes-1.md#loggingconfigurationstatus) | body |  | A structure that displays the current status of the logging configuration. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateQueryLoggingConfiguration`

- Creates a query logging configuration for the specified workspace. This operation enables logging of queries that exceed the specified QSP threshold.
- HTTP: `POST /workspaces/{workspaceId}/logging/query` (success 202)
- CLI: `aws amp create-query-logging-configuration`
- boto3: `create_query_logging_configuration` (client `amp`)
- IAM actions: `aps:CreateQueryLoggingConfiguration`
- Idempotent

Request (`CreateQueryLoggingConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workspaceId` | string | uri | yes | length 1..64; pattern `[0-9A-Za-z][-.0-9A-Z_a-z]*` | The ID of the workspace for which to create the query logging configuration. |
| `destinations` | list<[LoggingDestination](shapes-1.md#loggingdestination)> | body | yes | length 1..1 | The destinations where query logs will be sent. Only CloudWatch Logs destination is supported. The list must contain exactly one element. |
| `clientToken` | string | body | no | length 1..64; pattern `^[!-~]+$` | (Optional) A unique, case-sensitive identifier that you can provide to ensure the idempotency of the request. |

Response (`CreateQueryLoggingConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `status` | [QueryLoggingConfigurationStatus](shapes-1.md#queryloggingconfigurationstatus) | body |  | The current status of the query logging configuration. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateRuleGroupsNamespace`

- The `CreateRuleGroupsNamespace` operation creates a rule groups namespace within a workspace. A rule groups namespace is associated with exactly one rules file. A workspace can have multiple rule groups namespaces.<br>Important:<br>The combined length of a rule group namespace and a rule group name cannot exceed 721 UTF-8 bytes.<br>Use this operation only to create new rule groups namespaces. To update an existing rule groups namespace, use `PutRuleGroupsNamespace`.
- HTTP: `POST /workspaces/{workspaceId}/rulegroupsnamespaces` (success 202)
- CLI: `aws amp create-rule-groups-namespace`
- boto3: `create_rule_groups_namespace` (client `amp`)
- IAM actions: `aps:CreateRuleGroupsNamespace`, `aps:TagResource`
- Idempotent

Request (`CreateRuleGroupsNamespaceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workspaceId` | string | uri | yes | length 1..64; pattern `[0-9A-Za-z][-.0-9A-Z_a-z]*` | The ID of the workspace to add the rule groups namespace. |
| `name` | string | body | yes | length 1..128; pattern `[0-9A-Za-z][-.0-9A-Z_a-z]*` | The name for the new rule groups namespace. |
| `data` | blob | body | yes |  | The rules file to use in the new namespace.<br>Contains the base64-encoded version of the YAML rules file.<br>For details about the rule groups namespace structure, see [RuleGroupsNamespaceData](https://docs.aws.amazon.com/prometheus/latest/APIReference/yaml-RuleGroupsNamespaceData.html). |
| `clientToken` | string | body | no | length 1..64; pattern `^[!-~]+$` | A unique identifier that you can provide to ensure the idempotency of the request. Case-sensitive. |
| `tags` | map<string, string> | body | no | length ..50 | The list of tag keys and values to associate with the rule groups namespace. |

Response (`CreateRuleGroupsNamespaceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `name` | string | body | length 1..128; pattern `[0-9A-Za-z][-.0-9A-Z_a-z]*` | The name of the new rule groups namespace. |
| `arn` | string | body |  | The Amazon Resource Name (ARN) of the new rule groups namespace. |
| `status` | [RuleGroupsNamespaceStatus](shapes-1.md#rulegroupsnamespacestatus) | body |  | A structure that returns the current status of the rule groups namespace. |
| `tags` | map<string, string> | body | length ..50 | The list of tag keys and values that are associated with the namespace. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateScraper`

- Creates a scraper to collect metrics from Prometheus-compatible sources. The scraper sends the collected metrics to Amazon Managed Service for Prometheus workspaces or CloudWatch datasets. You can configure scrapers to collect metrics from Amazon EKS clusters, Amazon MSK clusters, or from VPC-based sources that support DNS-based service discovery. Scrapers are flexible. You can configure a scraper to control which metrics to collect, the frequency of collection, which transformations to apply to the metrics, and more.<br>An IAM role will be created for you that Amazon Managed Service for Prometheus uses to access the metrics in your source. You must configure this role with a policy that allows it to scrape metrics from your source. For Amazon EKS sources, see [Configuring your Amazon EKS cluster](https://docs.aws.amazon.com/prometheus/latest/userguide/AMP-collector-how-to.html#AMP-collector-eks-setup) in the Amazon Managed Service for Prometheus User Guide. For a Kafka exporter, grant this role access with a cluster policy on the Amazon MSK cluster instead. For details, see `KafkaExporterConfiguration`.<br>The `scrapeConfiguration` parameter contains the base-64 encoded YAML configuration for the scraper.<br>When creating a scraper, the service creates a `Network Interface` in each Availability Zone that are passed into `CreateScraper` through subnets. These network interfaces are used to connect to your source within the VPC for scraping metrics.<br>Note:<br>For more information about collectors, including what metrics are collected, and how to configure the scraper, see [Using an Amazon Web Services managed collector](https://docs.aws.amazon.com/prometheus/latest/userguide/AMP-collector-how-to.html) in the Amazon Managed Service for Prometheus User Guide.
- HTTP: `POST /scrapers` (success 202)
- CLI: `aws amp create-scraper`
- boto3: `create_scraper` (client `amp`)
- IAM actions: `aps:CreateScraper`, `aps:TagResource`, `iam:PassRole`
- Idempotent

Request (`CreateScraperRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `alias` | string | body | no | length 1..100; pattern `^[0-9A-Za-z][-.0-9A-Z_a-z]*$` | (optional) An alias to associate with the scraper. This is for your use, and does not need to be unique. |
| `scrapeConfiguration` | [ScrapeConfiguration](shapes-1.md#scrapeconfiguration) | body | yes |  | The configuration file to use in the new scraper. For more information, see [Scraper configuration](https://docs.aws.amazon.com/prometheus/latest/userguide/AMP-collector-how-to.html#AMP-collector-configuration) in the Amazon Managed Service for Prometheus User Guide. |
| `source` | [Source](shapes-1.md#source) | body | yes |  | The Amazon EKS or Amazon Web Services cluster from which the scraper will collect metrics. |
| `destination` | [Destination](shapes-1.md#destination) | body | yes |  | The destination where the scraper sends the collected metrics. Valid destinations are Amazon Managed Service for Prometheus workspaces and CloudWatch datasets. |
| `roleConfiguration` | [RoleConfiguration](shapes-1.md#roleconfiguration) | body | no |  | Use this structure to enable cross-account access, so that you can use a target account to access Prometheus metrics from source accounts. |
| `clientToken` | string | body | no | length 1..64; pattern `^[!-~]+$` | (Optional) A unique, case-sensitive identifier that you can provide to ensure the idempotency of the request. |
| `tags` | map<string, string> | body | no | length ..50 | (Optional) The list of tag keys and values to associate with the scraper. |
| `exporters` | list<[ExporterConfiguration](shapes-1.md#exporterconfiguration)> | body | no | length ..1 | The exporter configurations for the scraper. You can configure at most one exporter, for either an Amazon OpenSearch Service domain or an Amazon MSK cluster. If you don't specify a value, the scraper is created without an exporter configuration. |

Response (`CreateScraperResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `scraperId` | string | body | length 1..64; pattern `^[0-9A-Za-z][-.0-9A-Z_a-z]*$` | The ID of the new scraper. |
| `arn` | string | body |  | The Amazon Resource Name (ARN) of the new scraper. |
| `status` | [ScraperStatus](shapes-1.md#scraperstatus) | body |  | A structure that displays the current status of the scraper. |
| `tags` | map<string, string> | body | length ..50 | The list of tag keys and values that are associated with the scraper. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `CreateScraper`, lines 2052-2090 of the model file, verbatim): CreateScraper with optional alias input, optional clientToken input, and one set of tags

```json
          {
            "title": "CreateScraper with optional alias input, optional clientToken input, and one set of tags",
            "input": {
              "alias": "alias",
              "scrapeConfiguration": {
                "configurationBlob": "blob"
              },
              "source": {
                "eksConfiguration": {
                  "clusterArn": "arn:aws:eks:us-west-2:123456789012:cluster/example",
                  "securityGroupIds": [
                    "sg-abc123"
                  ],
                  "subnetIds": [
                    "subnet-abc123"
                  ]
                }
              },
              "destination": {
                "ampConfiguration": {
                  "workspaceArn": "arn:aws:aps:us-west-2:123456789012:workspace/ws-ogh2u499-ce12-hg89-v6c7-123412341234"
                }
              },
              "clientToken": "token",
              "tags": {
                "exampleTag": "exampleValue"
              }
            },
            "output": {
              "scraperId": "scraper-123",
              "arn": "arn:aws:aps:us-west-2:123456789012:scraper/scraper-123",
              "status": {
                "statusCode": "CREATING"
              },
              "tags": {
                "exampleTag": "exampleValue"
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `CreateScraper`, lines 2091-2128 of the model file, verbatim): CreateScraper with generic VPC config with mandatory securityGroupIds and subnetIds

```json
          {
            "title": "CreateScraper with generic VPC config with mandatory securityGroupIds and subnetIds",
            "input": {
              "alias": "alias",
              "scrapeConfiguration": {
                "configurationBlob": "blob"
              },
              "source": {
                "vpcConfiguration": {
                  "securityGroupIds": [
                    "sg-abc123"
                  ],
                  "subnetIds": [
                    "subnet-abc123"
                  ]
                }
              },
              "destination": {
                "ampConfiguration": {
                  "workspaceArn": "arn:aws:aps:us-west-2:123456789012:workspace/ws-ogh2u499-ce12-hg89-v6c7-123412341234"
                }
              },
              "clientToken": "token",
              "tags": {
                "exampleTag": "exampleValue"
              }
            },
            "output": {
              "scraperId": "scraper-123",
              "arn": "arn:aws:aps:us-west-2:123456789012:scraper/scraper-123",
              "status": {
                "statusCode": "CREATING"
              },
              "tags": {
                "exampleTag": "exampleValue"
              }
            }
          }
```

### `CreateWorkspace`

- Creates a Prometheus workspace. A workspace is a logical space dedicated to the storage and querying of Prometheus metrics. You can have one or more workspaces in each Region in your account.
- HTTP: `POST /workspaces` (success 202)
- CLI: `aws amp create-workspace`
- boto3: `create_workspace` (client `amp`)
- IAM actions: `aps:CreateWorkspace`, `aps:TagResource`
- Idempotent

Request (`CreateWorkspaceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `alias` | string | body | no | length 1..100 | An alias that you assign to this workspace to help you identify it. It does not need to be unique.<br>Blank spaces at the beginning or end of the alias that you specify will be trimmed from the value used. |
| `clientToken` | string | body | no | length 1..64; pattern `^[!-~]+$` | A unique identifier that you can provide to ensure the idempotency of the request. Case-sensitive. |
| `tags` | map<string, string> | body | no | length ..50 | The list of tag keys and values to associate with the workspace. |
| `kmsKeyArn` | string | body | no | length 20..2048; pattern `^arn:aws[-a-z]*:kms:[-a-z0-9]+:[0-9]{12}:key/[-a-f0-9]+$` | (optional) The ARN for a customer managed KMS key to use for encrypting data within your workspace. For more information about using your own key in your workspace, see [Encryption at rest](https://docs.aws.amazon.com/prometheus/latest/userguide/encryption-at-rest-Amazon-Service-Prometheus.html) in the Amazon Managed Service for Prometheus User Guide. |

Response (`CreateWorkspaceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `workspaceId` | string | body | length 1..64; pattern `[0-9A-Za-z][-.0-9A-Z_a-z]*` | The unique ID for the new workspace. |
| `arn` | string | body | pattern `^arn:aws[-a-z]*:aps:[-a-z0-9]+:[0-9]{12}:workspace/.+$` | The ARN for the new workspace. |
| `status` | [WorkspaceStatus](shapes-1.md#workspacestatus) | body |  | The current status of the new workspace. Immediately after you create the workspace, the status is usually `CREATING`. |
| `tags` | map<string, string> | body | length ..50 | The list of tag keys and values that are associated with the workspace. |
| `kmsKeyArn` | string | body | length 20..2048; pattern `^arn:aws[-a-z]*:kms:[-a-z0-9]+:[0-9]{12}:key/[-a-f0-9]+$` | (optional) If the workspace was created with a customer managed KMS key, the ARN for the key used. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteAlertManagerDefinition`

- Deletes the alert manager definition from a workspace.
- HTTP: `DELETE /workspaces/{workspaceId}/alertmanager/definition` (success 202)
- CLI: `aws amp delete-alert-manager-definition`
- boto3: `delete_alert_manager_definition` (client `amp`)
- IAM actions: `aps:DeleteAlertManagerDefinition`
- Idempotent

Request (`DeleteAlertManagerDefinitionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workspaceId` | string | uri | yes | length 1..64; pattern `[0-9A-Za-z][-.0-9A-Z_a-z]*` | The ID of the workspace to delete the alert manager definition from. |
| `clientToken` | string | query `clientToken` | no | length 1..64; pattern `^[!-~]+$` | A unique identifier that you can provide to ensure the idempotency of the request. Case-sensitive. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteAnomalyDetector`

- Removes an anomaly detector from a workspace. This operation is idempotent.
- HTTP: `DELETE /workspaces/{workspaceId}/anomalydetectors/{anomalyDetectorId}` (success 202)
- CLI: `aws amp delete-anomaly-detector`
- boto3: `delete_anomaly_detector` (client `amp`)
- IAM actions: `aps:DeleteAnomalyDetector`
- Idempotent

Request (`DeleteAnomalyDetectorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workspaceId` | string | uri | yes | length 1..64; pattern `[0-9A-Za-z][-.0-9A-Z_a-z]*` | The identifier of the workspace containing the anomaly detector to delete. |
| `anomalyDetectorId` | string | uri | yes | length 1..64; pattern `^ad-[0-9A-Za-z][-.0-9A-Z_a-z]*$` | The identifier of the anomaly detector to delete. |
| `clientToken` | string | query `clientToken` | no | length 1..64; pattern `^[!-~]+$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteLoggingConfiguration`

- Deletes the rules and alerting logging configuration for a workspace.<br>Note:<br>These logging configurations are only for rules and alerting logs.
- HTTP: `DELETE /workspaces/{workspaceId}/logging` (success 202)
- CLI: `aws amp delete-logging-configuration`
- boto3: `delete_logging_configuration` (client `amp`)
- IAM actions: `aps:DeleteLoggingConfiguration`
- Idempotent

Request (`DeleteLoggingConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workspaceId` | string | uri | yes | length 1..64; pattern `[0-9A-Za-z][-.0-9A-Z_a-z]*` | The ID of the workspace containing the logging configuration to delete. |
| `clientToken` | string | query `clientToken` | no | length 1..64; pattern `^[!-~]+$` | A unique identifier that you can provide to ensure the idempotency of the request. Case-sensitive. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteQueryLoggingConfiguration`

- Deletes the query logging configuration for the specified workspace.
- HTTP: `DELETE /workspaces/{workspaceId}/logging/query` (success 202)
- CLI: `aws amp delete-query-logging-configuration`
- boto3: `delete_query_logging_configuration` (client `amp`)
- IAM actions: `aps:DeleteQueryLoggingConfiguration`
- Idempotent

Request (`DeleteQueryLoggingConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workspaceId` | string | uri | yes | length 1..64; pattern `[0-9A-Za-z][-.0-9A-Z_a-z]*` | The ID of the workspace from which to delete the query logging configuration. |
| `clientToken` | string | query `clientToken` | no | length 1..64; pattern `^[!-~]+$` | (Optional) A unique, case-sensitive identifier that you can provide to ensure the idempotency of the request. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteResourcePolicy`

- Deletes the resource-based policy attached to an Amazon Managed Service for Prometheus workspace.
- HTTP: `DELETE /workspaces/{workspaceId}/policy` (success 202)
- CLI: `aws amp delete-resource-policy`
- boto3: `delete_resource_policy` (client `amp`)
- IAM actions: `aps:DeleteResourcePolicy`
- Idempotent

Request (`DeleteResourcePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workspaceId` | string | uri | yes | length 1..64; pattern `[0-9A-Za-z][-.0-9A-Z_a-z]*` | The ID of the workspace from which to delete the resource-based policy. |
| `clientToken` | string | query `clientToken` | no | length 1..64; pattern `^[!-~]+$` | A unique, case-sensitive identifier that you provide to ensure the request is safe to retry (idempotent). |
| `revisionId` | string | query `revisionId` | no |  | The revision ID of the policy to delete. Use this parameter to ensure that you are deleting the correct version of the policy. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteRuleGroupsNamespace`

- Deletes one rule groups namespace and its associated rule groups definition.
- HTTP: `DELETE /workspaces/{workspaceId}/rulegroupsnamespaces/{name}` (success 202)
- CLI: `aws amp delete-rule-groups-namespace`
- boto3: `delete_rule_groups_namespace` (client `amp`)
- IAM actions: `aps:DeleteRuleGroupsNamespace`
- Idempotent

Request (`DeleteRuleGroupsNamespaceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workspaceId` | string | uri | yes | length 1..64; pattern `[0-9A-Za-z][-.0-9A-Z_a-z]*` | The ID of the workspace containing the rule groups namespace and definition to delete. |
| `name` | string | uri | yes | length 1..128; pattern `[0-9A-Za-z][-.0-9A-Z_a-z]*` | The name of the rule groups namespace to delete. |
| `clientToken` | string | query `clientToken` | no | length 1..64; pattern `^[!-~]+$` | A unique identifier that you can provide to ensure the idempotency of the request. Case-sensitive. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteScraper`

- The `DeleteScraper` operation deletes one scraper, and stops any metrics collection that the scraper performs.
- HTTP: `DELETE /scrapers/{scraperId}` (success 202)
- CLI: `aws amp delete-scraper`
- boto3: `delete_scraper` (client `amp`)
- IAM actions: `aps:DeleteScraper`
- Idempotent

Request (`DeleteScraperRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `scraperId` | string | uri | yes | length 1..64; pattern `^[0-9A-Za-z][-.0-9A-Z_a-z]*$` | The ID of the scraper to delete. |
| `clientToken` | string | query `clientToken` | no | length 1..64; pattern `^[!-~]+$` | (Optional) A unique, case-sensitive identifier that you can provide to ensure the idempotency of the request. |

Response (`DeleteScraperResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `scraperId` | string | body | length 1..64; pattern `^[0-9A-Za-z][-.0-9A-Z_a-z]*$` | The ID of the scraper to delete. |
| `status` | [ScraperStatus](shapes-1.md#scraperstatus) | body |  | The current status of the scraper. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `DeleteScraper`, lines 2767-2779 of the model file, verbatim): DeleteScraper with optional clientToken input

```json
          {
            "title": "DeleteScraper with optional clientToken input",
            "input": {
              "scraperId": "scraper-123",
              "clientToken": "token"
            },
            "output": {
              "scraperId": "scraper-123",
              "status": {
                "statusCode": "DELETING"
              }
            }
          }
```

### `DeleteScraperLoggingConfiguration`

- Deletes the logging configuration for a Amazon Managed Service for Prometheus scraper.
- HTTP: `DELETE /scrapers/{scraperId}/logging-configuration` (success 202)
- CLI: `aws amp delete-scraper-logging-configuration`
- boto3: `delete_scraper_logging_configuration` (client `amp`)
- IAM actions: `aps:DeleteScraperLoggingConfiguration`
- Idempotent

Request (`DeleteScraperLoggingConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `scraperId` | string | uri | yes | length 1..64; pattern `^[0-9A-Za-z][-.0-9A-Z_a-z]*$` | The ID of the scraper whose logging configuration will be deleted. |
| `clientToken` | string | query `clientToken` | no | length 1..64; pattern `^[!-~]+$` | A unique, case-sensitive identifier that you provide to ensure the request is processed exactly once. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteWorkspace`

- Deletes an existing workspace.<br>Note:<br>When you delete a workspace, the data that has been ingested into it is not immediately deleted. It will be permanently deleted within one month.
- HTTP: `DELETE /workspaces/{workspaceId}` (success 202)
- CLI: `aws amp delete-workspace`
- boto3: `delete_workspace` (client `amp`)
- IAM actions: `aps:DeleteWorkspace`
- Idempotent

Request (`DeleteWorkspaceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workspaceId` | string | uri | yes | length 1..64; pattern `[0-9A-Za-z][-.0-9A-Z_a-z]*` | The ID of the workspace to delete. |
| `clientToken` | string | query `clientToken` | no | length 1..64; pattern `^[!-~]+$` | A unique identifier that you can provide to ensure the idempotency of the request. Case-sensitive. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeAlertManagerDefinition`

- Retrieves the full information about the alert manager definition for a workspace.
- HTTP: `GET /workspaces/{workspaceId}/alertmanager/definition` (success 200)
- CLI: `aws amp describe-alert-manager-definition`
- boto3: `describe_alert_manager_definition` (client `amp`)
- IAM actions: `aps:DescribeAlertManagerDefinition`
- Read-only

Request (`DescribeAlertManagerDefinitionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workspaceId` | string | uri | yes | length 1..64; pattern `[0-9A-Za-z][-.0-9A-Z_a-z]*` | The ID of the workspace to retrieve the alert manager definition from. |

Response (`DescribeAlertManagerDefinitionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `alertManagerDefinition` | [AlertManagerDefinitionDescription](shapes-1.md#alertmanagerdefinitiondescription) | body |  | The alert manager definition. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeAnomalyDetector`

- Retrieves detailed information about a specific anomaly detector, including its status and configuration.
- HTTP: `GET /workspaces/{workspaceId}/anomalydetectors/{anomalyDetectorId}` (success 200)
- CLI: `aws amp describe-anomaly-detector`
- boto3: `describe_anomaly_detector` (client `amp`)
- IAM actions: `aps:DescribeAnomalyDetector`
- Read-only

Request (`DescribeAnomalyDetectorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workspaceId` | string | uri | yes | length 1..64; pattern `[0-9A-Za-z][-.0-9A-Z_a-z]*` | The identifier of the workspace containing the anomaly detector. |
| `anomalyDetectorId` | string | uri | yes | length 1..64; pattern `^ad-[0-9A-Za-z][-.0-9A-Z_a-z]*$` | The identifier of the anomaly detector to describe. |

Response (`DescribeAnomalyDetectorResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `anomalyDetector` | [AnomalyDetectorDescription](shapes-1.md#anomalydetectordescription) | body |  | The detailed information about the anomaly detector. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeLoggingConfiguration`

- Returns complete information about the current rules and alerting logging configuration of the workspace.<br>Note:<br>These logging configurations are only for rules and alerting logs.
- HTTP: `GET /workspaces/{workspaceId}/logging` (success 200)
- CLI: `aws amp describe-logging-configuration`
- boto3: `describe_logging_configuration` (client `amp`)
- IAM actions: `aps:DescribeLoggingConfiguration`
- Read-only

Request (`DescribeLoggingConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workspaceId` | string | uri | yes | length 1..64; pattern `[0-9A-Za-z][-.0-9A-Z_a-z]*` | The ID of the workspace to describe the logging configuration for. |

Response (`DescribeLoggingConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `loggingConfiguration` | [LoggingConfigurationMetadata](shapes-1.md#loggingconfigurationmetadata) | body |  | A structure that displays the information about the logging configuration. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeQueryLoggingConfiguration`

- Retrieves the details of the query logging configuration for the specified workspace.
- HTTP: `GET /workspaces/{workspaceId}/logging/query` (success 200)
- CLI: `aws amp describe-query-logging-configuration`
- boto3: `describe_query_logging_configuration` (client `amp`)
- IAM actions: `aps:DescribeQueryLoggingConfiguration`
- Read-only

Request (`DescribeQueryLoggingConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workspaceId` | string | uri | yes | length 1..64; pattern `[0-9A-Za-z][-.0-9A-Z_a-z]*` | The ID of the workspace for which to retrieve the query logging configuration. |

Response (`DescribeQueryLoggingConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `queryLoggingConfiguration` | [QueryLoggingConfigurationMetadata](shapes-1.md#queryloggingconfigurationmetadata) | body |  | The detailed information about the query logging configuration for the specified workspace. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeResourcePolicy`

- Returns information about the resource-based policy attached to an Amazon Managed Service for Prometheus workspace.
- HTTP: `GET /workspaces/{workspaceId}/policy` (success 200)
- CLI: `aws amp describe-resource-policy`
- boto3: `describe_resource_policy` (client `amp`)
- IAM actions: `aps:DescribeResourcePolicy`
- Read-only

Request (`DescribeResourcePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workspaceId` | string | uri | yes | length 1..64; pattern `[0-9A-Za-z][-.0-9A-Z_a-z]*` | The ID of the workspace to describe the resource-based policy for. |

Response (`DescribeResourcePolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policyDocument` | string | body |  | The JSON policy document for the resource-based policy attached to the workspace. |
| `policyStatus` | string | body |  | The current status of the resource-based policy. |
| `revisionId` | string | body |  | The revision ID of the current resource-based policy. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeRuleGroupsNamespace`

- Returns complete information about one rule groups namespace. To retrieve a list of rule groups namespaces, use `ListRuleGroupsNamespaces`.
- HTTP: `GET /workspaces/{workspaceId}/rulegroupsnamespaces/{name}` (success 200)
- CLI: `aws amp describe-rule-groups-namespace`
- boto3: `describe_rule_groups_namespace` (client `amp`)
- IAM actions: `aps:DescribeRuleGroupsNamespace`
- Read-only

Request (`DescribeRuleGroupsNamespaceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workspaceId` | string | uri | yes | length 1..64; pattern `[0-9A-Za-z][-.0-9A-Z_a-z]*` | The ID of the workspace containing the rule groups namespace. |
| `name` | string | uri | yes | length 1..128; pattern `[0-9A-Za-z][-.0-9A-Z_a-z]*` | The name of the rule groups namespace that you want information for. |

Response (`DescribeRuleGroupsNamespaceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ruleGroupsNamespace` | [RuleGroupsNamespaceDescription](shapes-1.md#rulegroupsnamespacedescription) | body |  | The information about the rule groups namespace. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeScraper`

- The `DescribeScraper` operation displays information about an existing scraper.
- HTTP: `GET /scrapers/{scraperId}` (success 200)
- CLI: `aws amp describe-scraper`
- boto3: `describe_scraper` (client `amp`)
- IAM actions: `aps:DescribeScraper`
- Read-only

Request (`DescribeScraperRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `scraperId` | string | uri | yes | length 1..64; pattern `^[0-9A-Za-z][-.0-9A-Z_a-z]*$` | The ID of the scraper to describe. |

Response (`DescribeScraperResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `scraper` | [ScraperDescription](shapes-1.md#scraperdescription) | body |  | Contains details about the scraper. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `DescribeScraper`, lines 3464-3504 of the model file, verbatim): DescribeScraper, with no statusReason to report

```json
          {
            "title": "DescribeScraper, with no statusReason to report",
            "input": {
              "scraperId": "scraper-123"
            },
            "output": {
              "scraper": {
                "alias": "alias",
                "scraperId": "scraper-123",
                "arn": "arn:aws:aps:us-west-2:123456789012:scraper/scraper-123",
                "roleArn": "arn:aws:iam::123456789012:role/exampleRole",
                "status": {
                  "statusCode": "ACTIVE"
                },
                "createdAt": "2023-01-01T00:00:00Z",
                "lastModifiedAt": "2020-01-02T00:00:00Z",
                "tags": {
                  "exampleTag": "exampleValue"
                },
                "scrapeConfiguration": {
                  "configurationBlob": "blob"
                },
                "source": {
                  "eksConfiguration": {
                    "clusterArn": "arn:aws:eks:us-west-2:123456789012:cluster/example",
                    "securityGroupIds": [
                      "sg-abc123"
                    ],
                    "subnetIds": [
                      "subnet-abc123"
                    ]
                  }
                },
                "destination": {
                  "ampConfiguration": {
                    "workspaceArn": "arn:aws:aps:us-west-2:123456789012:workspace/ws-ogh2u499-ce12-hg89-v6c7-123412341234"
                  }
                }
              }
            }
          }
```

### `DescribeScraperLoggingConfiguration`

- Describes the logging configuration for a Amazon Managed Service for Prometheus scraper.
- HTTP: `GET /scrapers/{scraperId}/logging-configuration` (success 200)
- CLI: `aws amp describe-scraper-logging-configuration`
- boto3: `describe_scraper_logging_configuration` (client `amp`)
- IAM actions: `aps:DescribeScraperLoggingConfiguration`
- Read-only

Request (`DescribeScraperLoggingConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `scraperId` | string | uri | yes | length 1..64; pattern `^[0-9A-Za-z][-.0-9A-Z_a-z]*$` | The ID of the scraper whose logging configuration will be described. |

Response (`DescribeScraperLoggingConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `status` | [ScraperLoggingConfigurationStatus](shapes-1.md#scraperloggingconfigurationstatus) | body |  | The status of the scraper logging configuration. |
| `scraperId` | string | body | length 1..64; pattern `^[0-9A-Za-z][-.0-9A-Z_a-z]*$` | The ID of the scraper. |
| `loggingDestination` | [ScraperLoggingDestination](shapes-1.md#scraperloggingdestination) | body |  | The destination where scraper logs are sent. |
| `scraperComponents` | list<[ScraperComponent](shapes-1.md#scrapercomponent)> | body | length 1.. | The list of scraper components configured for logging. |
| `modifiedAt` | timestamp | body |  | The date and time when the logging configuration was last modified. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeWorkspace`

- Returns information about an existing workspace.
- HTTP: `GET /workspaces/{workspaceId}` (success 200)
- CLI: `aws amp describe-workspace`
- boto3: `describe_workspace` (client `amp`)
- IAM actions: `aps:DescribeWorkspace`
- Read-only

Request (`DescribeWorkspaceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workspaceId` | string | uri | yes | length 1..64; pattern `[0-9A-Za-z][-.0-9A-Z_a-z]*` | The ID of the workspace to describe. |

Response (`DescribeWorkspaceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `workspace` | [WorkspaceDescription](shapes-1.md#workspacedescription) | body |  | A structure that contains details about the workspace. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeWorkspaceConfiguration`

- Use this operation to return information about the configuration of a workspace. The configuration details returned include workspace configuration status, label set limits, and retention period.
- HTTP: `GET /workspaces/{workspaceId}/configuration` (success 200)
- CLI: `aws amp describe-workspace-configuration`
- boto3: `describe_workspace_configuration` (client `amp`)
- IAM actions: `aps:DescribeWorkspaceConfiguration`
- Read-only

Request (`DescribeWorkspaceConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workspaceId` | string | uri | yes | length 1..64; pattern `[0-9A-Za-z][-.0-9A-Z_a-z]*` | The ID of the workspace that you want to retrieve information for. To find the IDs of your workspaces, use the [ListWorkspaces](https://docs.aws.amazon.com/prometheus/latest/APIReference/API_ListWorkspaces.htm) operation. |

Response (`DescribeWorkspaceConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `workspaceConfiguration` | [WorkspaceConfigurationDescription](shapes-1.md#workspaceconfigurationdescription) | body |  | This structure contains the information about the workspace configuration. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetDefaultScraperConfiguration`

- The `GetDefaultScraperConfiguration` operation returns the default scraper configuration used when Amazon EKS creates a scraper for you.
- HTTP: `GET /scraperconfiguration` (success 200)
- CLI: `aws amp get-default-scraper-configuration`
- boto3: `get_default_scraper_configuration` (client `amp`)
- IAM actions: `aps:GetDefaultScraperConfiguration`
- Read-only

Request (`GetDefaultScraperConfigurationRequest`):

(no members)

Response (`GetDefaultScraperConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `configuration` | blob | body |  | The configuration file. Base 64 encoded. For more information, see [Scraper configuration](https://docs.aws.amazon.com/prometheus/latest/userguide/AMP-collector-how-to.html#AMP-collector-configuration)in the Amazon Managed Service for Prometheus User Guide. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

Example from the model (`smithy.api#examples` of `GetDefaultScraperConfiguration`, lines 4011-4017 of the model file, verbatim): GetDefaultScraperConfiguration

```json
          {
            "title": "GetDefaultScraperConfiguration",
            "input": {},
            "output": {
              "configuration": "blob"
            }
          }
```

### `ListAnomalyDetectors`

- Returns a paginated list of anomaly detectors for a workspace with optional filtering by alias.
- HTTP: `GET /workspaces/{workspaceId}/anomalydetectors` (success 200)
- CLI: `aws amp list-anomaly-detectors`
- boto3: `list_anomaly_detectors` (client `amp`)
- IAM actions: `aps:ListAnomalyDetectors`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `anomalyDetectors`
- Read-only

Request (`ListAnomalyDetectorsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workspaceId` | string | uri | yes | length 1..64; pattern `[0-9A-Za-z][-.0-9A-Z_a-z]*` | The identifier of the workspace containing the anomaly detectors to list. |
| `alias` | string | query `alias` | no | length 1..64; pattern `^[0-9A-Za-z][-.0-9A-Z_a-z]*$` | Filters the results to anomaly detectors with the specified alias. |
| `maxResults` | integer | query `maxResults` | no | range 1..1000 | The maximum number of results to return in a single call. Valid range is 1 to 1000. |
| `nextToken` | string | query `nextToken` | no | length ..1000 | The pagination token to continue retrieving results. |

Response (`ListAnomalyDetectorsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `anomalyDetectors` | list<[AnomalyDetectorSummary](shapes-1.md#anomalydetectorsummary)> | body |  | The list of anomaly detectors in the workspace. |
| `nextToken` | string | body | length ..1000 | The pagination token to retrieve the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListRuleGroupsNamespaces`

- Returns a list of rule groups namespaces in a workspace.
- HTTP: `GET /workspaces/{workspaceId}/rulegroupsnamespaces` (success 200)
- CLI: `aws amp list-rule-groups-namespaces`
- boto3: `list_rule_groups_namespaces` (client `amp`)
- IAM actions: `aps:ListRuleGroupsNamespaces`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `ruleGroupsNamespaces`
- Read-only

Request (`ListRuleGroupsNamespacesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workspaceId` | string | uri | yes | length 1..64; pattern `[0-9A-Za-z][-.0-9A-Z_a-z]*` | The ID of the workspace containing the rule groups namespaces. |
| `name` | string | query `name` | no | length 1..128; pattern `[0-9A-Za-z][-.0-9A-Z_a-z]*` | Use this parameter to filter the rule groups namespaces that are returned. Only the namespaces with names that begin with the value that you specify are returned. |
| `nextToken` | string | query `nextToken` | no | length ..1000 | The token for the next set of items to return. You receive this token from a previous call, and use it to get the next page of results. The other parameters must be the same as the initial call.<br>For example, if your initial request has `maxResults` of 10, and there are 12 rule groups namespaces to return, then your initial request will return 10 and a `nextToken`. Using the next token in a subsequent call will return the remaining 2 namespaces. |
| `maxResults` | integer | query `maxResults` | no | range 1..1000 | The maximum number of results to return. The default is 100. |

Response (`ListRuleGroupsNamespacesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ruleGroupsNamespaces` | list<[RuleGroupsNamespaceSummary](shapes-1.md#rulegroupsnamespacesummary)> | body |  | The returned list of rule groups namespaces. |
| `nextToken` | string | body | length ..1000 | A token indicating that there are more results to retrieve. You can use this token as part of your next `ListRuleGroupsNamespaces` request to retrieve those results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListScrapers`

- The `ListScrapers` operation lists all of the scrapers in your account. This includes scrapers being created or deleted. You can optionally filter the returned list.
- HTTP: `GET /scrapers` (success 200)
- CLI: `aws amp list-scrapers`
- boto3: `list_scrapers` (client `amp`)
- IAM actions: `aps:ListScrapers`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `scrapers`
- Read-only

Request (`ListScrapersRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `filters` | map<string, list<string>> | query `*` | no | length 1..4 | (Optional) A list of key-value pairs to filter the list of scrapers returned. Keys include `status`, `sourceArn`, `destinationArn`, and `alias`.<br>Filters on the same key are `OR`'d together, and filters on different keys are `AND`'d together. For example, `status=ACTIVE&status=CREATING&alias=Test`, will return all scrapers that have the alias Test, and are either in status ACTIVE or CREATING.<br>To find all active scrapers that are sending metrics to a specific Amazon Managed Service for Prometheus workspace, you would use the ARN of the workspace in a query:<br>`status=ACTIVE&destinationArn=arn:aws:aps:us-east-1:123456789012:workspace/ws-example1-1234-abcd-56ef-123456789012`<br>If this is included, it filters the results to only the scrapers that match the filter. |
| `nextToken` | string | query `nextToken` | no | length ..1000 | (Optional) The token for the next set of items to return. (You received this token from a previous call.) |
| `maxResults` | integer | query `maxResults` | no | range 1..1000 | Optional) The maximum number of scrapers to return in one `ListScrapers` operation. The range is 1-1000.<br>If you omit this parameter, the default of 100 is used. |

Response (`ListScrapersResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `scrapers` | list<[ScraperSummary](shapes-1.md#scrapersummary)> | body |  | A list of `ScraperSummary` structures giving information about scrapers in the account that match the filters provided. |
| `nextToken` | string | body | length ..1000 | A token indicating that there are more results to retrieve. You can use this token as part of your next `ListScrapers` operation to retrieve those results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `ListScrapers`, lines 4547-4596 of the model file, verbatim): ListScrapers, with filters

```json
          {
            "title": "ListScrapers, with filters",
            "input": {
              "filters": {
                "status": [
                  "ACTIVE"
                ],
                "sourceArn": [
                  "arn:aws:eks:us-west-2:123456789012:cluster/example1"
                ],
                "alias": [
                  "alias1"
                ]
              }
            },
            "output": {
              "scrapers": [
                {
                  "alias": "alias1",
                  "scraperId": "scraper-123",
                  "arn": "arn:aws:aps:us-west-2:123456789012:scraper/scraper-123",
                  "roleArn": "arn:aws:iam::123456789012:role/exampleRole",
                  "status": {
                    "statusCode": "ACTIVE"
                  },
                  "createdAt": "2023-01-01T00:00:00Z",
                  "lastModifiedAt": "2020-01-02T00:00:00Z",
                  "tags": {
                    "exampleTag": "exampleValue"
                  },
                  "source": {
                    "eksConfiguration": {
                      "clusterArn": "arn:aws:eks:us-west-2:123456789012:cluster/example1",
                      "securityGroupIds": [
                        "sg-abc123"
                      ],
                      "subnetIds": [
                        "subnet-abc123"
                      ]
                    }
                  },
                  "destination": {
                    "ampConfiguration": {
                      "workspaceArn": "arn:aws:aps:us-west-2:123456789012:workspace/ws-ogh2u499-ce12-hg89-v6c7-123412341234"
                    }
                  }
                }
              ]
            }
          }
```

### `ListTagsForResource`

- The `ListTagsForResource` operation returns the tags that are associated with an Amazon Managed Service for Prometheus resource. Currently, the only resources that can be tagged are scrapers, workspaces, and rule groups namespaces.
- HTTP: `GET /tags/{resourceArn}`
- CLI: `aws amp list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `amp`)
- IAM actions: `aps:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes |  | The ARN of the resource to list tages for. Must be a workspace, scraper, or rule groups namespace resource. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tags` | map<string, string> | body | length ..50 | The list of tag keys and values associated with the resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListWorkspaces`

- Lists all of the Amazon Managed Service for Prometheus workspaces in your account. This includes workspaces being created or deleted.
- HTTP: `GET /workspaces` (success 200)
- CLI: `aws amp list-workspaces`
- boto3: `list_workspaces` (client `amp`)
- IAM actions: `aps:ListWorkspaces`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `workspaces`
- Read-only

Request (`ListWorkspacesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length ..1000 | The token for the next set of items to return. You receive this token from a previous call, and use it to get the next page of results. The other parameters must be the same as the initial call.<br>For example, if your initial request has `maxResults` of 10, and there are 12 workspaces to return, then your initial request will return 10 and a `nextToken`. Using the next token in a subsequent call will return the remaining 2 workspaces. |
| `alias` | string | query `alias` | no | length 1..100 | If this is included, it filters the results to only the workspaces with names that start with the value that you specify here.<br>Amazon Managed Service for Prometheus will automatically strip any blank spaces from the beginning and end of the alias that you specify. |
| `maxResults` | integer | query `maxResults` | no | range 1..1000 | The maximum number of workspaces to return per request. The default is 100. |

Response (`ListWorkspacesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `workspaces` | list<[WorkspaceSummary](shapes-1.md#workspacesummary)> | body |  | An array of `WorkspaceSummary` structures containing information about the workspaces requested. |
| `nextToken` | string | body | length ..1000 | A token indicating that there are more results to retrieve. You can use this token as part of your next `ListWorkspaces` request to retrieve those results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `PutAlertManagerDefinition`

- Updates an existing alert manager definition in a workspace. If the workspace does not already have an alert manager definition, don't use this operation to create it. Instead, use `CreateAlertManagerDefinition`.
- HTTP: `PUT /workspaces/{workspaceId}/alertmanager/definition` (success 202)
- CLI: `aws amp put-alert-manager-definition`
- boto3: `put_alert_manager_definition` (client `amp`)
- IAM actions: `aps:PutAlertManagerDefinition`
- Idempotent

Request (`PutAlertManagerDefinitionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workspaceId` | string | uri | yes | length 1..64; pattern `[0-9A-Za-z][-.0-9A-Z_a-z]*` | The ID of the workspace to update the alert manager definition in. |
| `data` | blob | body | yes |  | The alert manager definition to use. A base64-encoded version of the YAML alert manager definition file.<br>For details about the alert manager definition, see [AlertManagedDefinitionData](https://docs.aws.amazon.com/prometheus/latest/APIReference/yaml-AlertManagerDefinitionData.html). |
| `clientToken` | string | body | no | length 1..64; pattern `^[!-~]+$` | A unique identifier that you can provide to ensure the idempotency of the request. Case-sensitive. |

Response (`PutAlertManagerDefinitionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `status` | [AlertManagerDefinitionStatus](shapes-1.md#alertmanagerdefinitionstatus) | body |  | A structure that returns the current status of the alert manager definition. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `PutAnomalyDetector`

- When you call `PutAnomalyDetector`, the operation creates a new anomaly detector if one doesn't exist, or updates an existing one. Each call to this operation triggers a complete retraining of the detector, which includes querying the minimum required samples and backfilling the detector with historical data. This process occurs regardless of whether you're making a minor change like updating the evaluation interval or making more substantial modifications. The operation serves as the single method for creating, updating, and retraining anomaly detectors.
- HTTP: `PUT /workspaces/{workspaceId}/anomalydetectors/{anomalyDetectorId}` (success 202)
- CLI: `aws amp put-anomaly-detector`
- boto3: `put_anomaly_detector` (client `amp`)
- IAM actions: `aps:PutAnomalyDetector`
- Idempotent

Request (`PutAnomalyDetectorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workspaceId` | string | uri | yes | length 1..64; pattern `[0-9A-Za-z][-.0-9A-Z_a-z]*` | The identifier of the workspace containing the anomaly detector to update. |
| `anomalyDetectorId` | string | uri | yes | length 1..64; pattern `^ad-[0-9A-Za-z][-.0-9A-Z_a-z]*$` | The identifier of the anomaly detector to update. |
| `evaluationIntervalInSeconds` | integer | body | no | range 30..86400; model default `60` | The frequency, in seconds, at which the anomaly detector evaluates metrics. |
| `missingDataAction` | [AnomalyDetectorMissingDataAction](shapes-1.md#anomalydetectormissingdataaction) | body | no |  | Specifies the action to take when data is missing during evaluation. |
| `configuration` | [AnomalyDetectorConfiguration](shapes-1.md#anomalydetectorconfiguration) | body | yes |  | The algorithm configuration for the anomaly detector. |
| `labels` | map<string, string> | body | no |  | The Amazon Managed Service for Prometheus metric labels to associate with the anomaly detector. |
| `clientToken` | string | body | no | length 1..64; pattern `^[!-~]+$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |

Response (`PutAnomalyDetectorResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `anomalyDetectorId` | string | body | length 1..64; pattern `^ad-[0-9A-Za-z][-.0-9A-Z_a-z]*$` | The unique identifier of the updated anomaly detector. |
| `arn` | string | body | pattern `^arn:aws[-a-z]*:aps:[-a-z0-9]+:[0-9]{12}:anomalydetector/ws-.+/ad-.+$` | The Amazon Resource Name (ARN) of the updated anomaly detector. |
| `status` | [AnomalyDetectorStatus](shapes-1.md#anomalydetectorstatus) | body |  | The status information of the updated anomaly detector. |
| `tags` | map<string, string> | body | length ..50 | The tags applied to the updated anomaly detector. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `PutResourcePolicy`

- Creates or updates a resource-based policy for an Amazon Managed Service for Prometheus workspace. Use resource-based policies to grant permissions to other AWS accounts or services to access your workspace.<br>Only Prometheus-compatible APIs can be used for workspace sharing. You can add non-Prometheus-compatible APIs to the policy, but they will be ignored. For more information, see [Prometheus-compatible APIs](https://docs.aws.amazon.com/prometheus/latest/userguide/AMP-APIReference-Prometheus-Compatible-Apis.html) in the Amazon Managed Service for Prometheus User Guide.<br>If your workspace uses customer-managed KMS keys for encryption, you must grant the principals in your resource-based policy access to those KMS keys. You can do this by creating KMS grants. For more information, see [CreateGrant](https://docs.aws.amazon.com/kms/latest/APIReference/API_CreateGrant.html) in the AWS Key Management Service API Reference and [Encryption at rest](https://docs.aws.amazon.com/prometheus/latest/userguide/encryption-at-rest-Amazon-Service-Prometheus.html) in the Amazon Managed Service for Prometheus User Guide.<br>For more information about working with IAM, see [Using Amazon Managed Service for Prometheus with IAM](https://docs.aws.amazon.com/prometheus/latest/userguide/security_iam_service-with-iam.html) in the Amazon Managed Service for Prometheus User Guide.
- HTTP: `PUT /workspaces/{workspaceId}/policy` (success 202)
- CLI: `aws amp put-resource-policy`
- boto3: `put_resource_policy` (client `amp`)
- IAM actions: `aps:PutResourcePolicy`
- Idempotent

Request (`PutResourcePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workspaceId` | string | uri | yes | length 1..64; pattern `[0-9A-Za-z][-.0-9A-Z_a-z]*` | The ID of the workspace to attach the resource-based policy to. |
| `policyDocument` | string | body | yes |  | The JSON policy document to use as the resource-based policy. This policy defines the permissions that other AWS accounts or services have to access your workspace. |
| `clientToken` | string | body | no | length 1..64; pattern `^[!-~]+$` | A unique, case-sensitive identifier that you provide to ensure the request is safe to retry (idempotent). |
| `revisionId` | string | body | no |  | The revision ID of the policy to update. Use this parameter to ensure that you are updating the correct version of the policy. If you don't specify a revision ID, the policy is updated regardless of its current revision.<br>For the first PUT request on a workspace that doesn't have an existing resource policy, you can specify `NO_POLICY` as the revision ID. |

Response (`PutResourcePolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policyStatus` | string | body |  | The current status of the resource-based policy. |
| `revisionId` | string | body |  | The revision ID of the newly created or updated resource-based policy. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `PutRuleGroupsNamespace`

- Updates an existing rule groups namespace within a workspace. A rule groups namespace is associated with exactly one rules file. A workspace can have multiple rule groups namespaces.<br>Important:<br>The combined length of a rule group namespace and a rule group name cannot exceed 721 UTF-8 bytes.<br>Use this operation only to update existing rule groups namespaces. To create a new rule groups namespace, use `CreateRuleGroupsNamespace`.<br>You can't use this operation to add tags to an existing rule groups namespace. Instead, use `TagResource`.
- HTTP: `PUT /workspaces/{workspaceId}/rulegroupsnamespaces/{name}` (success 202)
- CLI: `aws amp put-rule-groups-namespace`
- boto3: `put_rule_groups_namespace` (client `amp`)
- IAM actions: `aps:PutRuleGroupsNamespace`
- Idempotent

Request (`PutRuleGroupsNamespaceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workspaceId` | string | uri | yes | length 1..64; pattern `[0-9A-Za-z][-.0-9A-Z_a-z]*` | The ID of the workspace where you are updating the rule groups namespace. |
| `name` | string | uri | yes | length 1..128; pattern `[0-9A-Za-z][-.0-9A-Z_a-z]*` | The name of the rule groups namespace that you are updating. |
| `data` | blob | body | yes |  | The new rules file to use in the namespace. A base64-encoded version of the YAML rule groups file.<br>For details about the rule groups namespace structure, see [RuleGroupsNamespaceData](https://docs.aws.amazon.com/prometheus/latest/APIReference/yaml-RuleGroupsNamespaceData.html). |
| `clientToken` | string | body | no | length 1..64; pattern `^[!-~]+$` | A unique identifier that you can provide to ensure the idempotency of the request. Case-sensitive. |

Response (`PutRuleGroupsNamespaceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `name` | string | body | length 1..128; pattern `[0-9A-Za-z][-.0-9A-Z_a-z]*` | The name of the rule groups namespace that was updated. |
| `arn` | string | body |  | The ARN of the rule groups namespace. |
| `status` | [RuleGroupsNamespaceStatus](shapes-1.md#rulegroupsnamespacestatus) | body |  | A structure that includes the current status of the rule groups namespace. |
| `tags` | map<string, string> | body | length ..50 | The list of tag keys and values that are associated with the namespace. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- The `TagResource` operation associates tags with an Amazon Managed Service for Prometheus resource. The only resources that can be tagged are rule groups namespaces, scrapers, and workspaces.<br>If you specify a new tag key for the resource, this tag is appended to the list of tags associated with the resource. If you specify a tag key that is already associated with the resource, the new tag value that you specify replaces the previous value for that tag. To remove a tag, use `UntagResource`.
- HTTP: `POST /tags/{resourceArn}`
- CLI: `aws amp tag-resource`
- boto3: `tag_resource` (client `amp`)
- IAM actions: `aps:TagResource`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes |  | The ARN of the resource to apply tags to. |
| `tags` | map<string, string> | body | yes | length ..50 | The list of tag keys and values to associate with the resource.<br>Keys must not begin with `aws:`. |

Response (`TagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Removes the specified tags from an Amazon Managed Service for Prometheus resource. The only resources that can be tagged are rule groups namespaces, scrapers, and workspaces.
- HTTP: `DELETE /tags/{resourceArn}`
- CLI: `aws amp untag-resource`
- boto3: `untag_resource` (client `amp`)
- IAM actions: `aps:UntagResource`
- Idempotent

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes |  | The ARN of the resource from which to remove a tag. |
| `tagKeys` | list<string> | query `tagKeys` | yes |  | The keys of the tags to remove. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateLoggingConfiguration`

- Updates the log group ARN or the workspace ID of the current rules and alerting logging configuration.<br>Note:<br>These logging configurations are only for rules and alerting logs.
- HTTP: `PUT /workspaces/{workspaceId}/logging` (success 202)
- CLI: `aws amp update-logging-configuration`
- boto3: `update_logging_configuration` (client `amp`)
- IAM actions: `aps:UpdateLoggingConfiguration`
- Idempotent

Request (`UpdateLoggingConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workspaceId` | string | uri | yes | length 1..64; pattern `[0-9A-Za-z][-.0-9A-Z_a-z]*` | The ID of the workspace to update the logging configuration for. |
| `logGroupArn` | string | body | yes | pattern `^arn:aws[a-z0-9-]*:logs:[a-z0-9-]+:[0-9]{12}:log-group:[A-Za-z0-9\.\-\_\#/]{1,512}\:\*$` | The ARN of the CloudWatch log group to which the vended log data will be published. |
| `clientToken` | string | body | no | length 1..64; pattern `^[!-~]+$` | A unique identifier that you can provide to ensure the idempotency of the request. Case-sensitive. |

Response (`UpdateLoggingConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `status` | [LoggingConfigurationStatus](shapes-1.md#loggingconfigurationstatus) | body |  | A structure that contains the current status of the logging configuration. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateQueryLoggingConfiguration`

- Updates the query logging configuration for the specified workspace.
- HTTP: `PUT /workspaces/{workspaceId}/logging/query` (success 202)
- CLI: `aws amp update-query-logging-configuration`
- boto3: `update_query_logging_configuration` (client `amp`)
- IAM actions: `aps:UpdateQueryLoggingConfiguration`
- Idempotent

Request (`UpdateQueryLoggingConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workspaceId` | string | uri | yes | length 1..64; pattern `[0-9A-Za-z][-.0-9A-Z_a-z]*` | The ID of the workspace for which to update the query logging configuration. |
| `destinations` | list<[LoggingDestination](shapes-1.md#loggingdestination)> | body | yes | length 1..1 | The destinations where query logs will be sent. Only CloudWatch Logs destination is supported. The list must contain exactly one element. |
| `clientToken` | string | body | no | length 1..64; pattern `^[!-~]+$` | (Optional) A unique, case-sensitive identifier that you can provide to ensure the idempotency of the request. |

Response (`UpdateQueryLoggingConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `status` | [QueryLoggingConfigurationStatus](shapes-1.md#queryloggingconfigurationstatus) | body |  | The current status of the query logging configuration. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateScraper`

- Updates an existing scraper.<br>You can't use this function to update the source from which the scraper is collecting metrics. To change the source, delete the scraper and create a new one.
- HTTP: `PUT /scrapers/{scraperId}` (success 202)
- CLI: `aws amp update-scraper`
- boto3: `update_scraper` (client `amp`)
- IAM actions: `aps:UpdateScraper`, `iam:PassRole`
- Idempotent

Request (`UpdateScraperRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `scraperId` | string | uri | yes | length 1..64; pattern `^[0-9A-Za-z][-.0-9A-Z_a-z]*$` | The ID of the scraper to update. |
| `alias` | string | body | no | length 1..100; pattern `^[0-9A-Za-z][-.0-9A-Z_a-z]*$` | The new alias of the scraper. |
| `scrapeConfiguration` | [ScrapeConfiguration](shapes-1.md#scrapeconfiguration) | body | no |  | Contains the base-64 encoded YAML configuration for the scraper.<br>Note:<br>For more information about configuring a scraper, see [Using an Amazon Web Services managed collector](https://docs.aws.amazon.com/prometheus/latest/userguide/AMP-collector-how-to.html) in the Amazon Managed Service for Prometheus User Guide. |
| `destination` | [Destination](shapes-1.md#destination) | body | no |  | The new destination where the scraper sends metrics. Valid destinations are Amazon Managed Service for Prometheus workspaces and CloudWatch datasets. |
| `roleConfiguration` | [RoleConfiguration](shapes-1.md#roleconfiguration) | body | no |  | Use this structure to enable cross-account access, so that you can use a target account to access Prometheus metrics from source accounts. |
| `clientToken` | string | body | no | length 1..64; pattern `^[!-~]+$` | A unique identifier that you can provide to ensure the idempotency of the request. Case-sensitive. |
| `exporters` | list<[ExporterConfiguration](shapes-1.md#exporterconfiguration)> | body | no | length ..1 | The exporter configurations for the scraper. You can configure at most one exporter, for either an Amazon OpenSearch Service domain or an Amazon MSK cluster. If you don't specify a value, the existing exporter configuration remains unchanged. Specify an empty list to remove the exporter. |

Response (`UpdateScraperResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `scraperId` | string | body | length 1..64; pattern `^[0-9A-Za-z][-.0-9A-Z_a-z]*$` | The ID of the updated scraper. |
| `arn` | string | body |  | The Amazon Resource Name (ARN) of the updated scraper. |
| `status` | [ScraperStatus](shapes-1.md#scraperstatus) | body |  | A structure that displays the current status of the scraper. |
| `tags` | map<string, string> | body | length ..50 | The list of tag keys and values that are associated with the scraper. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `UpdateScraper`, lines 7021-7046 of the model file, verbatim): UpdateScraper with all optional parameters

```json
          {
            "title": "UpdateScraper with all optional parameters",
            "input": {
              "scraperId": "scraper-123",
              "alias": "alias-update",
              "scrapeConfiguration": {
                "configurationBlob": "blob-update"
              },
              "destination": {
                "ampConfiguration": {
                  "workspaceArn": "arn:aws:aps:us-west-2:123456789012:workspace/ws-ogh2u499-ce12-hg89-v6c7-123412341234-update"
                }
              },
              "clientToken": "token"
            },
            "output": {
              "scraperId": "scraper-123",
              "arn": "arn:aws:aps:us-west-2:123456789012:scraper/scraper-123",
              "status": {
                "statusCode": "UPDATING"
              },
              "tags": {
                "exampleTag": "exampleValue"
              }
            }
          }
```

### `UpdateScraperLoggingConfiguration`

- Updates the logging configuration for a Amazon Managed Service for Prometheus scraper.
- HTTP: `PUT /scrapers/{scraperId}/logging-configuration` (success 202)
- CLI: `aws amp update-scraper-logging-configuration`
- boto3: `update_scraper_logging_configuration` (client `amp`)
- IAM actions: `aps:UpdateScraperLoggingConfiguration`
- Idempotent

Request (`UpdateScraperLoggingConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `scraperId` | string | uri | yes | length 1..64; pattern `^[0-9A-Za-z][-.0-9A-Z_a-z]*$` | The ID of the scraper whose logging configuration will be updated. |
| `loggingDestination` | [ScraperLoggingDestination](shapes-1.md#scraperloggingdestination) | body | yes |  | The destination where scraper logs will be sent. |
| `scraperComponents` | list<[ScraperComponent](shapes-1.md#scrapercomponent)> | body | no | length 1.. | The list of scraper components to configure for logging. |

Response (`UpdateScraperLoggingConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `status` | [ScraperLoggingConfigurationStatus](shapes-1.md#scraperloggingconfigurationstatus) | body |  | The status of the updated scraper logging configuration. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateWorkspaceAlias`

- Updates the alias of an existing workspace.
- HTTP: `POST /workspaces/{workspaceId}/alias` (success 204)
- CLI: `aws amp update-workspace-alias`
- boto3: `update_workspace_alias` (client `amp`)
- IAM actions: `aps:UpdateWorkspaceAlias`
- Idempotent

Request (`UpdateWorkspaceAliasRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workspaceId` | string | uri | yes | length 1..64; pattern `[0-9A-Za-z][-.0-9A-Z_a-z]*` | The ID of the workspace to update. |
| `alias` | string | body | no | length 1..100 | The new alias for the workspace. It does not need to be unique.<br>Amazon Managed Service for Prometheus will automatically strip any blank spaces from the beginning and end of the alias that you specify. |
| `clientToken` | string | body | no | length 1..64; pattern `^[!-~]+$` | A unique identifier that you can provide to ensure the idempotency of the request. Case-sensitive. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateWorkspaceConfiguration`

- Use this operation to create or update the label sets, label set limits, and retention period of a workspace.<br>You must specify at least one of `limitsPerLabelSet` or `retentionPeriodInDays` for the request to be valid.
- HTTP: `PATCH /workspaces/{workspaceId}/configuration` (success 202)
- CLI: `aws amp update-workspace-configuration`
- boto3: `update_workspace_configuration` (client `amp`)
- IAM actions: `aps:UpdateWorkspaceConfiguration`
- Idempotent

Request (`UpdateWorkspaceConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `workspaceId` | string | uri | yes | length 1..64; pattern `[0-9A-Za-z][-.0-9A-Z_a-z]*` | The ID of the workspace that you want to update. To find the IDs of your workspaces, use the [ListWorkspaces](https://docs.aws.amazon.com/prometheus/latest/APIReference/API_ListWorkspaces.htm) operation. |
| `clientToken` | string | body | no | length 1..64; pattern `^[!-~]+$` | You can include a token in your operation to make it an idempotent opeartion. |
| `limitsPerLabelSet` | list<[LimitsPerLabelSet](shapes-1.md#limitsperlabelset)> | body | no |  | This is an array of structures, where each structure defines a label set for the workspace, and defines the active time series limit for each of those label sets. Each label name in a label set must be unique. |
| `retentionPeriodInDays` | integer | body | no | range 1.. | Specifies how many days that metrics will be retained in the workspace. |
| `outOfOrderTimeWindowInSeconds` | integer | body | no | range 0.. | Specifies the time window in seconds for accepting out of order samples. Out of order samples older than this window are rejected. |
| `ruleQueryOffsetInSeconds` | integer | body | no | range 0.. | Specifies the duration in seconds to offset rule evaluation queries into the past. This allows ingested samples to be available before rule evaluation. |

Response (`UpdateWorkspaceConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `status` | [WorkspaceConfigurationStatus](shapes-1.md#workspaceconfigurationstatus) | body |  | The status of the workspace configuration. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/amp/service/2020-08-01/amp-2020-08-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_amp.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/amp/2020-08-01/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- 1 official example(s) of the operations on this page are not shown: the secret-pattern gate matched a value that is neither one of the documented AWS example credentials on its allowlist nor a value containing the uppercase placeholder marker `EXAMPLE`.
- Source: https://docs.aws.amazon.com/cli/latest/reference/amp/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
