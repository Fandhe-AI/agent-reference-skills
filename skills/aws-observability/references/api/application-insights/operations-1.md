---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/application-insights/service/2018-11-25/application-insights-2018-11-25.json
---

# Amazon CloudWatch Application Insights operations (application-insights)

## Signature / Usage

Operations of `application-insights` (sdkId `Application Insights`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AddWorkload`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: EC2WindowsBarleyService.AddWorkload
```

## Options / Props

### `AddWorkload`

- Adds a workload to a component. Each component can have at most five workloads.
- HTTP: `POST /` with `X-Amz-Target: EC2WindowsBarleyService.AddWorkload`
- CLI: `aws application-insights add-workload`
- boto3: `add_workload` (client `application-insights`)
- IAM actions: `applicationinsights:AddWorkload`

Request (`AddWorkloadRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceGroupName` | string | yes | length 1..256; pattern `^[a-zA-Z0-9\.\-_]*$` | The name of the resource group. |
| `ComponentName` | string | yes | length 1..1011; pattern `^(?:^[\d\w\-_\.+]*$)\|(?:^arn:aws(-\w+)*:[\w\d-]+:([\w\d-]*)?:[\w\d_-]*([:/].+)*$)$` | The name of the component. |
| `WorkloadConfiguration` | [WorkloadConfiguration](shapes-1.md#workloadconfiguration) | yes |  | The configuration settings of the workload. The value is the escaped JSON of the configuration. |

Response (`AddWorkloadResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `WorkloadId` | string | length 38..38; pattern `^w-[0-9a-fA-F]{8}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{12}$` | The ID of the workload. |
| `WorkloadConfiguration` | [WorkloadConfiguration](shapes-1.md#workloadconfiguration) |  | The configuration settings of the workload. The value is the escaped JSON of the configuration. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateApplication`

- Adds an application that is created from a resource group.
- HTTP: `POST /` with `X-Amz-Target: EC2WindowsBarleyService.CreateApplication`
- CLI: `aws application-insights create-application`
- boto3: `create_application` (client `application-insights`)
- IAM actions: `applicationinsights:CreateApplication`, `applicationinsights:TagResource`

Request (`CreateApplicationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceGroupName` | string | no | length 1..256; pattern `^[a-zA-Z0-9\.\-_]*$` | The name of the resource group. |
| `OpsCenterEnabled` | boolean | no |  | When set to `true`, creates opsItems for any problems detected on an application. |
| `CWEMonitorEnabled` | boolean | no |  | Indicates whether Application Insights can listen to CloudWatch events for the application resources, such as `instance terminated`, `failed deployment`, and others. |
| `OpsItemSNSTopicArn` | string | no | length 20..300; pattern `^arn:aws(-\w+)*:[\w\d-]+:([\w\d-]*)?:[\w\d_-]*([:/].+)*$` | The SNS topic provided to Application Insights that is associated to the created opsItem. Allows you to receive notifications for updates to the opsItem. |
| `SNSNotificationArn` | string | no | length 20..300; pattern `^arn:aws(-\w+)*:[\w\d-]+:([\w\d-]*)?:[\w\d_-]*([:/].+)*$` | The SNS notification topic ARN. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | List of tags to add to the application. tag key (`Key`) and an associated tag value (`Value`). The maximum length of a tag key is 128 characters. The maximum length of a tag value is 256 characters. |
| `AutoConfigEnabled` | boolean | no |  | Indicates whether Application Insights automatically configures unmonitored resources in the resource group. |
| `AutoCreate` | boolean | no |  | Configures all of the resources in the resource group by applying the recommended configurations. |
| `GroupingType` | [GroupingType](shapes-1.md#groupingtype) | no |  | Application Insights can create applications based on a resource group or on an account. To create an account-based application using all of the resources in the account, set this parameter to `ACCOUNT_BASED`. |
| `AttachMissingPermission` | boolean | no |  | If set to true, the managed policies for SSM and CW will be attached to the instance roles if they are missing. |

Response (`CreateApplicationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ApplicationInfo` | [ApplicationInfo](shapes-1.md#applicationinfo) |  | Information about the application. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TagsAlreadyExistException`](shapes-1.md#tagsalreadyexistexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateComponent`

- Creates a custom component by grouping similar standalone instances to monitor.
- HTTP: `POST /` with `X-Amz-Target: EC2WindowsBarleyService.CreateComponent`
- CLI: `aws application-insights create-component`
- boto3: `create_component` (client `application-insights`)
- IAM actions: `applicationinsights:CreateComponent`

Request (`CreateComponentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceGroupName` | string | yes | length 1..256; pattern `^[a-zA-Z0-9\.\-_]*$` | The name of the resource group. |
| `ComponentName` | string | yes | length 1..128; pattern `^[\d\w\-_\.+]*$` | The name of the component. |
| `ResourceList` | list<string> | yes |  | The list of resource ARNs that belong to the component. |

Response (`CreateComponentResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateLogPattern`

- Adds an log pattern to a `LogPatternSet`.
- HTTP: `POST /` with `X-Amz-Target: EC2WindowsBarleyService.CreateLogPattern`
- CLI: `aws application-insights create-log-pattern`
- boto3: `create_log_pattern` (client `application-insights`)
- IAM actions: `applicationinsights:CreateLogPattern`

Request (`CreateLogPatternRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceGroupName` | string | yes | length 1..256; pattern `^[a-zA-Z0-9\.\-_]*$` | The name of the resource group. |
| `PatternSetName` | string | yes | length 1..30; pattern `^[a-zA-Z0-9\.\-_]*$` | The name of the log pattern set. |
| `PatternName` | string | yes | length 1..50; pattern `^[a-zA-Z0-9\.\-_]*$` | The name of the log pattern. |
| `Pattern` | string | yes | length 1..50; pattern `^[\S\s]+$` | The log pattern. The pattern must be DFA compatible. Patterns that utilize forward lookahead or backreference constructions are not supported. |
| `Rank` | integer | yes | model default `0` | Rank of the log pattern. Must be a value between `1` and `1,000,000`. The patterns are sorted by rank, so we recommend that you set your highest priority patterns with the lowest rank. A pattern of rank `1` will be the first to get matched to a log line. A pattern of rank `1,000,000` will be last to get matched. When you configure custom log patterns from the console, a `Low` severity pattern translates to a `750,000` rank. A `Medium` severity pattern translates to a `500,000` rank. And a `High` severity pattern translates to a `250,000` rank. Rank values less than `1` or greater than `1,000,000` are reserved for Amazon Web Services provided patterns. |

Response (`CreateLogPatternResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LogPattern` | [LogPattern](shapes-1.md#logpattern) |  | The successfully created log pattern. |
| `ResourceGroupName` | string | length 1..256; pattern `^[a-zA-Z0-9\.\-_]*$` | The name of the resource group. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteApplication`

- Removes the specified application from monitoring. Does not delete the application.
- HTTP: `POST /` with `X-Amz-Target: EC2WindowsBarleyService.DeleteApplication`
- CLI: `aws application-insights delete-application`
- boto3: `delete_application` (client `application-insights`)
- IAM actions: `applicationinsights:DeleteApplication`

Request (`DeleteApplicationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceGroupName` | string | yes | length 1..256; pattern `^[a-zA-Z0-9\.\-_]*$` | The name of the resource group. |

Response (`DeleteApplicationResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteComponent`

- Ungroups a custom component. When you ungroup custom components, all applicable monitors that are set up for the component are removed and the instances revert to their standalone status.
- HTTP: `POST /` with `X-Amz-Target: EC2WindowsBarleyService.DeleteComponent`
- CLI: `aws application-insights delete-component`
- boto3: `delete_component` (client `application-insights`)
- IAM actions: `applicationinsights:DeleteComponent`

Request (`DeleteComponentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceGroupName` | string | yes | length 1..256; pattern `^[a-zA-Z0-9\.\-_]*$` | The name of the resource group. |
| `ComponentName` | string | yes | length 1..128; pattern `^[\d\w\-_\.+]*$` | The name of the component. |

Response (`DeleteComponentResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteLogPattern`

- Removes the specified log pattern from a `LogPatternSet`.
- HTTP: `POST /` with `X-Amz-Target: EC2WindowsBarleyService.DeleteLogPattern`
- CLI: `aws application-insights delete-log-pattern`
- boto3: `delete_log_pattern` (client `application-insights`)
- IAM actions: `applicationinsights:DeleteLogPattern`

Request (`DeleteLogPatternRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceGroupName` | string | yes | length 1..256; pattern `^[a-zA-Z0-9\.\-_]*$` | The name of the resource group. |
| `PatternSetName` | string | yes | length 1..30; pattern `^[a-zA-Z0-9\.\-_]*$` | The name of the log pattern set. |
| `PatternName` | string | yes | length 1..50; pattern `^[a-zA-Z0-9\.\-_]*$` | The name of the log pattern. |

Response (`DeleteLogPatternResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeApplication`

- Describes the application.
- HTTP: `POST /` with `X-Amz-Target: EC2WindowsBarleyService.DescribeApplication`
- CLI: `aws application-insights describe-application`
- boto3: `describe_application` (client `application-insights`)
- IAM actions: `applicationinsights:DescribeApplication`

Request (`DescribeApplicationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceGroupName` | string | yes | length 1..256; pattern `^[a-zA-Z0-9\.\-_]*$` | The name of the resource group. |
| `AccountId` | string | no | length 12..12; pattern `^\d{12}$` | The Amazon Web Services account ID for the resource group owner. |

Response (`DescribeApplicationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ApplicationInfo` | [ApplicationInfo](shapes-1.md#applicationinfo) |  | Information about the application. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeComponent`

- Describes a component and lists the resources that are grouped together in a component.
- HTTP: `POST /` with `X-Amz-Target: EC2WindowsBarleyService.DescribeComponent`
- CLI: `aws application-insights describe-component`
- boto3: `describe_component` (client `application-insights`)
- IAM actions: `applicationinsights:DescribeComponent`

Request (`DescribeComponentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceGroupName` | string | yes | length 1..256; pattern `^[a-zA-Z0-9\.\-_]*$` | The name of the resource group. |
| `ComponentName` | string | yes | length 1..1011; pattern `^(?:^[\d\w\-_\.+]*$)\|(?:^arn:aws(-\w+)*:[\w\d-]+:([\w\d-]*)?:[\w\d_-]*([:/].+)*$)$` | The name of the component. |
| `AccountId` | string | no | length 12..12; pattern `^\d{12}$` | The Amazon Web Services account ID for the resource group owner. |

Response (`DescribeComponentResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ApplicationComponent` | [ApplicationComponent](shapes-1.md#applicationcomponent) |  |  |
| `ResourceList` | list<string> |  | The list of resource ARNs that belong to the component. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeComponentConfiguration`

- Describes the monitoring configuration of the component.
- HTTP: `POST /` with `X-Amz-Target: EC2WindowsBarleyService.DescribeComponentConfiguration`
- CLI: `aws application-insights describe-component-configuration`
- boto3: `describe_component_configuration` (client `application-insights`)
- IAM actions: `applicationinsights:DescribeComponentConfiguration`

Request (`DescribeComponentConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceGroupName` | string | yes | length 1..256; pattern `^[a-zA-Z0-9\.\-_]*$` | The name of the resource group. |
| `ComponentName` | string | yes | length 1..1011; pattern `^(?:^[\d\w\-_\.+]*$)\|(?:^arn:aws(-\w+)*:[\w\d-]+:([\w\d-]*)?:[\w\d_-]*([:/].+)*$)$` | The name of the component. |
| `AccountId` | string | no | length 12..12; pattern `^\d{12}$` | The Amazon Web Services account ID for the resource group owner. |

Response (`DescribeComponentConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Monitor` | boolean |  | Indicates whether the application component is monitored. |
| `Tier` | [Tier](shapes-1.md#tier) | length 1..50 | The tier of the application component. Supported tiers include `DOT_NET_CORE`, `DOT_NET_WORKER`, `DOT_NET_WEB`, `SQL_SERVER`, and `DEFAULT` |
| `ComponentConfiguration` | string | length 1..10000; pattern `^[\S\s]+$` | The configuration settings of the component. The value is the escaped JSON of the configuration. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeComponentConfigurationRecommendation`

- Describes the recommended monitoring configuration of the component.
- HTTP: `POST /` with `X-Amz-Target: EC2WindowsBarleyService.DescribeComponentConfigurationRecommendation`
- CLI: `aws application-insights describe-component-configuration-recommendation`
- boto3: `describe_component_configuration_recommendation` (client `application-insights`)
- IAM actions: `applicationinsights:DescribeComponentConfigurationRecommendation`

Request (`DescribeComponentConfigurationRecommendationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceGroupName` | string | yes | length 1..256; pattern `^[a-zA-Z0-9\.\-_]*$` | The name of the resource group. |
| `ComponentName` | string | yes | length 1..1011; pattern `^(?:^[\d\w\-_\.+]*$)\|(?:^arn:aws(-\w+)*:[\w\d-]+:([\w\d-]*)?:[\w\d_-]*([:/].+)*$)$` | The name of the component. |
| `Tier` | [Tier](shapes-1.md#tier) | yes | length 1..50 | The tier of the application component. |
| `WorkloadName` | string | no | length 1..12; pattern `^[a-zA-Z0-9\.\-_]*$` | The name of the workload. The name of the workload is required when the tier of the application component is `SAP_ASE_SINGLE_NODE` or `SAP_ASE_HIGH_AVAILABILITY`. |
| `RecommendationType` | [RecommendationType](shapes-1.md#recommendationtype) | no |  | The recommended configuration type. |

Response (`DescribeComponentConfigurationRecommendationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ComponentConfiguration` | string | length 1..10000; pattern `^[\S\s]+$` | The recommended configuration settings of the component. The value is the escaped JSON of the configuration. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeLogPattern`

- Describe a specific log pattern from a `LogPatternSet`.
- HTTP: `POST /` with `X-Amz-Target: EC2WindowsBarleyService.DescribeLogPattern`
- CLI: `aws application-insights describe-log-pattern`
- boto3: `describe_log_pattern` (client `application-insights`)
- IAM actions: `applicationinsights:DescribeLogPattern`

Request (`DescribeLogPatternRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceGroupName` | string | yes | length 1..256; pattern `^[a-zA-Z0-9\.\-_]*$` | The name of the resource group. |
| `PatternSetName` | string | yes | length 1..30; pattern `^[a-zA-Z0-9\.\-_]*$` | The name of the log pattern set. |
| `PatternName` | string | yes | length 1..50; pattern `^[a-zA-Z0-9\.\-_]*$` | The name of the log pattern. |
| `AccountId` | string | no | length 12..12; pattern `^\d{12}$` | The Amazon Web Services account ID for the resource group owner. |

Response (`DescribeLogPatternResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourceGroupName` | string | length 1..256; pattern `^[a-zA-Z0-9\.\-_]*$` | The name of the resource group. |
| `AccountId` | string | length 12..12; pattern `^\d{12}$` | The Amazon Web Services account ID for the resource group owner. |
| `LogPattern` | [LogPattern](shapes-1.md#logpattern) |  | The successfully created log pattern. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeObservation`

- Describes an anomaly or error with the application.
- HTTP: `POST /` with `X-Amz-Target: EC2WindowsBarleyService.DescribeObservation`
- CLI: `aws application-insights describe-observation`
- boto3: `describe_observation` (client `application-insights`)
- IAM actions: `applicationinsights:DescribeObservation`

Request (`DescribeObservationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ObservationId` | string | yes | length 38..38; pattern `^o-[0-9a-fA-F]{8}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{12}$` | The ID of the observation. |
| `AccountId` | string | no | length 12..12; pattern `^\d{12}$` | The Amazon Web Services account ID for the resource group owner. |

Response (`DescribeObservationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Observation` | [Observation](shapes-1.md#observation) |  | Information about the observation. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeProblem`

- Describes an application problem.
- HTTP: `POST /` with `X-Amz-Target: EC2WindowsBarleyService.DescribeProblem`
- CLI: `aws application-insights describe-problem`
- boto3: `describe_problem` (client `application-insights`)
- IAM actions: `applicationinsights:DescribeProblem`

Request (`DescribeProblemRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProblemId` | string | yes | length 38..38; pattern `^p-[0-9a-fA-F]{8}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{12}$` | The ID of the problem. |
| `AccountId` | string | no | length 12..12; pattern `^\d{12}$` | The Amazon Web Services account ID for the owner of the resource group affected by the problem. |

Response (`DescribeProblemResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Problem` | [Problem](shapes-1.md#problem) |  | Information about the problem. |
| `SNSNotificationArn` | string | length 20..300; pattern `^arn:aws(-\w+)*:[\w\d-]+:([\w\d-]*)?:[\w\d_-]*([:/].+)*$` | The SNS notification topic ARN of the problem. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeProblemObservations`

- Describes the anomalies or errors associated with the problem.
- HTTP: `POST /` with `X-Amz-Target: EC2WindowsBarleyService.DescribeProblemObservations`
- CLI: `aws application-insights describe-problem-observations`
- boto3: `describe_problem_observations` (client `application-insights`)
- IAM actions: `applicationinsights:DescribeProblemObservations`

Request (`DescribeProblemObservationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProblemId` | string | yes | length 38..38; pattern `^p-[0-9a-fA-F]{8}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{12}$` | The ID of the problem. |
| `AccountId` | string | no | length 12..12; pattern `^\d{12}$` | The Amazon Web Services account ID for the resource group owner. |

Response (`DescribeProblemObservationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RelatedObservations` | [RelatedObservations](shapes-1.md#relatedobservations) |  | Observations related to the problem. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeWorkload`

- Describes a workload and its configuration.
- HTTP: `POST /` with `X-Amz-Target: EC2WindowsBarleyService.DescribeWorkload`
- CLI: `aws application-insights describe-workload`
- boto3: `describe_workload` (client `application-insights`)
- IAM actions: `applicationinsights:DescribeWorkload`

Request (`DescribeWorkloadRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceGroupName` | string | yes | length 1..256; pattern `^[a-zA-Z0-9\.\-_]*$` | The name of the resource group. |
| `ComponentName` | string | yes | length 1..1011; pattern `^(?:^[\d\w\-_\.+]*$)\|(?:^arn:aws(-\w+)*:[\w\d-]+:([\w\d-]*)?:[\w\d_-]*([:/].+)*$)$` | The name of the component. |
| `WorkloadId` | string | yes | length 38..38; pattern `^w-[0-9a-fA-F]{8}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{12}$` | The ID of the workload. |
| `AccountId` | string | no | length 12..12; pattern `^\d{12}$` | The Amazon Web Services account ID for the workload owner. |

Response (`DescribeWorkloadResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `WorkloadId` | string | length 38..38; pattern `^w-[0-9a-fA-F]{8}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{12}$` | The ID of the workload. |
| `WorkloadRemarks` | string |  | If logging is supported for the resource type, shows whether the component has configured logs to be monitored. |
| `WorkloadConfiguration` | [WorkloadConfiguration](shapes-1.md#workloadconfiguration) |  | The configuration settings of the workload. The value is the escaped JSON of the configuration. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListApplications`

- Lists the IDs of the applications that you are monitoring.
- HTTP: `POST /` with `X-Amz-Target: EC2WindowsBarleyService.ListApplications`
- CLI: `aws application-insights list-applications`
- boto3: `list_applications` (client `application-insights`)
- IAM actions: `applicationinsights:ListApplications`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListApplicationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..40 | The maximum number of results to return in a single call. To retrieve the remaining results, make another call with the returned `NextToken` value. |
| `NextToken` | string | no | length 1..1024; pattern `^.+$` | The token to request the next page of results. |
| `AccountId` | string | no | length 12..12; pattern `^\d{12}$` | The Amazon Web Services account ID for the resource group owner. |

Response (`ListApplicationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ApplicationInfoList` | list<[ApplicationInfo](shapes-1.md#applicationinfo)> |  | The list of applications. |
| `NextToken` | string | length 1..1024; pattern `^.+$` | The token used to retrieve the next page of results. This value is `null` when there are no more results to return. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListComponents`

- Lists the auto-grouped, standalone, and custom components of the application.
- HTTP: `POST /` with `X-Amz-Target: EC2WindowsBarleyService.ListComponents`
- CLI: `aws application-insights list-components`
- boto3: `list_components` (client `application-insights`)
- IAM actions: `applicationinsights:ListComponents`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListComponentsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceGroupName` | string | yes | length 1..256; pattern `^[a-zA-Z0-9\.\-_]*$` | The name of the resource group. |
| `MaxResults` | integer | no | range 1..40 | The maximum number of results to return in a single call. To retrieve the remaining results, make another call with the returned `NextToken` value. |
| `NextToken` | string | no | length 1..1024; pattern `^.+$` | The token to request the next page of results. |
| `AccountId` | string | no | length 12..12; pattern `^\d{12}$` | The Amazon Web Services account ID for the resource group owner. |

Response (`ListComponentsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ApplicationComponentList` | list<[ApplicationComponent](shapes-1.md#applicationcomponent)> |  | The list of application components. |
| `NextToken` | string | length 1..1024; pattern `^.+$` | The token to request the next page of results. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListConfigurationHistory`

- Lists the INFO, WARN, and ERROR events for periodic configuration updates performed by Application Insights. Examples of events represented are:<br>- INFO: creating a new alarm or updating an alarm threshold.<br>- WARN: alarm not created due to insufficient data points used to predict thresholds.<br>- ERROR: alarm not created due to permission errors or exceeding quotas.
- HTTP: `POST /` with `X-Amz-Target: EC2WindowsBarleyService.ListConfigurationHistory`
- CLI: `aws application-insights list-configuration-history`
- boto3: `list_configuration_history` (client `application-insights`)
- IAM actions: `applicationinsights:ListConfigurationHistory`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListConfigurationHistoryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceGroupName` | string | no | length 1..256; pattern `^[a-zA-Z0-9\.\-_]*$` | Resource group to which the application belongs. |
| `StartTime` | timestamp | no |  | The start time of the event. |
| `EndTime` | timestamp | no |  | The end time of the event. |
| `EventStatus` | [ConfigurationEventStatus](shapes-1.md#configurationeventstatus) | no |  | The status of the configuration update event. Possible values include INFO, WARN, and ERROR. |
| `MaxResults` | integer | no | range 1..40 | The maximum number of results returned by `ListConfigurationHistory` in paginated output. When this parameter is used, `ListConfigurationHistory` returns only `MaxResults` in a single page along with a `NextToken` response element. The remaining results of the initial request can be seen by sending another `ListConfigurationHistory` request with the returned `NextToken` value. If this parameter is not used, then `ListConfigurationHistory` returns all results. |
| `NextToken` | string | no | length 1..1024; pattern `^.+$` | The `NextToken` value returned from a previous paginated `ListConfigurationHistory` request where `MaxResults` was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the `NextToken` value. This value is `null` when there are no more results to return. |
| `AccountId` | string | no | length 12..12; pattern `^\d{12}$` | The Amazon Web Services account ID for the resource group owner. |

Response (`ListConfigurationHistoryResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EventList` | list<[ConfigurationEvent](shapes-1.md#configurationevent)> |  | The list of configuration events and their corresponding details. |
| `NextToken` | string | length 1..1024; pattern `^.+$` | The `NextToken` value to include in a future `ListConfigurationHistory` request. When the results of a `ListConfigurationHistory` request exceed `MaxResults`, this value can be used to retrieve the next page of results. This value is `null` when there are no more results to return. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListLogPatternSets`

- Lists the log pattern sets in the specific application.
- HTTP: `POST /` with `X-Amz-Target: EC2WindowsBarleyService.ListLogPatternSets`
- CLI: `aws application-insights list-log-pattern-sets`
- boto3: `list_log_pattern_sets` (client `application-insights`)
- IAM actions: `applicationinsights:ListLogPatternSets`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListLogPatternSetsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceGroupName` | string | yes | length 1..256; pattern `^[a-zA-Z0-9\.\-_]*$` | The name of the resource group. |
| `MaxResults` | integer | no | range 1..40 | The maximum number of results to return in a single call. To retrieve the remaining results, make another call with the returned `NextToken` value. |
| `NextToken` | string | no | length 1..1024; pattern `^.+$` | The token to request the next page of results. |
| `AccountId` | string | no | length 12..12; pattern `^\d{12}$` | The Amazon Web Services account ID for the resource group owner. |

Response (`ListLogPatternSetsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourceGroupName` | string | length 1..256; pattern `^[a-zA-Z0-9\.\-_]*$` | The name of the resource group. |
| `AccountId` | string | length 12..12; pattern `^\d{12}$` | The Amazon Web Services account ID for the resource group owner. |
| `LogPatternSets` | list<string> |  | The list of log pattern sets. |
| `NextToken` | string | length 1..1024; pattern `^.+$` | The token used to retrieve the next page of results. This value is `null` when there are no more results to return. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListLogPatterns`

- Lists the log patterns in the specific log `LogPatternSet`.
- HTTP: `POST /` with `X-Amz-Target: EC2WindowsBarleyService.ListLogPatterns`
- CLI: `aws application-insights list-log-patterns`
- boto3: `list_log_patterns` (client `application-insights`)
- IAM actions: `applicationinsights:ListLogPatterns`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListLogPatternsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceGroupName` | string | yes | length 1..256; pattern `^[a-zA-Z0-9\.\-_]*$` | The name of the resource group. |
| `PatternSetName` | string | no | length 1..30; pattern `^[a-zA-Z0-9\.\-_]*$` | The name of the log pattern set. |
| `MaxResults` | integer | no | range 1..40 | The maximum number of results to return in a single call. To retrieve the remaining results, make another call with the returned `NextToken` value. |
| `NextToken` | string | no | length 1..1024; pattern `^.+$` | The token to request the next page of results. |
| `AccountId` | string | no | length 12..12; pattern `^\d{12}$` | The Amazon Web Services account ID for the resource group owner. |

Response (`ListLogPatternsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourceGroupName` | string | length 1..256; pattern `^[a-zA-Z0-9\.\-_]*$` | The name of the resource group. |
| `AccountId` | string | length 12..12; pattern `^\d{12}$` | The Amazon Web Services account ID for the resource group owner. |
| `LogPatterns` | list<[LogPattern](shapes-1.md#logpattern)> |  | The list of log patterns. |
| `NextToken` | string | length 1..1024; pattern `^.+$` | The token used to retrieve the next page of results. This value is `null` when there are no more results to return. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListProblems`

- Lists the problems with your application.
- HTTP: `POST /` with `X-Amz-Target: EC2WindowsBarleyService.ListProblems`
- CLI: `aws application-insights list-problems`
- boto3: `list_problems` (client `application-insights`)
- IAM actions: `applicationinsights:ListProblems`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListProblemsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | no | length 12..12; pattern `^\d{12}$` | The Amazon Web Services account ID for the resource group owner. |
| `ResourceGroupName` | string | no | length 1..256; pattern `^[a-zA-Z0-9\.\-_]*$` | The name of the resource group. |
| `StartTime` | timestamp | no |  | The time when the problem was detected, in epoch seconds. If you don't specify a time frame for the request, problems within the past seven days are returned. |
| `EndTime` | timestamp | no |  | The time when the problem ended, in epoch seconds. If not specified, problems within the past seven days are returned. |
| `MaxResults` | integer | no | range 1..40 | The maximum number of results to return in a single call. To retrieve the remaining results, make another call with the returned `NextToken` value. |
| `NextToken` | string | no | length 1..1024; pattern `^.+$` | The token to request the next page of results. |
| `ComponentName` | string | no | length 1..1011; pattern `^(?:^[\d\w\-_\.+]*$)\|(?:^arn:aws(-\w+)*:[\w\d-]+:([\w\d-]*)?:[\w\d_-]*([:/].+)*$)$` | The name of the component. |
| `Visibility` | [Visibility](shapes-1.md#visibility) | no |  | Specifies whether or not you can view the problem. If not specified, visible and ignored problems are returned. |

Response (`ListProblemsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ProblemList` | list<[Problem](shapes-1.md#problem)> |  | The list of problems. |
| `NextToken` | string | length 1..1024; pattern `^.+$` | The token used to retrieve the next page of results. This value is `null` when there are no more results to return. |
| `ResourceGroupName` | string | length 1..256; pattern `^[a-zA-Z0-9\.\-_]*$` | The name of the resource group. |
| `AccountId` | string | length 12..12; pattern `^\d{12}$` | The Amazon Web Services account ID for the resource group owner. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- Retrieve a list of the tags (keys and values) that are associated with a specified application. A tag is a label that you optionally define and associate with an application. Each tag consists of a required tag key and an optional associated tag value. A tag key is a general label that acts as a category for more specific tag values. A tag value acts as a descriptor within a tag key.
- HTTP: `POST /` with `X-Amz-Target: EC2WindowsBarleyService.ListTagsForResource`
- CLI: `aws application-insights list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `application-insights`)
- IAM actions: `applicationinsights:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..1011; pattern `^arn:aws(-\w+)*:[\w\d-]+:([\w\d-]*)?:[\w\d_-]*([:/].+)*$` | The Amazon Resource Name (ARN) of the application that you want to retrieve tag information for. |

Response (`ListTagsForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tags` | list<[Tag](shapes-1.md#tag)> | length 0..200 | An array that lists all the tags that are associated with the application. Each tag consists of a required tag key (`Key`) and an associated tag value (`Value`). |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListWorkloads`

- Lists the workloads that are configured on a given component.
- HTTP: `POST /` with `X-Amz-Target: EC2WindowsBarleyService.ListWorkloads`
- CLI: `aws application-insights list-workloads`
- boto3: `list_workloads` (client `application-insights`)
- IAM actions: `applicationinsights:ListWorkloads`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListWorkloadsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceGroupName` | string | yes | length 1..256; pattern `^[a-zA-Z0-9\.\-_]*$` | The name of the resource group. |
| `ComponentName` | string | yes | length 1..1011; pattern `^(?:^[\d\w\-_\.+]*$)\|(?:^arn:aws(-\w+)*:[\w\d-]+:([\w\d-]*)?:[\w\d_-]*([:/].+)*$)$` | The name of the component. |
| `MaxResults` | integer | no | range 1..40 | The maximum number of results to return in a single call. To retrieve the remaining results, make another call with the returned `NextToken` value. |
| `NextToken` | string | no | length 1..1024; pattern `^.+$` | The token to request the next page of results. |
| `AccountId` | string | no | length 12..12; pattern `^\d{12}$` | The Amazon Web Services account ID of the owner of the workload. |

Response (`ListWorkloadsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `WorkloadList` | list<[Workload](shapes-1.md#workload)> |  | The list of workloads. |
| `NextToken` | string | length 1..1024; pattern `^.+$` | The token to request the next page of results. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `RemoveWorkload`

- Remove workload from a component.
- HTTP: `POST /` with `X-Amz-Target: EC2WindowsBarleyService.RemoveWorkload`
- CLI: `aws application-insights remove-workload`
- boto3: `remove_workload` (client `application-insights`)
- IAM actions: `applicationinsights:RemoveWorkload`

Request (`RemoveWorkloadRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceGroupName` | string | yes | length 1..256; pattern `^[a-zA-Z0-9\.\-_]*$` | The name of the resource group. |
| `ComponentName` | string | yes | length 1..1011; pattern `^(?:^[\d\w\-_\.+]*$)\|(?:^arn:aws(-\w+)*:[\w\d-]+:([\w\d-]*)?:[\w\d_-]*([:/].+)*$)$` | The name of the component. |
| `WorkloadId` | string | yes | length 38..38; pattern `^w-[0-9a-fA-F]{8}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{12}$` | The ID of the workload. |

Response (`RemoveWorkloadResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Add one or more tags (keys and values) to a specified application. A tag is a label that you optionally define and associate with an application. Tags can help you categorize and manage application in different ways, such as by purpose, owner, environment, or other criteria.<br>Each tag consists of a required tag key and an associated tag value, both of which you define. A tag key is a general label that acts as a category for more specific tag values. A tag value acts as a descriptor within a tag key.
- HTTP: `POST /` with `X-Amz-Target: EC2WindowsBarleyService.TagResource`
- CLI: `aws application-insights tag-resource`
- boto3: `tag_resource` (client `application-insights`)
- IAM actions: `applicationinsights:TagResource`

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..1011; pattern `^arn:aws(-\w+)*:[\w\d-]+:([\w\d-]*)?:[\w\d_-]*([:/].+)*$` | The Amazon Resource Name (ARN) of the application that you want to add one or more tags to. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | yes | length 0..200 | A list of tags that to add to the application. A tag consists of a required tag key (`Key`) and an associated tag value (`Value`). The maximum length of a tag key is 128 characters. The maximum length of a tag value is 256 characters. |

Response (`TagResourceResponse`):

(no members)

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyTagsException`](shapes-1.md#toomanytagsexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Remove one or more tags (keys and values) from a specified application.
- HTTP: `POST /` with `X-Amz-Target: EC2WindowsBarleyService.UntagResource`
- CLI: `aws application-insights untag-resource`
- boto3: `untag_resource` (client `application-insights`)
- IAM actions: `applicationinsights:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..1011; pattern `^arn:aws(-\w+)*:[\w\d-]+:([\w\d-]*)?:[\w\d_-]*([:/].+)*$` | The Amazon Resource Name (ARN) of the application that you want to remove one or more tags from. |
| `TagKeys` | list<string> | yes | length 0..200 | The tags (tag keys) that you want to remove from the resource. When you specify a tag key, the action removes both that key and its associated tag value.<br>To remove more than one tag from the application, append the `TagKeys` parameter and argument for each additional tag to remove, separated by an ampersand. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateApplication`

- Updates the application.
- HTTP: `POST /` with `X-Amz-Target: EC2WindowsBarleyService.UpdateApplication`
- CLI: `aws application-insights update-application`
- boto3: `update_application` (client `application-insights`)
- IAM actions: `applicationinsights:UpdateApplication`

Request (`UpdateApplicationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceGroupName` | string | yes | length 1..256; pattern `^[a-zA-Z0-9\.\-_]*$` | The name of the resource group. |
| `OpsCenterEnabled` | boolean | no |  | When set to `true`, creates opsItems for any problems detected on an application. |
| `CWEMonitorEnabled` | boolean | no |  | Indicates whether Application Insights can listen to CloudWatch events for the application resources, such as `instance terminated`, `failed deployment`, and others. |
| `OpsItemSNSTopicArn` | string | no | length 20..300; pattern `^arn:aws(-\w+)*:[\w\d-]+:([\w\d-]*)?:[\w\d_-]*([:/].+)*$` | The SNS topic provided to Application Insights that is associated to the created opsItem. Allows you to receive notifications for updates to the opsItem. |
| `SNSNotificationArn` | string | no | length 20..300; pattern `^arn:aws(-\w+)*:[\w\d-]+:([\w\d-]*)?:[\w\d_-]*([:/].+)*$` | The SNS topic ARN. Allows you to receive SNS notifications for updates and issues with an application. |
| `RemoveSNSTopic` | boolean | no |  | Disassociates the SNS topic from the opsItem created for detected problems. |
| `AutoConfigEnabled` | boolean | no |  | Turns auto-configuration on or off. |
| `AttachMissingPermission` | boolean | no |  | If set to true, the managed policies for SSM and CW will be attached to the instance roles if they are missing. |

Response (`UpdateApplicationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ApplicationInfo` | [ApplicationInfo](shapes-1.md#applicationinfo) |  | Information about the application. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateComponent`

- Updates the custom component name and/or the list of resources that make up the component.
- HTTP: `POST /` with `X-Amz-Target: EC2WindowsBarleyService.UpdateComponent`
- CLI: `aws application-insights update-component`
- boto3: `update_component` (client `application-insights`)
- IAM actions: `applicationinsights:UpdateComponent`

Request (`UpdateComponentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceGroupName` | string | yes | length 1..256; pattern `^[a-zA-Z0-9\.\-_]*$` | The name of the resource group. |
| `ComponentName` | string | yes | length 1..128; pattern `^[\d\w\-_\.+]*$` | The name of the component. |
| `NewComponentName` | string | no | length 1..128; pattern `^[\d\w\-_\.+]*$` | The new name of the component. |
| `ResourceList` | list<string> | no |  | The list of resource ARNs that belong to the component. |

Response (`UpdateComponentResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateComponentConfiguration`

- Updates the monitoring configurations for the component. The configuration input parameter is an escaped JSON of the configuration and should match the schema of what is returned by `DescribeComponentConfigurationRecommendation`.
- HTTP: `POST /` with `X-Amz-Target: EC2WindowsBarleyService.UpdateComponentConfiguration`
- CLI: `aws application-insights update-component-configuration`
- boto3: `update_component_configuration` (client `application-insights`)
- IAM actions: `applicationinsights:UpdateComponentConfiguration`

Request (`UpdateComponentConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceGroupName` | string | yes | length 1..256; pattern `^[a-zA-Z0-9\.\-_]*$` | The name of the resource group. |
| `ComponentName` | string | yes | length 1..1011; pattern `^(?:^[\d\w\-_\.+]*$)\|(?:^arn:aws(-\w+)*:[\w\d-]+:([\w\d-]*)?:[\w\d_-]*([:/].+)*$)$` | The name of the component. |
| `Monitor` | boolean | no |  | Indicates whether the application component is monitored. |
| `Tier` | [Tier](shapes-1.md#tier) | no | length 1..50 | The tier of the application component. |
| `ComponentConfiguration` | string | no | length 1..10000; pattern `^[\S\s]+$` | The configuration settings of the component. The value is the escaped JSON of the configuration. For more information about the JSON format, see [Working with JSON](https://docs.aws.amazon.com/sdk-for-javascript/v2/developer-guide/working-with-json.html). You can send a request to `DescribeComponentConfigurationRecommendation` to see the recommended configuration for a component. For the complete format of the component configuration file, see [Component Configuration](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/component-config.html). |
| `AutoConfigEnabled` | boolean | no |  | Automatically configures the component by applying the recommended configurations. |

Response (`UpdateComponentConfigurationResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateLogPattern`

- Adds a log pattern to a `LogPatternSet`.
- HTTP: `POST /` with `X-Amz-Target: EC2WindowsBarleyService.UpdateLogPattern`
- CLI: `aws application-insights update-log-pattern`
- boto3: `update_log_pattern` (client `application-insights`)
- IAM actions: `applicationinsights:UpdateLogPattern`

Request (`UpdateLogPatternRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceGroupName` | string | yes | length 1..256; pattern `^[a-zA-Z0-9\.\-_]*$` | The name of the resource group. |
| `PatternSetName` | string | yes | length 1..30; pattern `^[a-zA-Z0-9\.\-_]*$` | The name of the log pattern set. |
| `PatternName` | string | yes | length 1..50; pattern `^[a-zA-Z0-9\.\-_]*$` | The name of the log pattern. |
| `Pattern` | string | no | length 1..50; pattern `^[\S\s]+$` | The log pattern. The pattern must be DFA compatible. Patterns that utilize forward lookahead or backreference constructions are not supported. |
| `Rank` | integer | no | model default `0` | Rank of the log pattern. Must be a value between `1` and `1,000,000`. The patterns are sorted by rank, so we recommend that you set your highest priority patterns with the lowest rank. A pattern of rank `1` will be the first to get matched to a log line. A pattern of rank `1,000,000` will be last to get matched. When you configure custom log patterns from the console, a `Low` severity pattern translates to a `750,000` rank. A `Medium` severity pattern translates to a `500,000` rank. And a `High` severity pattern translates to a `250,000` rank. Rank values less than `1` or greater than `1,000,000` are reserved for Amazon Web Services provided patterns. |

Response (`UpdateLogPatternResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourceGroupName` | string | length 1..256; pattern `^[a-zA-Z0-9\.\-_]*$` | The name of the resource group. |
| `LogPattern` | [LogPattern](shapes-1.md#logpattern) |  | The successfully created log pattern. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateProblem`

- Updates the visibility of the problem or specifies the problem as `RESOLVED`.
- HTTP: `POST /` with `X-Amz-Target: EC2WindowsBarleyService.UpdateProblem`
- CLI: `aws application-insights update-problem`
- boto3: `update_problem` (client `application-insights`)
- IAM actions: `applicationinsights:UpdateProblem`

Request (`UpdateProblemRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProblemId` | string | yes | length 38..38; pattern `^p-[0-9a-fA-F]{8}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{12}$` | The ID of the problem. |
| `UpdateStatus` | [UpdateStatus](shapes-1.md#updatestatus) | no |  | The status of the problem. Arguments can be passed for only problems that show a status of `RECOVERING`. |
| `Visibility` | [Visibility](shapes-1.md#visibility) | no |  | The visibility of a problem. When you pass a value of `IGNORED`, the problem is removed from the default view, and all notifications for the problem are suspended. When `VISIBLE` is passed, the `IGNORED` action is reversed. |

Response (`UpdateProblemResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateWorkload`

- Adds a workload to a component. Each component can have at most five workloads.
- HTTP: `POST /` with `X-Amz-Target: EC2WindowsBarleyService.UpdateWorkload`
- CLI: `aws application-insights update-workload`
- boto3: `update_workload` (client `application-insights`)
- IAM actions: `applicationinsights:UpdateWorkload`

Request (`UpdateWorkloadRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceGroupName` | string | yes | length 1..256; pattern `^[a-zA-Z0-9\.\-_]*$` | The name of the resource group. |
| `ComponentName` | string | yes | length 1..1011; pattern `^(?:^[\d\w\-_\.+]*$)\|(?:^arn:aws(-\w+)*:[\w\d-]+:([\w\d-]*)?:[\w\d_-]*([:/].+)*$)$` | The name of the component. |
| `WorkloadId` | string | no | length 38..38; pattern `^w-[0-9a-fA-F]{8}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{12}$` | The ID of the workload. |
| `WorkloadConfiguration` | [WorkloadConfiguration](shapes-1.md#workloadconfiguration) | yes |  | The configuration settings of the workload. The value is the escaped JSON of the configuration. |

Response (`UpdateWorkloadResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `WorkloadId` | string | length 38..38; pattern `^w-[0-9a-fA-F]{8}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{12}$` | The ID of the workload. |
| `WorkloadConfiguration` | [WorkloadConfiguration](shapes-1.md#workloadconfiguration) |  | The configuration settings of the workload. The value is the escaped JSON of the configuration. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/application-insights/service/2018-11-25/application-insights-2018-11-25.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_application-insights.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/application-insights/2018-11-25/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/application-insights/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
