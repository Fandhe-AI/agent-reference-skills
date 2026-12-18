---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/transfer/service/2018-11-05/transfer-2018-11-05.json
---

# AWS Transfer Family data types (transfer) (part 2/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `transfer`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/transfer/service/2018-11-05/transfer-2018-11-05.json#L4822-L4841 (shape `ExecutionResults`, lines 4822-4841 of the model file, verbatim):

```json
    "com.amazonaws.transfer#ExecutionResults": {
      "type": "structure",
      "members": {
        "Steps": {
          "target": "com.amazonaws.transfer#ExecutionStepResults",
          "traits": {
            "smithy.api#documentation": "<p>Specifies the details for the steps that are in the specified workflow.</p>"
          }
        },
        "OnExceptionSteps": {
          "target": "com.amazonaws.transfer#ExecutionStepResults",
          "traits": {
            "smithy.api#documentation": "<p>Specifies the steps (actions) to take if errors are encountered during execution of the workflow.</p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>Specifies the steps in the workflow, as well as the steps to execute in case of any errors during workflow execution.</p>"
      }
    },
```

## Options / Props

### DescribedExecution

- Kind: structure
- The details for an execution object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExecutionId` | string | no | length 36..36; pattern `^[0-9a-fA-F]{8}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{12}$` | A unique identifier for the execution of a workflow. |
| `InitialFileLocation` | [FileLocation](shapes-1.md#filelocation) | no |  | A structure that describes the Amazon S3 or EFS file location. This is the file location when the execution begins: if the file is being copied, this is the initial (as opposed to destination) file location. |
| `ServiceMetadata` | [ServiceMetadata](shapes-1.md#servicemetadata) | no |  | A container object for the session details that are associated with a workflow. |
| `ExecutionRole` | string | no | length 20..2048; pattern `^arn:.*role/\S+$` | The IAM role associated with the execution. |
| `LoggingConfiguration` | [LoggingConfiguration](shapes-1.md#loggingconfiguration) | no |  | The IAM logging role associated with the execution. |
| `PosixProfile` | [PosixProfile](shapes-1.md#posixprofile) | no |  |  |
| `Status` | [ExecutionStatus](shapes-1.md#executionstatus) | no |  | The status is one of the execution. Can be in progress, completed, exception encountered, or handling the exception. |
| `Results` | [ExecutionResults](shapes-2.md#executionresults) | no |  | A structure that describes the execution results. This includes a list of the steps along with the details of each step, error type and message (if any), and the `OnExceptionSteps` structure. |

### DescribedWorkflow

- Kind: structure
- Describes the properties of the specified workflow

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes | length 20..1600; pattern `^arn:\S+$` | Specifies the unique Amazon Resource Name (ARN) for the workflow. |
| `Description` | string | no | length 0..256; pattern `^[\w- ]*$` | Specifies the text description for the workflow. |
| `Steps` | list<[WorkflowStep](shapes-2.md#workflowstep)> | no | length 0..8 | Specifies the details for the steps that are in the specified workflow. |
| `OnExceptionSteps` | list<[WorkflowStep](shapes-2.md#workflowstep)> | no | length 0..8 | Specifies the steps (actions) to take if errors are encountered during execution of the workflow. |
| `WorkflowId` | string | no | length 19..19; pattern `^w-([a-z0-9]{17})$` | A unique identifier for the workflow. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 1..50 | Key-value pairs that can be used to group and search for workflows. Tags are metadata attached to workflows for any purpose. |
| `StructuredLogDestinations` | list<string> | no | length 0..1 | Specifies the log groups to which your workflow logs are sent.<br>To specify a log group, you must provide the ARN for an existing log group. In this case, the format of the log group is as follows:<br>`arn:partition:logs:region-name:amazon-account-id:log-group:log-group-name:*`<br>For example, `arn:aws:logs:us-east-1:111122223333:log-group:mytestgroup:*` |

### ExecutionResults

- Kind: structure
- Specifies the steps in the workflow, as well as the steps to execute in case of any errors during workflow execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Steps` | list<[ExecutionStepResult](shapes-2.md#executionstepresult)> | no | length 1..50 | Specifies the details for the steps that are in the specified workflow. |
| `OnExceptionSteps` | list<[ExecutionStepResult](shapes-2.md#executionstepresult)> | no | length 1..50 | Specifies the steps (actions) to take if errors are encountered during execution of the workflow. |

### ExecutionStepResult

- Kind: structure
- Specifies the following details for the step: error (if any), outputs (if any), and the step type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StepType` | [WorkflowStepType](shapes-1.md#workflowsteptype) | no |  | One of the available step types.<br>- `COPY` - Copy the file to another location.<br>- `CUSTOM` - Perform a custom step with an Lambda function target.<br>- `DECRYPT` - Decrypt a file that was encrypted before it was uploaded.<br>- `DELETE` - Delete the file.<br>- `TAG` - Add a tag to the file. |
| `Outputs` | string | no | length 0..65536 | The values for the key/value pair applied as a tag to the file. Only applicable if the step type is `TAG`. |
| `Error` | [ExecutionError](shapes-1.md#executionerror) | no |  | Specifies the details for an error, if it occurred during execution of the specified workflow step. |

### WorkflowStep

- Kind: structure
- The basic building block of a workflow.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [WorkflowStepType](shapes-1.md#workflowsteptype) | no |  | Currently, the following step types are supported.<br>- `COPY` - Copy the file to another location.<br>- `CUSTOM` - Perform a custom step with an Lambda function target.<br>- `DECRYPT` - Decrypt a file that was encrypted before it was uploaded.<br>- `DELETE` - Delete the file.<br>- `TAG` - Add a tag to the file. |
| `CopyStepDetails` | [CopyStepDetails](shapes-1.md#copystepdetails) | no |  | Details for a step that performs a file copy.<br>Consists of the following values:<br>- A description<br>- An Amazon S3 location for the destination of the file copy.<br>- A flag that indicates whether to overwrite an existing file of the same name. The default is `FALSE`. |
| `CustomStepDetails` | [CustomStepDetails](shapes-1.md#customstepdetails) | no |  | Details for a step that invokes an Lambda function.<br>Consists of the Lambda function's name, target, and timeout (in seconds). |
| `DeleteStepDetails` | [DeleteStepDetails](shapes-1.md#deletestepdetails) | no |  | Details for a step that deletes the file. |
| `TagStepDetails` | [TagStepDetails](shapes-1.md#tagstepdetails) | no |  | Details for a step that creates one or more tags.<br>You specify one or more tags. Each tag contains a key-value pair. |
| `DecryptStepDetails` | [DecryptStepDetails](shapes-1.md#decryptstepdetails) | no |  | Details for a step that decrypts an encrypted file.<br>Consists of the following values:<br>- A descriptive name<br>- An Amazon S3 or Amazon Elastic File System (Amazon EFS) location for the source file to decrypt.<br>- An S3 or Amazon EFS location for the destination of the file decryption.<br>- A flag that indicates whether to overwrite an existing file of the same name. The default is `FALSE`.<br>- The type of encryption that's used. Currently, only PGP encryption is supported. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/transfer/service/2018-11-05/transfer-2018-11-05.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
