---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/config-service/service/2014-11-12/config-service-2014-11-12.json
---

# AWS Config data types (config-service) (part 3/3)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `config-service`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/config-service/service/2014-11-12/config-service-2014-11-12.json#L19185-L19199 (shape `TooManyTagsException`, lines 19185-19199 of the model file, verbatim):

```json
    "com.amazonaws.configservice#TooManyTagsException": {
      "type": "structure",
      "members": {
        "message": {
          "target": "com.amazonaws.configservice#ErrorMessage",
          "traits": {
            "smithy.api#documentation": "<p>Error executing the command</p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>You have reached the limit of the number of tags you can use. \n\t\t\tFor more information, see <a href=\"https://docs.aws.amazon.com/config/latest/developerguide/configlimits.html\">\n               <b>Service Limits</b>\n            </a> in the <i>Config Developer Guide</i>.</p>",
        "smithy.api#error": "client"
      }
    },
```

## Options / Props

### ConformancePackDetail

- Kind: structure
- Returns details of a conformance pack. A conformance pack is a collection of Config rules and remediation actions that can be easily deployed in an account and a region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConformancePackName` | string | yes | length 1..256; pattern `^[a-zA-Z][-a-zA-Z0-9]*$` | Name of the conformance pack. |
| `ConformancePackArn` | string | yes | length 1..2048 | Amazon Resource Name (ARN) of the conformance pack. |
| `ConformancePackId` | string | yes | length 1..1024 | ID of the conformance pack. |
| `DeliveryS3Bucket` | string | no | length 0..63 | The name of the Amazon S3 bucket where Config stores conformance pack templates.<br>Note:<br>This field is optional. |
| `DeliveryS3KeyPrefix` | string | no | length 0..1024 | The prefix for the Amazon S3 bucket.<br>Note:<br>This field is optional. |
| `ConformancePackInputParameters` | list<[ConformancePackInputParameter](shapes-1.md#conformancepackinputparameter)> | no | length 0..330 | A list of `ConformancePackInputParameter` objects. |
| `LastUpdateRequestedTime` | timestamp | no |  | The last time a conformation pack update was requested. |
| `CreatedBy` | string | no | length 1..256 | The Amazon Web Services service that created the conformance pack. |
| `TemplateSSMDocumentDetails` | [TemplateSSMDocumentDetails](shapes-2.md#templatessmdocumentdetails) | no |  | An object that contains the name or Amazon Resource Name (ARN) of the Amazon Web Services Systems Manager document (SSM document) and the version of the SSM document that is used to create a conformance pack. |
| `Type` | [ConformancePackType](shapes-1.md#conformancepacktype) | no |  | The type of the conformance pack. Valid values:<br>- `CUSTOM` – A custom conformance pack.<br>- `MANAGED` – A managed conformance pack. |
| `Source` | [ConformancePackSource](shapes-1.md#conformancepacksource) | no |  | Contains the identifier of the managed conformance pack that Config deploys in your account.<br>Note:<br>This field applies only to managed conformance packs. Custom conformance packs leave it empty. |
| `Scope` | [ConformancePackScope](shapes-1.md#conformancepackscope) | no |  | An object of type `ConformancePackScope`, which contains the tag key and optional tag value that defines which resources trigger an evaluation for the Config rules in the managed conformance pack.<br>Note:<br>Managed conformance packs with a scope populate this field. Custom conformance packs leave it empty. |

### ResourceEvaluationFilters

- Kind: structure
- Returns details of a resource evaluation based on the selected filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EvaluationMode` | [EvaluationMode](shapes-1.md#evaluationmode) | no |  | Filters all resource evaluations results based on an evaluation mode.<br>Important:<br>Currently, `DECTECTIVE` is not supported as a valid value. Ignore other documentation stating otherwise. |
| `TimeWindow` | [TimeWindow](shapes-3.md#timewindow) | no |  | Returns a `TimeWindow` object. |
| `EvaluationContextIdentifier` | string | no | length 1..128 | Filters evaluations for a given infrastructure deployment. For example: CFN Stack. |

### TimeWindow

- Kind: structure
- Filters evaluation results based on start and end times.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StartTime` | timestamp | no |  | The start time of an execution. |
| `EndTime` | timestamp | no |  | The end time of an execution. The end time must be after the start date. |

### TooManyTagsException

- Kind: structure (error, client)
- You have reached the limit of the number of tags you can use. For more information, see [Service Limits](https://docs.aws.amazon.com/config/latest/developerguide/configlimits.html) in the Config Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Error executing the command |

### UnmodifiableEntityException

- Kind: structure (error, client)
- The requested operation is not valid.<br>For [PutConfigurationRecorder](https://docs.aws.amazon.com/config/latest/APIReference/API_PutConfigurationRecorder.html), you will see this exception because you cannot use this operation to create a service-linked configuration recorder. Use the [PutServiceLinkedConfigurationRecorder](https://docs.aws.amazon.com/config/latest/APIReference/API_PutServiceLinkedConfigurationRecorder.html) operation to create a service-linked configuration recorder.<br>For [DeleteConfigurationRecorder](https://docs.aws.amazon.com/config/latest/APIReference/API_DeleteConfigurationRecorder.html), you will see this exception because you cannot use this operation to delete a service-linked configuration recorder. Use the [DeleteServiceLinkedConfigurationRecorder](https://docs.aws.amazon.com/config/latest/APIReference/API_DeleteServiceLinkedConfigurationRecorder.html) operation to delete a service-linked configuration recorder.<br>For [StartConfigurationRecorder](https://docs.aws.amazon.com/config/latest/APIReference/API_StartConfigurationRecorder.html) and [StopConfigurationRecorder](https://docs.aws.amazon.com/config/latest/APIReference/API_StopConfigurationRecorder.html), you will see this exception because these operations do not affect service-linked configuration recorders. Service-linked configuration recorders are always recording. To stop recording, you must delete the service-linked configuration recorder. Use the [DeleteServiceLinkedConfigurationRecorder](https://docs.aws.amazon.com/config/latest/APIReference/API_DeleteServiceLinkedConfigurationRecorder.html) operation to delete a service-linked configuration recorder.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Error executing the command |

### ValidationException

- Kind: structure (error, client)
- The requested operation is not valid. You will see this exception if there are missing required fields or if the input value fails the validation.<br>For [PutStoredQuery](https://docs.aws.amazon.com/config/latest/APIReference/API_PutStoredQuery.html), one of the following errors:<br>- There are missing required fields.<br>- The input value fails the validation.<br>- You are trying to create more than 300 queries.<br>For [DescribeConfigurationRecorders](https://docs.aws.amazon.com/config/latest/APIReference/API_DescribeConfigurationRecorders.html) and [DescribeConfigurationRecorderStatus](https://docs.aws.amazon.com/config/latest/APIReference/API_DescribeConfigurationRecorderStatus.html), one of the following errors:<br>- You have specified more than one configuration recorder.<br>- You have provided a service principal for service-linked configuration recorder that is not valid.<br>For [AssociateResourceTypes](https://docs.aws.amazon.com/config/latest/APIReference/API_AssociateResourceTypes.html) and [DisassociateResourceTypes](https://docs.aws.amazon.com/config/latest/APIReference/API_DisassociateResourceTypes.html), one of the following errors:<br>- Your configuraiton recorder has a recording strategy that does not allow the association or disassociation of resource types.<br>- One or more of the specified resource types are already associated or disassociated with the configuration recorder.<br>- For service-linked configuration recorders, the configuration recorder does not record one or more of the specified resource types.<br>For [DeleteServiceLinkedConfigurationRecorder](https://docs.aws.amazon.com/config/latest/APIReference/API_DeleteServiceLinkedConfigurationRecorder.html), one of the following errors:<br>- You have provided both `Arn` and `ServicePrincipal`. Only one of `Arn` or `ServicePrincipal` can be specified.<br>- You have provided a service principal for service-linked configuration recorder that is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Error executing the command |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/config-service/service/2014-11-12/config-service-2014-11-12.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
