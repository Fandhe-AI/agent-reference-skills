---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/oam/service/2022-06-10/oam-2022-06-10.json
---

# CloudWatch Observability Access Manager data types (oam)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `oam`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/oam/service/2022-06-10/oam-2022-06-10.json#L1532-L1544 (shape `TooManyTagsException`, lines 1532-1544 of the model file, verbatim):

```json
    "com.amazonaws.oam#TooManyTagsException": {
      "type": "structure",
      "members": {
        "Message": {
          "target": "smithy.api#String"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>A resource can have no more than 50 tags.</p>",
        "smithy.api#error": "client",
        "smithy.api#httpError": 400
      }
    },
```

## Options / Props

### ConflictException

- Kind: structure (error, client, HTTP 409)
- A resource was in an inconsistent state during an update or a deletion.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `amznErrorType` | string | no |  | The name of the exception. |

### InternalServiceFault

- Kind: structure (error, server, HTTP 500)
- Unexpected error while processing the request. Retry the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `amznErrorType` | string | no |  | The name of the exception. |

### InvalidParameterException

- Kind: structure (error, client, HTTP 400)
- A parameter is specified incorrectly.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |
| `amznErrorType` | string | no |  | The name of the exception. |

### LinkConfiguration

- Kind: structure
- Use this structure to optionally create filters that specify that only some metric namespaces or log groups are to be shared from the source account to the monitoring account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LogGroupConfiguration` | [LogGroupConfiguration](shapes-1.md#loggroupconfiguration) | no |  | Use this structure to filter which log groups are to send log events from the source account to the monitoring account. |
| `MetricConfiguration` | [MetricConfiguration](shapes-1.md#metricconfiguration) | no |  | Use this structure to filter which metric namespaces are to be shared from the source account to the monitoring account. |

### ListAttachedLinksItem

- Kind: structure
- A structure that contains information about one link attached to this monitoring account sink.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Label` | string | no |  | The label that was assigned to this link at creation, with the variables resolved to their actual values. |
| `LinkArn` | string | no |  | The ARN of the link. |
| `ResourceTypes` | list<string> | no |  | The resource types supported by this link. |

### ListLinksItem

- Kind: structure
- A structure that contains information about one of this source account's links to a monitoring account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no |  | The ARN of the link. |
| `Id` | string | no |  | The random ID string that Amazon Web Services generated as part of the link ARN. |
| `Label` | string | no |  | The label that was assigned to this link at creation, with the variables resolved to their actual values. |
| `ResourceTypes` | list<string> | no |  | The resource types supported by this link. |
| `SinkArn` | string | no |  | The ARN of the sink that this link is attached to. |

### ListSinksItem

- Kind: structure
- A structure that contains information about one of this monitoring account's sinks.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no |  | The ARN of the sink. |
| `Id` | string | no |  | The random ID string that Amazon Web Services generated as part of the sink ARN. |
| `Name` | string | no |  | The name of the sink. |

### LogGroupConfiguration

- Kind: structure
- This structure contains the `Filter` parameter which you can use to specify which log groups are to share log events from this source account to the monitoring account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filter` | string | yes | length 1..2000 | Use this field to specify which log groups are to share their log events with the monitoring account. Use the term `LogGroupName` and one or more of the following operands. Use single quotation marks (') around log group names. The matching of log group names is case sensitive. Each filter has a limit of five conditional operands. Conditional operands are `AND` and `OR`.<br>- `=` and `!=`<br>- `AND`<br>- `OR`<br>- `LIKE` and `NOT LIKE`. These can be used only as prefix searches. Include a `%` at the end of the string that you want to search for and include.<br>- `IN` and `NOT IN`, using parentheses `( )`<br>Examples:<br>- `LogGroupName IN ('This-Log-Group', 'Other-Log-Group')` includes only the log groups with names `This-Log-Group` and `Other-Log-Group`.<br>- `LogGroupName NOT IN ('Private-Log-Group', 'Private-Log-Group-2')` includes all log groups except the log groups with names `Private-Log-Group` and `Private-Log-Group-2`.<br>- `LogGroupName LIKE 'aws/lambda/%' OR LogGroupName LIKE 'AWSLogs%'` includes all log groups that have names that start with `aws/lambda/` or `AWSLogs`.<br>Note:<br>If you are updating a link that uses filters, you can specify `*` as the only value for the `filter` parameter to delete the filter and share all log groups with the monitoring account. |

### MetricConfiguration

- Kind: structure
- This structure contains the `Filter` parameter which you can use to specify which metric namespaces are to be shared from this source account to the monitoring account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filter` | string | yes | length 1..2000 | Use this field to specify which metrics are to be shared with the monitoring account. Use the term `Namespace` and one or more of the following operands. Use single quotation marks (') around namespace names. The matching of namespace names is case sensitive. Each filter has a limit of five conditional operands. Conditional operands are `AND` and `OR`.<br>- `=` and `!=`<br>- `AND`<br>- `OR`<br>- `LIKE` and `NOT LIKE`. These can be used only as prefix searches. Include a `%` at the end of the string that you want to search for and include.<br>- `IN` and `NOT IN`, using parentheses `( )`<br>Examples:<br>- `Namespace NOT LIKE 'AWS/%'` includes only namespaces that don't start with `AWS/`, such as custom namespaces.<br>- `Namespace IN ('AWS/EC2', 'AWS/ELB', 'AWS/S3')` includes only the metrics in the EC2, Elastic Load Balancing, and Amazon S3 namespaces.<br>- `Namespace = 'AWS/EC2' OR Namespace NOT LIKE 'AWS/%'` includes only the EC2 namespace and your custom namespaces.<br>Note:<br>If you are updating a link that uses filters, you can specify `*` as the only value for the `filter` parameter to delete the filter and share all metric namespaces with the monitoring account. |

### MissingRequiredParameterException

- Kind: structure (error, client, HTTP 400)
- A required parameter is missing from the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |
| `amznErrorType` | string | no |  | The name of the exception. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The request references a resource that does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `amznErrorType` | string | no |  | The name of the exception. |

### ResourceType

- Kind: enum

| Value | Description |
|---|---|
| `AWS::CloudWatch::Metric` |  |
| `AWS::Logs::LogGroup` |  |
| `AWS::XRay::Trace` |  |
| `AWS::ApplicationInsights::Application` |  |
| `AWS::InternetMonitor::Monitor` |  |
| `AWS::ApplicationSignals::Service` |  |
| `AWS::ApplicationSignals::ServiceLevelObjective` |  |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 429)
- The request would cause a service quota to be exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `amznErrorType` | string | no |  | The name of the exception. |

### TooManyTagsException

- Kind: structure (error, client, HTTP 400)
- A resource can have no more than 50 tags.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The value of a parameter in the request caused an error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/oam/service/2022-06-10/oam-2022-06-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
