---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/amp/service/2020-08-01/amp-2020-08-01.json
---

# Amazon Prometheus Service data types (amp)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `amp`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/amp/service/2020-08-01/amp-2020-08-01.json#L1166-L1179 (shape `AnomalyDetectorConfiguration`, lines 1166-1179 of the model file, verbatim):

```json
    "com.amazonaws.amp#AnomalyDetectorConfiguration": {
      "type": "union",
      "members": {
        "randomCutForest": {
          "target": "com.amazonaws.amp#RandomCutForestConfiguration",
          "traits": {
            "smithy.api#documentation": "<p>The Random Cut Forest algorithm configuration for anomaly detection.</p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>The configuration for the anomaly detection algorithm.</p>"
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You do not have sufficient access to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | Description of the error. |

### AlertManagerDefinitionDescription

- Kind: structure
- The details of an alert manager definition. It is the configuration for the alert manager, including information about receivers for routing alerts.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [AlertManagerDefinitionStatus](shapes-1.md#alertmanagerdefinitionstatus) | yes |  | A structure that displays the current status of the alert manager definition.. |
| `data` | blob | yes |  | The actual alert manager definition.<br>For details about the alert manager definition, see [AlertManagedDefinitionData](https://docs.aws.amazon.com/prometheus/latest/APIReference/yaml-AlertManagerDefinitionData.html). |
| `createdAt` | timestamp | yes |  | The date and time that the alert manager definition was created. |
| `modifiedAt` | timestamp | yes |  | The date and time that the alert manager definition was most recently changed. |

### AlertManagerDefinitionStatus

- Kind: structure
- The status of the alert manager.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `statusCode` | string | yes |  | The current status of the alert manager. |
| `statusReason` | string | no |  | If there is a failure, the reason for the failure. |

### AmpConfiguration

- Kind: structure
- The `AmpConfiguration` structure defines the Amazon Managed Service for Prometheus instance a scraper should send metrics to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `workspaceArn` | string | yes | pattern `^arn:aws[-a-z]*:aps:[-a-z0-9]+:[0-9]{12}:workspace/.+$` | ARN of the Amazon Managed Service for Prometheus workspace. |

### AnomalyDetectorConfiguration

- Kind: union
- The configuration for the anomaly detection algorithm.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `randomCutForest` | [RandomCutForestConfiguration](shapes-1.md#randomcutforestconfiguration) | no |  | The Random Cut Forest algorithm configuration for anomaly detection. |

### AnomalyDetectorDescription

- Kind: structure
- Detailed information about an anomaly detector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | pattern `^arn:aws[-a-z]*:aps:[-a-z0-9]+:[0-9]{12}:anomalydetector/ws-.+/ad-.+$` | The Amazon Resource Name (ARN) of the anomaly detector. |
| `anomalyDetectorId` | string | yes | length 1..64; pattern `^ad-[0-9A-Za-z][-.0-9A-Z_a-z]*$` | The unique identifier of the anomaly detector. |
| `alias` | string | yes | length 1..64; pattern `^[0-9A-Za-z][-.0-9A-Z_a-z]*$` | The user-friendly name of the anomaly detector. |
| `evaluationIntervalInSeconds` | integer | no | range 30..86400 | The frequency, in seconds, at which the anomaly detector evaluates metrics. |
| `missingDataAction` | [AnomalyDetectorMissingDataAction](shapes-1.md#anomalydetectormissingdataaction) | no |  | The action taken when data is missing during evaluation. |
| `configuration` | [AnomalyDetectorConfiguration](shapes-1.md#anomalydetectorconfiguration) | no |  | The algorithm configuration of the anomaly detector. |
| `labels` | map<string, string> | no |  | The Amazon Managed Service for Prometheus metric labels associated with the anomaly detector. |
| `status` | [AnomalyDetectorStatus](shapes-1.md#anomalydetectorstatus) | yes |  | The current status of the anomaly detector. |
| `createdAt` | timestamp | yes |  | The timestamp when the anomaly detector was created. |
| `modifiedAt` | timestamp | yes |  | The timestamp when the anomaly detector was last modified. |
| `tags` | map<string, string> | no | length ..50 | The tags applied to the anomaly detector. |

### AnomalyDetectorMissingDataAction

- Kind: union
- Specifies the action to take when data is missing during anomaly detection evaluation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `markAsAnomaly` | boolean | no |  | Marks missing data points as anomalies. |
| `skip` | boolean | no |  | Skips evaluation when data is missing. |

### AnomalyDetectorStatus

- Kind: structure
- The status information of an anomaly detector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `statusCode` | [AnomalyDetectorStatusCode](shapes-1.md#anomalydetectorstatuscode) | yes |  | The status code of the anomaly detector. |
| `statusReason` | string | no |  | A description of the current status of the anomaly detector. |

### AnomalyDetectorStatusCode

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `ACTIVE` |  |
| `UPDATING` |  |
| `DELETING` |  |
| `CREATION_FAILED` |  |
| `UPDATE_FAILED` |  |
| `DELETION_FAILED` |  |

### AnomalyDetectorSummary

- Kind: structure
- Summary information about an anomaly detector for list operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | pattern `^arn:aws[-a-z]*:aps:[-a-z0-9]+:[0-9]{12}:anomalydetector/ws-.+/ad-.+$` | The Amazon Resource Name (ARN) of the anomaly detector. |
| `anomalyDetectorId` | string | yes | length 1..64; pattern `^ad-[0-9A-Za-z][-.0-9A-Z_a-z]*$` | The unique identifier of the anomaly detector. |
| `alias` | string | yes | length 1..64; pattern `^[0-9A-Za-z][-.0-9A-Z_a-z]*$` | The user-friendly name of the anomaly detector. |
| `status` | [AnomalyDetectorStatus](shapes-1.md#anomalydetectorstatus) | yes |  | The current status of the anomaly detector. |
| `createdAt` | timestamp | yes |  | The timestamp when the anomaly detector was created. |
| `modifiedAt` | timestamp | yes |  | The timestamp when the anomaly detector was last modified. |
| `tags` | map<string, string> | no | length ..50 | The tags applied to the anomaly detector. |

### CloudWatchConfiguration

- Kind: structure
- The configuration identifies the CloudWatch dataset used as a scraper destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `datasetArn` | string | yes | pattern `^arn:aws[-a-z]*:cloudwatch:[-a-z0-9]+:[0-9]{12}:dataset\/.+$` | The Amazon Resource Name (ARN) of the CloudWatch dataset. To use the default dataset, specify `arn:aws:cloudwatch:<region>:<account-id>:dataset/default`. |

### CloudWatchLogDestination

- Kind: structure
- Configuration details for logging to CloudWatch Logs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logGroupArn` | string | yes | pattern `^arn:aws[a-z0-9-]*:logs:[a-z0-9-]+:[0-9]{12}:log-group:[A-Za-z0-9\.\-\_\#/]{1,512}\:\*$` | The ARN of the CloudWatch log group to which the vended log data will be published. This log group must exist prior to calling this operation. |

