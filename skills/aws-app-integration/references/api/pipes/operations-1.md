---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/pipes/service/2015-10-07/pipes-2015-10-07.json
---

# Amazon EventBridge Pipes operations (pipes)

## Signature / Usage

Operations of `pipes` (sdkId `Pipes`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CreatePipe`, built from the `smithy.api#http` trait; no values or body.

```http
POST /v1/pipes/{Name} HTTP/1.1
```

## Options / Props

### `CreatePipe`

- Create a pipe. Amazon EventBridge Pipes connect event sources to targets and reduces the need for specialized knowledge and integration code.
- HTTP: `POST /v1/pipes/{Name}` (success 200)
- CLI: `aws pipes create-pipe`
- boto3: `create_pipe` (client `pipes`)
- IAM actions: `pipes:CreatePipe`, `pipes:TagResource`, `iam:PassRole`
- Idempotent

Request (`CreatePipeRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..64; pattern `^[\.\-_A-Za-z0-9]+$` | The name of the pipe. |
| `Description` | string | body | no | length 0..512; pattern `^.*$`; sensitive | A description of the pipe. |
| `DesiredState` | string | body | no |  | The state the pipe should be in. |
| `Source` | string | body | yes | length 1..1600; pattern `^smk://(([a-zA-Z0-9]\|[a-zA-Z0-9][a-zA-Z0-9\-]*[a-zA-Z0-9])\.)*([A-Za-z0-9]\|[A-Za-z0-9][A-Za-z0-9\-]*[A-Za-z0-9]):[0-9]{1,5}\|arn:(aws[a-zA-Z0-9-]*):([a-zA-Z0-9\-]+):([a-z]{2,4}((-gov)\|(-de)\|(-iso([a-z]?)))?-[a-z]+(-\d{1})?)?:(\d{12})?:(.+)$` | The ARN of the source resource. |
| `SourceParameters` | [PipeSourceParameters](shapes-1.md#pipesourceparameters) | body | no |  | The parameters required to set up a source for your pipe. |
| `Enrichment` | string | body | no | length 0..1600; pattern `^$\|arn:(aws[a-zA-Z0-9-]*):([a-zA-Z0-9\-]+):([a-z]{2,4}((-gov)\|(-de)\|(-iso([a-z]?)))?-[a-z]+(-\d{1})?)?:(\d{12})?:(.+)$` | The ARN of the enrichment resource. |
| `EnrichmentParameters` | [PipeEnrichmentParameters](shapes-1.md#pipeenrichmentparameters) | body | no |  | The parameters required to set up enrichment on your pipe. |
| `Target` | string | body | yes | length 1..1600; pattern `^arn:(aws[a-zA-Z0-9-]*):([a-zA-Z0-9\-]+):([a-z]{2,4}((-gov)\|(-de)\|(-iso([a-z]?)))?-[a-z]+(-\d{1})?)?:(\d{12})?:(.+)$` | The ARN of the target resource. |
| `TargetParameters` | [PipeTargetParameters](shapes-1.md#pipetargetparameters) | body | no |  | The parameters required to set up a target for your pipe.<br>For more information about pipe target parameters, including how to use dynamic path parameters, see [Target parameters](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-pipes-event-target.html) in the Amazon EventBridge User Guide. |
| `RoleArn` | string | body | yes | length 1..1600; pattern `^arn:(aws[a-zA-Z-]*)?:iam::\d{12}:role/?[a-zA-Z0-9+=,.@\-_/]+$` | The ARN of the role that allows the pipe to send data to the target. |
| `Tags` | map<string, string> | body | no | length 1..50 | The list of key-value pairs to associate with the pipe. |
| `LogConfiguration` | [PipeLogConfigurationParameters](shapes-1.md#pipelogconfigurationparameters) | body | no |  | The logging configuration settings for the pipe. |
| `KmsKeyIdentifier` | string | body | no | length 0..2048; pattern `^[a-zA-Z0-9_\-/:]*$` | The identifier of the KMS customer managed key for EventBridge to use, if you choose to use a customer managed key to encrypt pipe data. The identifier can be the key Amazon Resource Name (ARN), KeyId, key alias, or key alias ARN.<br>If you do not specify a customer managed key identifier, EventBridge uses an Amazon Web Services owned key to encrypt pipe data.<br>For more information, see [Managing keys](https://docs.aws.amazon.com/kms/latest/developerguide/getting-started.html) in the Key Management Service Developer Guide. |

Response (`CreatePipeResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body | length 1..1600; pattern `^arn:aws([a-z]\|\-)*:([a-zA-Z0-9\-]+):([a-z]\|\d\|\-)*:([0-9]{12})?:(.+)$` | The ARN of the pipe. |
| `Name` | string | body | length 1..64; pattern `^[\.\-_A-Za-z0-9]+$` | The name of the pipe. |
| `DesiredState` | string | body |  | The state the pipe should be in. |
| `CurrentState` | string | body |  | The state the pipe is in. |
| `CreationTime` | timestamp | body |  | The time the pipe was created. |
| `LastModifiedTime` | timestamp | body |  | When the pipe was last updated, in [ISO-8601 format](https://www.w3.org/TR/NOTE-datetime) (YYYY-MM-DDThh:mm:ss.sTZD). |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalException`](shapes-1.md#internalexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeletePipe`

- Delete an existing pipe. For more information about pipes, see [Amazon EventBridge Pipes](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-pipes.html) in the Amazon EventBridge User Guide.
- HTTP: `DELETE /v1/pipes/{Name}` (success 200)
- CLI: `aws pipes delete-pipe`
- boto3: `delete_pipe` (client `pipes`)
- IAM actions: `pipes:DeletePipe`
- Idempotent

Request (`DeletePipeRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..64; pattern `^[\.\-_A-Za-z0-9]+$` | The name of the pipe. |

Response (`DeletePipeResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body | length 1..1600; pattern `^arn:aws([a-z]\|\-)*:([a-zA-Z0-9\-]+):([a-z]\|\d\|\-)*:([0-9]{12})?:(.+)$` | The ARN of the pipe. |
| `Name` | string | body | length 1..64; pattern `^[\.\-_A-Za-z0-9]+$` | The name of the pipe. |
| `DesiredState` | string | body |  | The state the pipe should be in. |
| `CurrentState` | string | body |  | The state the pipe is in. |
| `CreationTime` | timestamp | body |  | The time the pipe was created. |
| `LastModifiedTime` | timestamp | body |  | When the pipe was last updated, in [ISO-8601 format](https://www.w3.org/TR/NOTE-datetime) (YYYY-MM-DDThh:mm:ss.sTZD). |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalException`](shapes-1.md#internalexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribePipe`

- Get the information about an existing pipe. For more information about pipes, see [Amazon EventBridge Pipes](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-pipes.html) in the Amazon EventBridge User Guide.
- HTTP: `GET /v1/pipes/{Name}` (success 200)
- CLI: `aws pipes describe-pipe`
- boto3: `describe_pipe` (client `pipes`)
- IAM actions: `pipes:DescribePipe`
- Read-only

Request (`DescribePipeRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..64; pattern `^[\.\-_A-Za-z0-9]+$` | The name of the pipe. |

Response (`DescribePipeResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body | length 1..1600; pattern `^arn:aws([a-z]\|\-)*:([a-zA-Z0-9\-]+):([a-z]\|\d\|\-)*:([0-9]{12})?:(.+)$` | The ARN of the pipe. |
| `Name` | string | body | length 1..64; pattern `^[\.\-_A-Za-z0-9]+$` | The name of the pipe. |
| `Description` | string | body | length 0..512; pattern `^.*$`; sensitive | A description of the pipe. |
| `DesiredState` | string | body |  | The state the pipe should be in. |
| `CurrentState` | string | body |  | The state the pipe is in. |
| `StateReason` | string | body | length 0..512; pattern `^.*$` | The reason the pipe is in its current state. |
| `Source` | string | body | length 1..1600; pattern `^smk://(([a-zA-Z0-9]\|[a-zA-Z0-9][a-zA-Z0-9\-]*[a-zA-Z0-9])\.)*([A-Za-z0-9]\|[A-Za-z0-9][A-Za-z0-9\-]*[A-Za-z0-9]):[0-9]{1,5}\|arn:(aws[a-zA-Z0-9-]*):([a-zA-Z0-9\-]+):([a-z]{2,4}((-gov)\|(-de)\|(-iso([a-z]?)))?-[a-z]+(-\d{1})?)?:(\d{12})?:(.+)$` | The ARN of the source resource. |
| `SourceParameters` | [PipeSourceParameters](shapes-1.md#pipesourceparameters) | body |  | The parameters required to set up a source for your pipe. |
| `Enrichment` | string | body | length 0..1600; pattern `^$\|arn:(aws[a-zA-Z0-9-]*):([a-zA-Z0-9\-]+):([a-z]{2,4}((-gov)\|(-de)\|(-iso([a-z]?)))?-[a-z]+(-\d{1})?)?:(\d{12})?:(.+)$` | The ARN of the enrichment resource. |
| `EnrichmentParameters` | [PipeEnrichmentParameters](shapes-1.md#pipeenrichmentparameters) | body |  | The parameters required to set up enrichment on your pipe. |
| `Target` | string | body | length 1..1600; pattern `^arn:(aws[a-zA-Z0-9-]*):([a-zA-Z0-9\-]+):([a-z]{2,4}((-gov)\|(-de)\|(-iso([a-z]?)))?-[a-z]+(-\d{1})?)?:(\d{12})?:(.+)$` | The ARN of the target resource. |
| `TargetParameters` | [PipeTargetParameters](shapes-1.md#pipetargetparameters) | body |  | The parameters required to set up a target for your pipe.<br>For more information about pipe target parameters, including how to use dynamic path parameters, see [Target parameters](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-pipes-event-target.html) in the Amazon EventBridge User Guide. |
| `RoleArn` | string | body | length 1..1600; pattern `^arn:(aws[a-zA-Z-]*)?:iam::\d{12}:role/?[a-zA-Z0-9+=,.@\-_/]+$` | The ARN of the role that allows the pipe to send data to the target. |
| `Tags` | map<string, string> | body | length 1..50 | The list of key-value pairs to associate with the pipe. |
| `CreationTime` | timestamp | body |  | The time the pipe was created. |
| `LastModifiedTime` | timestamp | body |  | When the pipe was last updated, in [ISO-8601 format](https://www.w3.org/TR/NOTE-datetime) (YYYY-MM-DDThh:mm:ss.sTZD). |
| `LogConfiguration` | [PipeLogConfiguration](shapes-1.md#pipelogconfiguration) | body |  | The logging configuration settings for the pipe. |
| `KmsKeyIdentifier` | string | body | length 0..2048; pattern `^[a-zA-Z0-9_\-/:]*$` | The identifier of the KMS customer managed key for EventBridge to use to encrypt pipe data, if one has been specified.<br>For more information, see [Data encryption in EventBridge](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-encryption.html) in the Amazon EventBridge User Guide. |

Errors: [`InternalException`](shapes-1.md#internalexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListPipes`

- Get the pipes associated with this account. For more information about pipes, see [Amazon EventBridge Pipes](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-pipes.html) in the Amazon EventBridge User Guide.
- HTTP: `GET /v1/pipes` (success 200)
- CLI: `aws pipes list-pipes`
- boto3: `list_pipes` (client `pipes`)
- IAM actions: `pipes:ListPipes`
- Paginated: inputToken `NextToken`, pageSize `Limit`, outputToken `NextToken`, items `Pipes`
- Read-only

Request (`ListPipesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NamePrefix` | string | query `NamePrefix` | no | length 1..64; pattern `^[\.\-_A-Za-z0-9]+$` | A value that will return a subset of the pipes associated with this account. For example, `"NamePrefix": "ABC"` will return all endpoints with "ABC" in the name. |
| `DesiredState` | string | query `DesiredState` | no |  | The state the pipe should be in. |
| `CurrentState` | string | query `CurrentState` | no |  | The state the pipe is in. |
| `SourcePrefix` | string | query `SourcePrefix` | no | length 1..1600 | The prefix matching the pipe source. |
| `TargetPrefix` | string | query `TargetPrefix` | no | length 1..1600 | The prefix matching the pipe target. |
| `NextToken` | string | query `NextToken` | no | length 1..2048; sensitive | If `nextToken` is returned, there are more results available. The value of `nextToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. Each pagination token expires after 24 hours. Using an expired pagination token will return an HTTP 400 InvalidToken error. |
| `Limit` | integer | query `Limit` | no | range 1..100 | The maximum number of pipes to include in the response. |

Response (`ListPipesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Pipes` | list<[Pipe](shapes-1.md#pipe)> | body |  | The pipes returned by the call. |
| `NextToken` | string | body | length 1..2048; sensitive | If `nextToken` is returned, there are more results available. The value of `nextToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. Each pagination token expires after 24 hours. Using an expired pagination token will return an HTTP 400 InvalidToken error. |

Errors: [`InternalException`](shapes-1.md#internalexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- Displays the tags associated with a pipe.
- HTTP: `GET /tags/{resourceArn}`
- CLI: `aws pipes list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `pipes`)
- IAM actions: `pipes:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 1..1600; pattern `^arn:aws([a-z]\|\-)*:([a-zA-Z0-9\-]+):([a-z]\|\d\|\-)*:([0-9]{12})?:(.+)$` | The ARN of the pipe for which you want to view tags. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tags` | map<string, string> | body | length 1..50 | The list of key-value pairs to associate with the pipe. |

Errors: [`InternalException`](shapes-1.md#internalexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `StartPipe`

- Start an existing pipe.
- HTTP: `POST /v1/pipes/{Name}/start` (success 200)
- CLI: `aws pipes start-pipe`
- boto3: `start_pipe` (client `pipes`)
- IAM actions: `pipes:StartPipe`

Request (`StartPipeRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..64; pattern `^[\.\-_A-Za-z0-9]+$` | The name of the pipe. |

Response (`StartPipeResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body | length 1..1600; pattern `^arn:aws([a-z]\|\-)*:([a-zA-Z0-9\-]+):([a-z]\|\d\|\-)*:([0-9]{12})?:(.+)$` | The ARN of the pipe. |
| `Name` | string | body | length 1..64; pattern `^[\.\-_A-Za-z0-9]+$` | The name of the pipe. |
| `DesiredState` | string | body |  | The state the pipe should be in. |
| `CurrentState` | string | body |  | The state the pipe is in. |
| `CreationTime` | timestamp | body |  | The time the pipe was created. |
| `LastModifiedTime` | timestamp | body |  | When the pipe was last updated, in [ISO-8601 format](https://www.w3.org/TR/NOTE-datetime) (YYYY-MM-DDThh:mm:ss.sTZD). |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalException`](shapes-1.md#internalexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `StopPipe`

- Stop an existing pipe.
- HTTP: `POST /v1/pipes/{Name}/stop` (success 200)
- CLI: `aws pipes stop-pipe`
- boto3: `stop_pipe` (client `pipes`)
- IAM actions: `pipes:StopPipe`

Request (`StopPipeRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..64; pattern `^[\.\-_A-Za-z0-9]+$` | The name of the pipe. |

Response (`StopPipeResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body | length 1..1600; pattern `^arn:aws([a-z]\|\-)*:([a-zA-Z0-9\-]+):([a-z]\|\d\|\-)*:([0-9]{12})?:(.+)$` | The ARN of the pipe. |
| `Name` | string | body | length 1..64; pattern `^[\.\-_A-Za-z0-9]+$` | The name of the pipe. |
| `DesiredState` | string | body |  | The state the pipe should be in. |
| `CurrentState` | string | body |  | The state the pipe is in. |
| `CreationTime` | timestamp | body |  | The time the pipe was created. |
| `LastModifiedTime` | timestamp | body |  | When the pipe was last updated, in [ISO-8601 format](https://www.w3.org/TR/NOTE-datetime) (YYYY-MM-DDThh:mm:ss.sTZD). |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalException`](shapes-1.md#internalexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Assigns one or more tags (key-value pairs) to the specified pipe. Tags can help you organize and categorize your resources. You can also use them to scope user permissions by granting a user permission to access or change only resources with certain tag values.<br>Tags don't have any semantic meaning to Amazon Web Services and are interpreted strictly as strings of characters.<br>You can use the `TagResource` action with a pipe that already has tags. If you specify a new tag key, this tag is appended to the list of tags associated with the pipe. If you specify a tag key that is already associated with the pipe, the new tag value that you specify replaces the previous value for that tag.<br>You can associate as many as 50 tags with a pipe.
- HTTP: `POST /tags/{resourceArn}`
- CLI: `aws pipes tag-resource`
- boto3: `tag_resource` (client `pipes`)
- IAM actions: `pipes:TagResource`
- Idempotent

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 1..1600; pattern `^arn:aws([a-z]\|\-)*:([a-zA-Z0-9\-]+):([a-z]\|\d\|\-)*:([0-9]{12})?:(.+)$` | The ARN of the pipe. |
| `tags` | map<string, string> | body | yes | length 1..50 | The list of key-value pairs associated with the pipe. |

Response (`TagResourceResponse`):

(no members)

Errors: [`InternalException`](shapes-1.md#internalexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Removes one or more tags from the specified pipes.
- HTTP: `DELETE /tags/{resourceArn}`
- CLI: `aws pipes untag-resource`
- boto3: `untag_resource` (client `pipes`)
- IAM actions: `pipes:UntagResource`
- Idempotent

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 1..1600; pattern `^arn:aws([a-z]\|\-)*:([a-zA-Z0-9\-]+):([a-z]\|\d\|\-)*:([0-9]{12})?:(.+)$` | The ARN of the pipe. |
| `tagKeys` | list<string> | query `tagKeys` | yes | length 0..50 | The list of tag keys to remove from the pipe. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`InternalException`](shapes-1.md#internalexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdatePipe`

- Update an existing pipe. When you call `UpdatePipe`, EventBridge only the updates fields you have specified in the request; the rest remain unchanged. The exception to this is if you modify any Amazon Web Services-service specific fields in the `SourceParameters`, `EnrichmentParameters`, or `TargetParameters` objects. For example, `DynamoDBStreamParameters` or `EventBridgeEventBusParameters`. EventBridge updates the fields in these objects atomically as one and overrides existing values. This is by design, and means that if you don't specify an optional field in one of these `Parameters` objects, EventBridge sets that field to its system-default value during the update.<br>For more information about pipes, see [Amazon EventBridge Pipes](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-pipes.html) in the Amazon EventBridge User Guide.
- HTTP: `PUT /v1/pipes/{Name}` (success 200)
- CLI: `aws pipes update-pipe`
- boto3: `update_pipe` (client `pipes`)
- IAM actions: `pipes:UpdatePipe`, `iam:PassRole`
- Idempotent

Request (`UpdatePipeRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..64; pattern `^[\.\-_A-Za-z0-9]+$` | The name of the pipe. |
| `Description` | string | body | no | length 0..512; pattern `^.*$`; sensitive | A description of the pipe. |
| `DesiredState` | string | body | no |  | The state the pipe should be in. |
| `SourceParameters` | [UpdatePipeSourceParameters](shapes-1.md#updatepipesourceparameters) | body | no |  | The parameters required to set up a source for your pipe. |
| `Enrichment` | string | body | no | length 0..1600; pattern `^$\|arn:(aws[a-zA-Z0-9-]*):([a-zA-Z0-9\-]+):([a-z]{2,4}((-gov)\|(-de)\|(-iso([a-z]?)))?-[a-z]+(-\d{1})?)?:(\d{12})?:(.+)$` | The ARN of the enrichment resource. |
| `EnrichmentParameters` | [PipeEnrichmentParameters](shapes-1.md#pipeenrichmentparameters) | body | no |  | The parameters required to set up enrichment on your pipe. |
| `Target` | string | body | no | length 1..1600; pattern `^arn:(aws[a-zA-Z0-9-]*):([a-zA-Z0-9\-]+):([a-z]{2,4}((-gov)\|(-de)\|(-iso([a-z]?)))?-[a-z]+(-\d{1})?)?:(\d{12})?:(.+)$` | The ARN of the target resource. |
| `TargetParameters` | [PipeTargetParameters](shapes-1.md#pipetargetparameters) | body | no |  | The parameters required to set up a target for your pipe.<br>For more information about pipe target parameters, including how to use dynamic path parameters, see [Target parameters](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-pipes-event-target.html) in the Amazon EventBridge User Guide. |
| `RoleArn` | string | body | yes | length 1..1600; pattern `^arn:(aws[a-zA-Z-]*)?:iam::\d{12}:role/?[a-zA-Z0-9+=,.@\-_/]+$` | The ARN of the role that allows the pipe to send data to the target. |
| `LogConfiguration` | [PipeLogConfigurationParameters](shapes-1.md#pipelogconfigurationparameters) | body | no |  | The logging configuration settings for the pipe. |
| `KmsKeyIdentifier` | string | body | no | length 0..2048; pattern `^[a-zA-Z0-9_\-/:]*$` | The identifier of the KMS customer managed key for EventBridge to use, if you choose to use a customer managed key to encrypt pipe data. The identifier can be the key Amazon Resource Name (ARN), KeyId, key alias, or key alias ARN.<br>To update a pipe that is using the default Amazon Web Services owned key to use a customer managed key instead, or update a pipe that is using a customer managed key to use a different customer managed key, specify a customer managed key identifier.<br>To update a pipe that is using a customer managed key to use the default Amazon Web Services owned key, specify an empty string.<br>For more information, see [Managing keys](https://docs.aws.amazon.com/kms/latest/developerguide/getting-started.html) in the Key Management Service Developer Guide. |

Response (`UpdatePipeResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body | length 1..1600; pattern `^arn:aws([a-z]\|\-)*:([a-zA-Z0-9\-]+):([a-z]\|\d\|\-)*:([0-9]{12})?:(.+)$` | The ARN of the pipe. |
| `Name` | string | body | length 1..64; pattern `^[\.\-_A-Za-z0-9]+$` | The name of the pipe. |
| `DesiredState` | string | body |  | The state the pipe should be in. |
| `CurrentState` | string | body |  | The state the pipe is in. |
| `CreationTime` | timestamp | body |  | The time the pipe was created. |
| `LastModifiedTime` | timestamp | body |  | When the pipe was last updated, in [ISO-8601 format](https://www.w3.org/TR/NOTE-datetime) (YYYY-MM-DDThh:mm:ss.sTZD). |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalException`](shapes-1.md#internalexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/pipes/service/2015-10-07/pipes-2015-10-07.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_pipes.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/pipes/2015-10-07/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/pipes/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
