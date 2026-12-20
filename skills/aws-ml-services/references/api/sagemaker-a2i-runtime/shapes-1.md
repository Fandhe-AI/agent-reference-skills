---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sagemaker-a2i-runtime/service/2019-11-07/sagemaker-a2i-runtime-2019-11-07.json
---

# Amazon Augmented AI Runtime data types (sagemaker-a2i-runtime)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `sagemaker-a2i-runtime`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sagemaker-a2i-runtime/service/2019-11-07/sagemaker-a2i-runtime-2019-11-07.json#L840-L852 (shape `ConflictException`, lines 840-852 of the model file, verbatim):

```json
    "com.amazonaws.sagemakera2iruntime#ConflictException": {
      "type": "structure",
      "members": {
        "Message": {
          "target": "com.amazonaws.sagemakera2iruntime#FailureReason"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>Your request has the same name as another active human loop but has different input data. You cannot start two \n    human loops with the same name and different input data.</p>",
        "smithy.api#error": "client",
        "smithy.api#httpError": 409
      }
    },
```

## Options / Props

### ConflictException

- Kind: structure (error, client, HTTP 409)
- Your request has the same name as another active human loop but has different input data. You cannot start two human loops with the same name and different input data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..1024 |  |

### ContentClassifier

- Kind: enum

| Value | Description |
|---|---|
| `FreeOfPersonallyIdentifiableInformation` |  |
| `FreeOfAdultContent` |  |

### HumanLoopDataAttributes

- Kind: structure
- Attributes of the data specified by the customer. Use these to describe the data to be labeled.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContentClassifiers` | list<[ContentClassifier](shapes-1.md#contentclassifier)> | yes | length 0..256 | Declares that your content is free of personally identifiable information or adult content.<br>Amazon SageMaker can restrict the Amazon Mechanical Turk workers who can view your task based on this information. |

### HumanLoopInput

- Kind: structure
- An object containing the human loop input in JSON format.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InputContent` | string | yes | length 0..3145728 | Serialized input from the human loop. The input must be a string representation of a file in JSON format. |

### HumanLoopOutput

- Kind: structure
- Information about where the human output will be stored.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OutputS3Uri` | string | yes |  | The location of the Amazon S3 object where Amazon Augmented AI stores your human loop output. |

### HumanLoopStatus

- Kind: enum

| Value | Description |
|---|---|
| `InProgress` |  |
| `Failed` |  |
| `Completed` |  |
| `Stopped` |  |
| `Stopping` |  |

### HumanLoopSummary

- Kind: structure
- Summary information about the human loop.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HumanLoopName` | string | no | length 1..63; pattern `^[a-z0-9](-*[a-z0-9])*$` | The name of the human loop. |
| `HumanLoopStatus` | [HumanLoopStatus](shapes-1.md#humanloopstatus) | no |  | The status of the human loop. |
| `CreationTime` | timestamp | no |  | When Amazon Augmented AI created the human loop. |
| `FailureReason` | string | no | length 0..1024 | The reason why the human loop failed. A failure reason is returned when the status of the human loop is `Failed`. |
| `FlowDefinitionArn` | string | no | length 0..1024; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:flow-definition/` | The Amazon Resource Name (ARN) of the flow definition used to configure the human loop. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- We couldn't process your request because of an issue with the server. Try again later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..1024 |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- We couldn't find the requested resource. Check that your resources exists and were created in the same AWS Region as your request, and try your request again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..1024 |  |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- You exceeded your service quota. Service quotas, also referred to as limits, are the maximum number of service resources or operations for your AWS account. For a list of Amazon A2I service quotes, see [Amazon Augmented AI Service Quotes](https://docs.aws.amazon.com/general/latest/gr/a2i.html). Delete some resources or request an increase in your service quota. You can request a quota increase using Service Quotas or the AWS Support Center. To request an increase, see [AWS Service Quotas](https://docs.aws.amazon.com/general/latest/gr/aws_service_limits.html) in the AWS General Reference.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..1024 |  |

### SortOrder

- Kind: enum

| Value | Description |
|---|---|
| `Ascending` |  |
| `Descending` |  |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- You exceeded the maximum number of requests.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..1024 |  |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The request isn't valid. Check the syntax and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..1024 |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sagemaker-a2i-runtime/service/2019-11-07/sagemaker-a2i-runtime-2019-11-07.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