### ComponentConfig

- Kind: structure
- Configuration settings for a scraper component.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `options` | map<string, string> | no |  | Configuration options for the scraper component. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The request would cause an inconsistent state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | Description of the error. |
| `resourceId` | string | yes |  | Identifier of the resource affected. |
| `resourceType` | string | yes |  | Type of the resource affected. |

### Destination

- Kind: union
- Where to send the metrics from a scraper.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ampConfiguration` | [AmpConfiguration](shapes-1.md#ampconfiguration) | no |  | The Amazon Managed Service for Prometheus workspace to send metrics to. |
| `cloudWatchConfiguration` | [CloudWatchConfiguration](shapes-1.md#cloudwatchconfiguration) | no |  | The CloudWatch dataset to send metrics to. |

### EksConfiguration

- Kind: structure
- The `EksConfiguration` structure describes the connection to the Amazon EKS cluster from which a scraper collects metrics.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clusterArn` | string | yes | pattern `^arn:aws[-a-z]*:eks:[-a-z0-9]+:[0-9]{12}:cluster/.+$` | ARN of the Amazon EKS cluster. |
| `securityGroupIds` | list<string> | no | length 1..5 | A list of the security group IDs for the Amazon EKS cluster VPC configuration. |
| `subnetIds` | list<string> | yes | length 1..5 | A list of subnet IDs for the Amazon EKS cluster VPC configuration. |

