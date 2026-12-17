---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/data-pipeline/service/2012-10-29/data-pipeline-2012-10-29.json
---

# AWS Data Pipeline data types (data-pipeline)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `data-pipeline`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/data-pipeline/service/2012-10-29/data-pipeline-2012-10-29.json#L2109-L2122 (shape `Query`, lines 2109-2122 of the model file, verbatim):

```json
    "com.amazonaws.datapipeline#Query": {
      "type": "structure",
      "members": {
        "selectors": {
          "target": "com.amazonaws.datapipeline#SelectorList",
          "traits": {
            "smithy.api#documentation": "<p>List of selectors that define the query. An object must satisfy all of the selectors to match the query.</p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>Defines the query to run against an object.</p>"
      }
    },
```

## Options / Props

### Field

- Kind: structure
- A key-value pair that describes a property of a pipeline object. The value is specified as either a string value (`StringValue`) or a reference to another object (`RefValue`) but not as both.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | length 1..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The field identifier. |
| `stringValue` | string | no | length 0..10240; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The field value, expressed as a String. |
| `refValue` | string | no | length 1..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The field value, expressed as the identifier of another object. |

### InstanceIdentity

- Kind: structure
- Identity information for the EC2 instance that is hosting the task runner. You can get this value by calling a metadata URI from the EC2 instance. For more information, see [Instance Metadata](http://docs.aws.amazon.com/AWSEC2/latest/UserGuide/AESDG-chapter-instancedata.html) in the Amazon Elastic Compute Cloud User Guide. Passing in this value proves that your task runner is running on an EC2 instance, and ensures the proper AWS Data Pipeline service charges are applied to your pipeline.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `document` | string | no | length 0..1024; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A description of an EC2 instance that is generated when the instance is launched and exposed to the instance via the instance metadata service in the form of a JSON representation of an object. |
| `signature` | string | no | length 0..1024; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A signature which can be used to verify the accuracy and authenticity of the information provided in the instance identity document. |

### InternalServiceError

- Kind: structure (error, server)
- An internal service error occurred.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Description of the error message. |

### InvalidRequestException

- Kind: structure (error, client)
- The request was not valid. Verify that your request was properly formatted, that the signature was generated with the correct credentials, and that you haven't exceeded any of the service limits for your account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Description of the error message. |

### Operator

- Kind: structure
- Contains a logical operation for comparing the value of a field with a specified value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [OperatorType](shapes-1.md#operatortype) | no |  | The logical operation to be performed: equal (`EQ`), equal reference (`REF_EQ`), less than or equal (`LE`), greater than or equal (`GE`), or between (`BETWEEN`). Equal reference (`REF_EQ`) can be used only with reference fields. The other comparison types can be used only with String fields. The comparison types you can use apply only to certain object fields, as detailed below.<br>The comparison operators EQ and REF_EQ act on the following fields:<br>- name<br>- @sphere<br>- parent<br>- @componentParent<br>- @instanceParent<br>- @status<br>- @scheduledStartTime<br>- @scheduledEndTime<br>- @actualStartTime<br>- @actualEndTime<br>The comparison operators `GE`, `LE`, and `BETWEEN` act on the following fields:<br>- @scheduledStartTime<br>- @scheduledEndTime<br>- @actualStartTime<br>- @actualEndTime<br>Note that fields beginning with the at sign (@) are read-only and set by the web service. When you name fields, you should choose names containing only alpha-numeric values, as symbols may be reserved by AWS Data Pipeline. User-defined fields that you add to a pipeline should prefix their name with the string "my". |
| `values` | list<string> | no |  | The value that the actual field value will be compared with. |

### OperatorType

- Kind: enum

| Value | Description |
|---|---|
| `EQ` |  |
| `REF_EQ` |  |
| `LE` |  |
| `GE` |  |
| `BETWEEN` |  |

### ParameterAttribute

- Kind: structure
- The attributes allowed or specified with a parameter object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | length 1..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The field identifier. |
| `stringValue` | string | yes | length 0..10240; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The field value, expressed as a String. |

### ParameterObject

- Kind: structure
- Contains information about a parameter object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 1..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The ID of the parameter object. |
| `attributes` | list<[ParameterAttribute](shapes-1.md#parameterattribute)> | yes |  | The attributes of the parameter object. |

### ParameterValue

- Kind: structure
- A value or list of parameter values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 1..256; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The ID of the parameter value. |
| `stringValue` | string | yes | length 0..10240; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The field value, expressed as a String. |

### PipelineDeletedException

- Kind: structure (error, client)
- The specified pipeline has been deleted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Description of the error message. |

### PipelineDescription

- Kind: structure
- Contains pipeline metadata.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pipelineId` | string | yes | length 1..1024; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The pipeline identifier that was assigned by AWS Data Pipeline. This is a string of the form `df-297EG78HU43EEXAMPLE`. |
| `name` | string | yes | length 1..1024; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the pipeline. |
| `fields` | list<[Field](shapes-1.md#field)> | yes |  | A list of read-only fields that contain metadata about the pipeline: @userId, @accountId, and @pipelineState. |
| `description` | string | no | length 0..1024; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | Description of the pipeline. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..10 | A list of tags to associated with a pipeline. Tags let you control access to pipelines. For more information, see [Controlling User Access to Pipelines](http://docs.aws.amazon.com/datapipeline/latest/DeveloperGuide/dp-control-access.html) in the AWS Data Pipeline Developer Guide. |

### PipelineIdName

- Kind: structure
- Contains the name and identifier of a pipeline.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 1..1024; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The ID of the pipeline that was assigned by AWS Data Pipeline. This is a string of the form `df-297EG78HU43EEXAMPLE`. |
| `name` | string | no | length 1..1024; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the pipeline. |

### PipelineNotFoundException

- Kind: structure (error, client)
- The specified pipeline was not found. Verify that you used the correct user and account identifiers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Description of the error message. |

### PipelineObject

- Kind: structure
- Contains information about a pipeline object. This can be a logical, physical, or physical attempt pipeline object. The complete set of components of a pipeline defines the pipeline.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 1..1024; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The ID of the object. |
| `name` | string | yes | length 1..1024; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the object. |
| `fields` | list<[Field](shapes-1.md#field)> | yes |  | Key-value pairs that define the properties of the object. |

### Query

- Kind: structure
- Defines the query to run against an object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `selectors` | list<[Selector](shapes-1.md#selector)> | no |  | List of selectors that define the query. An object must satisfy all of the selectors to match the query. |

### Selector

- Kind: structure
- A comparision that is used to determine whether a query should return this object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `fieldName` | string | no | length 0..1024; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the field that the operator will be applied to. The field name is the "key" portion of the field definition in the pipeline definition syntax that is used by the AWS Data Pipeline API. If the field is not set on the object, the condition fails. |
| `operator` | [Operator](shapes-1.md#operator) | no |  |  |

### Tag

- Kind: structure
- Tags are key/value pairs defined by a user and associated with a pipeline to control access. AWS Data Pipeline allows you to associate ten tags per pipeline. For more information, see [Controlling User Access to Pipelines](http://docs.aws.amazon.com/datapipeline/latest/DeveloperGuide/dp-control-access.html) in the AWS Data Pipeline Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | length 1..128 | The key name of a tag defined by a user. For more information, see [Controlling User Access to Pipelines](http://docs.aws.amazon.com/datapipeline/latest/DeveloperGuide/dp-control-access.html) in the AWS Data Pipeline Developer Guide. |
| `value` | string | yes | length 0..256 | The optional value portion of a tag defined by a user. For more information, see [Controlling User Access to Pipelines](http://docs.aws.amazon.com/datapipeline/latest/DeveloperGuide/dp-control-access.html) in the AWS Data Pipeline Developer Guide. |

### TaskNotFoundException

- Kind: structure (error, client)
- The specified task was not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Description of the error message. |

### TaskObject

- Kind: structure
- Contains information about a pipeline task that is assigned to a task runner.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `taskId` | string | no | length 1..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | An internal identifier for the task. This ID is passed to the SetTaskStatus and ReportTaskProgress actions. |
| `pipelineId` | string | no | length 1..1024; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The ID of the pipeline that provided the task. |
| `attemptId` | string | no | length 1..1024; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The ID of the pipeline task attempt object. AWS Data Pipeline uses this value to track how many times a task is attempted. |
| `objects` | map<string, [PipelineObject](shapes-1.md#pipelineobject)> | no |  | Connection information for the location where the task runner will publish the output of the task. |

### TaskStatus

- Kind: enum

| Value | Description |
|---|---|
| `FINISHED` |  |
| `FAILED` |  |
| `FALSE` |  |

### ValidationError

- Kind: structure
- Defines a validation error. Validation errors prevent pipeline activation. The set of validation errors that can be returned are defined by AWS Data Pipeline.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 1..1024; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The identifier of the object that contains the validation error. |
| `errors` | list<string> | no |  | A description of the validation error. |

### ValidationWarning

- Kind: structure
- Defines a validation warning. Validation warnings do not prevent pipeline activation. The set of validation warnings that can be returned are defined by AWS Data Pipeline.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 1..1024; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The identifier of the object that contains the validation warning. |
| `warnings` | list<string> | no |  | A description of the validation warning. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/data-pipeline/service/2012-10-29/data-pipeline-2012-10-29.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