### ExporterConfiguration

- Kind: union
- Contains the configuration for an exporter managed by the scraper.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `openSearchConfiguration` | [OpenSearchExporterConfiguration](shapes-1.md#opensearchexporterconfiguration) | no |  | The configuration that the scraper uses to export metrics to an Amazon OpenSearch Service domain. |
| `kafkaConfiguration` | [KafkaExporterConfiguration](shapes-1.md#kafkaexporterconfiguration) | no |  | The configuration that the scraper uses to collect metrics from an Amazon MSK cluster through a managed Kafka exporter. |

### IgnoreNearExpected

- Kind: union
- Configuration for threshold settings that determine when values near expected values should be ignored during anomaly detection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `amount` | double | no | range 0.. | The absolute amount by which values can differ from expected values before being considered anomalous. |
| `ratio` | double | no | range 0.. | The ratio by which values can differ from expected values before being considered anomalous. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- An unexpected error occurred during the processing of the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | Description of the error. |
| `retryAfterSeconds` | integer | no |  | Advice to clients on when the call can be safely retried. |

### KafkaExporterConfiguration

- Kind: structure
- The configuration for collecting broker, topic, and consumer-group metrics from an Amazon MSK cluster through a managed Kafka exporter. The cluster must be active, have IAM authentication enabled, and be in the same account and Region as the scraper. Provisioned clusters with Standard brokers are supported. MSK Serverless clusters are not supported.<br>Use a VPC source that can connect to the cluster's IAM bootstrap brokers. The exporter authenticates with the scraper's service-linked role. Metrics can be sent to an Amazon Managed Service for Prometheus workspace or a CloudWatch dataset.<br>You must have an Amazon MSK cluster policy that grants the scraper's service-linked role access to the cluster. Without this policy, the scraper collects no Kafka metrics. For the required actions and example policies, see [Grant the scraper access to the cluster](https://docs.aws.amazon.com/prometheus/latest/userguide/prom-msk-kafka-exporter.html#prom-msk-kafka-exporter-access) in the Amazon Managed Service for Prometheus User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clusterArn` | string | yes | pattern `^arn:aws[-a-z]*:kafka:[-a-z0-9]+:[0-9]{12}:cluster\/.+$` | The Amazon Resource Name (ARN) of the Amazon MSK cluster. |
| `topicFilter` | string | no | length 1..256 | An anchored RE2 regular expression that selects the Kafka topics to monitor. The expression must start with `^` and end with `$`. If omitted, the default is `^.*$`, which selects all topics. |
| `consumerGroupFilter` | string | no | length 1..256 | An anchored RE2 regular expression that selects the Kafka consumer groups to monitor. The expression must start with `^` and end with `$`. If omitted, the default is `^.*$`, which selects all consumer groups. |

### LimitsPerLabelSet

- Kind: structure
- This structure defines one label set used to enforce active time series limits for the workspace, and defines the limit for that label set.<br>A label set is a unique combination of label-value pairs. Use them to control time series limits and to monitor usage by specific label groups. Example label sets might be `team:finance` or `env:prod`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `limits` | [LimitsPerLabelSetEntry](shapes-1.md#limitsperlabelsetentry) | yes |  | This structure contains the information about the limits that apply to time series that match this label set. |
| `labelSet` | map<string, string> | yes |  | This defines one label set that will have an enforced active time series limit.<br>Label values accept ASCII characters and must contain at least one character that isn't whitespace. ASCII control characters are not accepted. If the label name is metric name label `__name__`, then the metric part of the name must conform to the following pattern: `[a-zA-Z_:][a-zA-Z0-9_:]*` |

### LimitsPerLabelSetEntry

- Kind: structure
- This structure contains the information about the limits that apply to time series that match one label set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxSeries` | long | no | range 0.. | The maximum number of active series that can be ingested that match this label set.<br>Setting this to 0 causes no label set limit to be enforced, but it does cause Amazon Managed Service for Prometheus to vend label set metrics to CloudWatch |

### LoggingConfigurationMetadata

- Kind: structure
- Contains information about the current rules and alerting logging configuration for the workspace.<br>Note:<br>These logging configurations are only for rules and alerting logs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [LoggingConfigurationStatus](shapes-1.md#loggingconfigurationstatus) | yes |  | The current status of the logging configuration. |
| `workspace` | string | yes | length 1..64; pattern `[0-9A-Za-z][-.0-9A-Z_a-z]*` | The ID of the workspace the logging configuration is for. |
| `logGroupArn` | string | yes | pattern `^arn:aws[a-z0-9-]*:logs:[a-z0-9-]+:[0-9]{12}:log-group:[A-Za-z0-9\.\-\_\#/]{1,512}\:\*$` | The ARN of the CloudWatch log group to which the vended log data will be published. |
| `createdAt` | timestamp | yes |  | The date and time that the logging configuration was created. |
| `modifiedAt` | timestamp | yes |  | The date and time that the logging configuration was most recently changed. |

### LoggingConfigurationStatus

- Kind: structure
- The status of the logging configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `statusCode` | string | yes |  | The current status of the current rules and alerting logging configuration.<br>Note:<br>These logging configurations are only for rules and alerting logs. |
| `statusReason` | string | no |  | If failed, the reason for the failure. |

### LoggingDestination

- Kind: structure
- Defines a destination and its associated filtering criteria for query logging.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cloudWatchLogs` | [CloudWatchLogDestination](shapes-1.md#cloudwatchlogdestination) | yes |  | Configuration details for logging to CloudWatch Logs. |
| `filters` | [LoggingFilter](shapes-1.md#loggingfilter) | yes |  | Filtering criteria that determine which queries are logged. |

### LoggingFilter

- Kind: structure
- Filtering criteria that determine which queries are logged.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `qspThreshold` | long | yes | range 0.. | The Query Samples Processed (QSP) threshold above which queries will be logged. Queries processing more samples than this threshold will be captured in logs. |

### OpenSearchExporterConfiguration

- Kind: structure
- The configuration for exporting metrics to an Amazon OpenSearch Service domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainArn` | string | yes | pattern `^arn:aws[-a-z]*:es:[-a-z0-9]+:[0-9]{12}:domain\/.+$` | The Amazon Resource Name (ARN) of the Amazon OpenSearch Service domain. |

### QueryLoggingConfigurationMetadata

- Kind: structure
- The metadata for a query logging configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [QueryLoggingConfigurationStatus](shapes-1.md#queryloggingconfigurationstatus) | yes |  | The current status of the query logging configuration. |
| `workspace` | string | yes | length 1..64; pattern `[0-9A-Za-z][-.0-9A-Z_a-z]*` | The ID of the workspace associated with this query logging configuration. |
| `destinations` | list<[LoggingDestination](shapes-1.md#loggingdestination)> | yes | length 1..1 | The configured destinations for the query logging configuration. |
| `createdAt` | timestamp | yes |  | The date and time when the query logging configuration was created. |
| `modifiedAt` | timestamp | yes |  | The date and time when the query logging configuration was last modified. |

### QueryLoggingConfigurationStatus

- Kind: structure
- The status information for a query logging configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `statusCode` | string | yes |  | The current status of the query logging configuration. |
| `statusReason` | string | no |  | If there is a failure, the reason for the failure. |

### RandomCutForestConfiguration

- Kind: structure
- Configuration for the Random Cut Forest algorithm used for anomaly detection in time-series data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `query` | string | yes | length 1..8192 | The Prometheus query used to retrieve the time-series data for anomaly detection.<br>Important:<br>Random Cut Forest queries must be wrapped by a supported PromQL aggregation operator. For more information, see [Aggregation operators](https://prometheus.io/docs/prometheus/latest/querying/operators/#aggregation-operators) on the Prometheus docs website.<br>Supported PromQL aggregation operators: `avg`, `count`, `group`, `max`, `min`, `quantile`, `stddev`, `stdvar`, and `sum`. |
| `shingleSize` | integer | no | range 2..1024; model default `8` | The number of consecutive data points used to create a shingle for the Random Cut Forest algorithm. The default number is 8 consecutive data points. |
| `sampleSize` | integer | no | range 256..1024; model default `256` | The number of data points sampled from the input stream for the Random Cut Forest algorithm. The default number is 256 consecutive data points. |
| `ignoreNearExpectedFromAbove` | [IgnoreNearExpected](shapes-1.md#ignorenearexpected) | no |  | Configuration for ignoring values that are near expected values from above during anomaly detection. |
| `ignoreNearExpectedFromBelow` | [IgnoreNearExpected](shapes-1.md#ignorenearexpected) | no |  | Configuration for ignoring values that are near expected values from below during anomaly detection. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The request references a resources that doesn't exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | Description of the error. |
| `resourceId` | string | yes |  | Identifier of the resource affected. |
| `resourceType` | string | yes |  | Type of the resource affected. |

### RoleConfiguration

- Kind: structure
- Use this structure to enable cross-account access, so that you can use a target account to access Prometheus metrics from source accounts.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sourceRoleArn` | string | no | pattern `^arn:aws[-a-z]*:iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of the role used in the source account to enable cross-account scraping. For information about the contents of this policy, see [Cross-account setup](https://docs.aws.amazon.com/prometheus/latest/userguide/AMP-collector-how-to.html#cross-account-remote-write). |
| `targetRoleArn` | string | no | pattern `^arn:aws[-a-z]*:iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of the role used in the target account to enable cross-account scraping. For information about the contents of this policy, see [Cross-account setup](https://docs.aws.amazon.com/prometheus/latest/userguide/AMP-collector-how-to.html#cross-account-remote-write). |

### RuleGroupsNamespaceDescription

- Kind: structure
- The details about one rule groups namespace.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes |  | The ARN of the rule groups namespace. For example, `arn:aws:aps:<region>:123456789012:rulegroupsnamespace/ws-example1-1234-abcd-5678-ef90abcd1234/rulesfile1`. |
| `name` | string | yes | length 1..128; pattern `[0-9A-Za-z][-.0-9A-Z_a-z]*` | The name of the rule groups namespace. |
| `status` | [RuleGroupsNamespaceStatus](shapes-1.md#rulegroupsnamespacestatus) | yes |  | The current status of the rule groups namespace. |
| `data` | blob | yes |  | The rule groups file used in the namespace.<br>For details about the rule groups namespace structure, see [RuleGroupsNamespaceData](https://docs.aws.amazon.com/prometheus/latest/APIReference/yaml-RuleGroupsNamespaceData.html). |
| `createdAt` | timestamp | yes |  | The date and time that the rule groups namespace was created. |
| `modifiedAt` | timestamp | yes |  | The date and time that the rule groups namespace was most recently changed. |
| `tags` | map<string, string> | no | length ..50 | The list of tag keys and values that are associated with the rule groups namespace. |

### RuleGroupsNamespaceStatus

- Kind: structure
- The status information about a rule groups namespace.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `statusCode` | string | yes |  | The current status of the namespace. |
| `statusReason` | string | no |  | The reason for the failure, if any. |

### RuleGroupsNamespaceSummary

- Kind: structure
- The high-level information about a rule groups namespace. To retrieve more information, use `DescribeRuleGroupsNamespace`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes |  | The ARN of the rule groups namespace. |
| `name` | string | yes | length 1..128; pattern `[0-9A-Za-z][-.0-9A-Z_a-z]*` | The name of the rule groups namespace. |
| `status` | [RuleGroupsNamespaceStatus](shapes-1.md#rulegroupsnamespacestatus) | yes |  | A structure that displays the current status of the rule groups namespace. |
| `createdAt` | timestamp | yes |  | The date and time that the rule groups namespace was created. |
| `modifiedAt` | timestamp | yes |  | The date and time that the rule groups namespace was most recently changed. |
| `tags` | map<string, string> | no | length ..50 | The list of tag keys and values that are associated with the rule groups namespace. |

### ScrapeConfiguration

- Kind: union
- A scrape configuration for a scraper, base 64 encoded. For more information, see [Scraper configuration](https://docs.aws.amazon.com/prometheus/latest/userguide/AMP-collector-how-to.html#AMP-collector-configuration) in the Amazon Managed Service for Prometheus User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `configurationBlob` | blob | no |  | The base 64 encoded scrape configuration file. |

### ScraperComponent

- Kind: structure
- A component of a Amazon Managed Service for Prometheus scraper that can be configured for logging.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | string | yes |  | The type of the scraper component. |
| `config` | [ComponentConfig](shapes-1.md#componentconfig) | no |  | The configuration settings for the scraper component. |

### ScraperDescription

- Kind: structure
- The `ScraperDescription` structure contains the full details about one scraper in your account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `alias` | string | no | length 1..100; pattern `^[0-9A-Za-z][-.0-9A-Z_a-z]*$` | (Optional) A name associated with the scraper. |
| `scraperId` | string | yes | length 1..64; pattern `^[0-9A-Za-z][-.0-9A-Z_a-z]*$` | The ID of the scraper. For example, `s-example1-1234-abcd-5678-ef9012abcd34`. |
| `arn` | string | yes |  | The Amazon Resource Name (ARN) of the scraper. For example, `arn:aws:aps:<region>:123456798012:scraper/s-example1-1234-abcd-5678-ef9012abcd34`. |
| `roleArn` | string | yes | pattern `^arn:aws[-a-z]*:iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of the IAM role that provides permissions for the scraper to discover and collect metrics on your behalf.<br>For example, `arn:aws:iam::123456789012:role/service-role/AmazonGrafanaServiceRole-12example`. |
| `status` | [ScraperStatus](shapes-1.md#scraperstatus) | yes |  | A structure that contains the current status of the scraper. |
| `createdAt` | timestamp | yes |  | The date and time that the scraper was created. |
| `lastModifiedAt` | timestamp | yes |  | The date and time that the scraper was last modified. |
| `tags` | map<string, string> | no | length ..50 | (Optional) The list of tag keys and values associated with the scraper. |
| `statusReason` | string | no | length 1..256 | If there is a failure, the reason for the failure. |
| `scrapeConfiguration` | [ScrapeConfiguration](shapes-1.md#scrapeconfiguration) | yes |  | The configuration in use by the scraper. |
| `source` | [Source](shapes-1.md#source) | yes |  | The Amazon EKS cluster from which the scraper collects metrics. |
| `destination` | [Destination](shapes-1.md#destination) | yes |  | The destination where the scraper sends metrics. Valid destinations are Amazon Managed Service for Prometheus workspaces and CloudWatch datasets. |
| `roleConfiguration` | [RoleConfiguration](shapes-1.md#roleconfiguration) | no |  | This structure displays information about the IAM roles used for cross-account scraping configuration. |
| `exporters` | list<[ExporterConfiguration](shapes-1.md#exporterconfiguration)> | no | length ..1 | The exporter configurations for the scraper, if configured. The list contains at most one configuration, for either an Amazon OpenSearch Service domain or an Amazon MSK cluster. |

### ScraperLoggingConfigurationStatus

- Kind: structure
- The status of a scraper logging configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `statusCode` | string | yes |  | The status code of the scraper logging configuration. |
| `statusReason` | string | no |  | The reason for the current status of the scraper logging configuration. |

### ScraperLoggingDestination

- Kind: union
- The destination where scraper logs are sent.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cloudWatchLogs` | [CloudWatchLogDestination](shapes-1.md#cloudwatchlogdestination) | no |  | The CloudWatch Logs configuration for the scraper logging destination. |

### ScraperStatus

- Kind: structure
- The `ScraperStatus` structure contains status information about the scraper.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `statusCode` | string | yes |  | The current status of the scraper. |

### ScraperSummary

- Kind: structure
- The `ScraperSummary` structure contains a summary of the details about one scraper in your account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `alias` | string | no | length 1..100; pattern `^[0-9A-Za-z][-.0-9A-Z_a-z]*$` | (Optional) A name associated with the scraper. |
| `scraperId` | string | yes | length 1..64; pattern `^[0-9A-Za-z][-.0-9A-Z_a-z]*$` | The ID of the scraper. |
| `arn` | string | yes |  | The Amazon Resource Name (ARN) of the scraper. |
| `roleArn` | string | yes | pattern `^arn:aws[-a-z]*:iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of the IAM role that provides permissions for the scraper to discover and collect metrics on your behalf. |
| `status` | [ScraperStatus](shapes-1.md#scraperstatus) | yes |  | A structure that contains the current status of the scraper. |
| `createdAt` | timestamp | yes |  | The date and time that the scraper was created. |
| `lastModifiedAt` | timestamp | yes |  | The date and time that the scraper was last modified. |
| `tags` | map<string, string> | no | length ..50 | (Optional) The list of tag keys and values associated with the scraper. |
| `statusReason` | string | no | length 1..256 | If there is a failure, the reason for the failure. |
| `source` | [Source](shapes-1.md#source) | yes |  | The Amazon EKS cluster from which the scraper collects metrics. |
| `destination` | [Destination](shapes-1.md#destination) | yes |  | The destination where the scraper sends metrics. Valid destinations are Amazon Managed Service for Prometheus workspaces and CloudWatch datasets. |
| `roleConfiguration` | [RoleConfiguration](shapes-1.md#roleconfiguration) | no |  | This structure displays information about the IAM roles used for cross-account scraping configuration. |
| `exporters` | list<[ExporterConfiguration](shapes-1.md#exporterconfiguration)> | no | length ..1 | The exporter configurations for the scraper, if configured. The list contains at most one configuration, for either an Amazon OpenSearch Service domain or an Amazon MSK cluster. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- Completing the request would cause a service quota to be exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | Description of the error. |
| `resourceId` | string | yes |  | Identifier of the resource affected. |
| `resourceType` | string | yes |  | Type of the resource affected. |
| `serviceCode` | string | yes |  | Service quotas code for the originating service. |
| `quotaCode` | string | yes |  | Service quotas code of the originating quota. |

### Source

- Kind: union
- The source of collected metrics for a scraper.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eksConfiguration` | [EksConfiguration](shapes-1.md#eksconfiguration) | no |  | The Amazon EKS cluster from which a scraper collects metrics. |
| `vpcConfiguration` | [VpcConfiguration](shapes-1.md#vpcconfiguration) | no |  | The Amazon VPC configuration for the Prometheus collector when connecting to Amazon MSK clusters. This configuration enables secure, private network connectivity between the collector and your Amazon MSK cluster within your Amazon VPC. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied due to request throttling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | Description of the error. |
| `serviceCode` | string | no |  | Service quotas code for the originating service. |
| `quotaCode` | string | no |  | Service quotas code for the originating quota. |
| `retryAfterSeconds` | integer | no |  | Advice to clients on when the call can be safely retried. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The input fails to satisfy the constraints specified by an Amazon Web Services service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | Description of the error. |
| `reason` | string | yes |  | Reason the request failed validation. |
| `fieldList` | list<[ValidationExceptionField](shapes-1.md#validationexceptionfield)> | no |  | The field that caused the error, if applicable. |

### ValidationExceptionField

- Kind: structure
- Information about a field passed into a request that resulted in an exception.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The name of the field that caused an exception. |
| `message` | string | yes |  | A message describing why the field caused an exception. |

### VpcConfiguration

- Kind: structure
- The Amazon VPC configuration that specifies the network settings for a Prometheus collector to securely connect to Amazon MSK clusters. This configuration includes the security groups and subnets that control network access and placement for the collector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `securityGroupIds` | list<string> | yes | length 1..5 | The security group IDs that control network access for the Prometheus collector. These security groups must allow the collector to communicate with your Amazon MSK cluster on the required ports. |
| `subnetIds` | list<string> | yes | length 1..5 | The subnet IDs where the Prometheus collector will be deployed. The subnets must be in the same Amazon VPC as your Amazon MSK cluster and have network connectivity to the cluster. |

### WorkspaceConfigurationDescription

- Kind: structure
- This structure contains the description of the workspace configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [WorkspaceConfigurationStatus](shapes-1.md#workspaceconfigurationstatus) | yes |  | This structure displays the current status of the workspace configuration, and might also contain a reason for that status. |
| `limitsPerLabelSet` | list<[LimitsPerLabelSet](shapes-1.md#limitsperlabelset)> | no |  | This is an array of structures, where each structure displays one label sets for the workspace and the limits for that label set. |
| `retentionPeriodInDays` | integer | no | range 1.. | This field displays how many days that metrics are retained in the workspace. |
| `outOfOrderTimeWindowInSeconds` | integer | no | range 0.. | This field displays the out of order time window in seconds for accepting out of order samples. |
| `ruleQueryOffsetInSeconds` | integer | no | range 0.. | This field displays the duration in seconds that rule evaluation queries are offset into the past. |

### WorkspaceConfigurationStatus

- Kind: structure
- This structure displays the current status of the workspace configuration, and might also contain a reason for that status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `statusCode` | string | yes |  | The current status of the workspace configuration. |
| `statusReason` | string | no |  | The reason for the current status, if a reason is available. |

### WorkspaceDescription

- Kind: structure
- The full details about one Amazon Managed Service for Prometheus workspace in your account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `workspaceId` | string | yes | length 1..64; pattern `[0-9A-Za-z][-.0-9A-Z_a-z]*` | The unique ID for the workspace. For example, `ws-example1-1234-abcd-5678-ef90abcd1234`. |
| `alias` | string | no | length 1..100 | The alias that is assigned to this workspace to help identify it. It does not need to be unique. |
| `arn` | string | yes | pattern `^arn:aws[-a-z]*:aps:[-a-z0-9]+:[0-9]{12}:workspace/.+$` | The ARN of the workspace. For example, `arn:aws:aps:<region>:123456789012:workspace/ws-example1-1234-abcd-5678-ef90abcd1234`. |
| `status` | [WorkspaceStatus](shapes-1.md#workspacestatus) | yes |  | The current status of the workspace. |
| `prometheusEndpoint` | string | no | length 1..1024 | The Prometheus endpoint available for this workspace. For example, `https://aps-workspaces.<region>.amazonaws.com/workspaces/ws-example1-1234-abcd-5678-ef90abcd1234/api/v1/`. |
| `createdAt` | timestamp | yes |  | The date and time that the workspace was created. |
| `tags` | map<string, string> | no | length ..50 | The list of tag keys and values that are associated with the workspace. |
| `kmsKeyArn` | string | no | length 20..2048; pattern `^arn:aws[-a-z]*:kms:[-a-z0-9]+:[0-9]{12}:key/[-a-f0-9]+$` | (optional) If the workspace was created with a customer managed KMS key, the ARN for the key used. |

### WorkspaceStatus

- Kind: structure
- The status of the workspace.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `statusCode` | string | yes |  | The current status of the workspace. |

### WorkspaceSummary

- Kind: structure
- The information about one Amazon Managed Service for Prometheus workspace in your account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `workspaceId` | string | yes | length 1..64; pattern `[0-9A-Za-z][-.0-9A-Z_a-z]*` | The unique ID for the workspace. |
| `alias` | string | no | length 1..100 | The alias that is assigned to this workspace to help identify it. It does not need to be unique. |
| `arn` | string | yes | pattern `^arn:aws[-a-z]*:aps:[-a-z0-9]+:[0-9]{12}:workspace/.+$` | The ARN of the workspace. |
| `status` | [WorkspaceStatus](shapes-1.md#workspacestatus) | yes |  | The current status of the workspace. |
| `createdAt` | timestamp | yes |  | The date and time that the workspace was created. |
| `tags` | map<string, string> | no | length ..50 | The list of tag keys and values that are associated with the workspace. |
| `kmsKeyArn` | string | no | length 20..2048; pattern `^arn:aws[-a-z]*:kms:[-a-z0-9]+:[0-9]{12}:key/[-a-f0-9]+$` | (optional) If the workspace was created with a customer managed KMS key, the ARN for the key used. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/amp/service/2020-08-01/amp-2020-08-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
