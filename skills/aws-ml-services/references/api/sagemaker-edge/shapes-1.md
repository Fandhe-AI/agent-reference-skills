---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sagemaker-edge/service/2020-09-23/sagemaker-edge-2020-09-23.json
---

# Amazon Sagemaker Edge Manager data types (sagemaker-edge)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `sagemaker-edge`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sagemaker-edge/service/2020-09-23/sagemaker-edge-2020-09-23.json#L938-L948 (shape `ChecksumType`, lines 938-948 of the model file, verbatim):

```json
    "com.amazonaws.sagemakeredge#ChecksumType": {
      "type": "enum",
      "members": {
        "Sha1": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "SHA1"
          }
        }
      }
    },
```

## Options / Props

### Checksum

- Kind: structure
- Information about the checksum of a model deployed on a device.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [ChecksumType](shapes-1.md#checksumtype) | no |  | The type of the checksum. |
| `Sum` | string | no | length 1..63; pattern `^[a-z0-9](-*[a-z0-9])*$` | The checksum of the model. |

### ChecksumType

- Kind: enum

| Value | Description |
|---|---|
| `SHA1` |  |

### Definition

- Kind: structure
- 

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelHandle` | string | no | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The unique model handle. |
| `S3Url` | string | no | length 0..1024; pattern `^s3://([^/]+)/?(.*)$` | The absolute S3 location of the model. |
| `Checksum` | [Checksum](shapes-1.md#checksum) | no |  | The checksum information of the model. |
| `State` | [ModelState](shapes-1.md#modelstate) | no |  | The desired state of the model. |

### DeploymentModel

- Kind: structure
- 

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelHandle` | string | no | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The unique handle of the model. |
| `ModelName` | string | no | length 4..255; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The name of the model. |
| `ModelVersion` | string | no | length 1..64; pattern `^[a-zA-Z0-9\ \_\.]+$` | The version of the model. |
| `DesiredState` | [ModelState](shapes-1.md#modelstate) | no |  | The desired state of the model. |
| `State` | [ModelState](shapes-1.md#modelstate) | no |  | Returns the current state of the model. |
| `Status` | [DeploymentStatus](shapes-1.md#deploymentstatus) | no |  | Returns the deployment status of the model. |
| `StatusReason` | string | no |  | Returns the error message for the deployment status result. |
| `RollbackFailureReason` | string | no |  | Returns the error message if there is a rollback. |

### DeploymentResult

- Kind: structure
- Information about the result of a deployment on an edge device that is registered with SageMaker Edge Manager.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeploymentName` | string | no | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The name and unique ID of the deployment. |
| `DeploymentStatus` | string | no | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | Returns the bucket error code. |
| `DeploymentStatusMessage` | string | no |  | Returns the detailed error message. |
| `DeploymentStartTime` | timestamp | no |  | The timestamp of when the deployment was started on the agent. |
| `DeploymentEndTime` | timestamp | no |  | The timestamp of when the deployment was ended, and the agent got the deployment results. |
| `DeploymentModels` | list<[DeploymentModel](shapes-1.md#deploymentmodel)> | no |  | Returns a list of models deployed on the agent. |

### DeploymentStatus

- Kind: enum

| Value | Description |
|---|---|
| `SUCCESS` |  |
| `FAIL` |  |

### DeploymentType

- Kind: enum

| Value | Description |
|---|---|
| `Model` |  |

### EdgeDeployment

- Kind: structure
- Information about a deployment on an edge device that is registered with SageMaker Edge Manager.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeploymentName` | string | no | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The name and unique ID of the deployment. |
| `Type` | [DeploymentType](shapes-1.md#deploymenttype) | no |  | The type of the deployment. |
| `FailureHandlingPolicy` | [FailureHandlingPolicy](shapes-1.md#failurehandlingpolicy) | no |  | Determines whether to rollback to previous configuration if deployment fails. |
| `Definitions` | list<[Definition](shapes-1.md#definition)> | no |  | Returns a list of Definition objects. |

### EdgeMetric

- Kind: structure
- Information required for edge device metrics.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Dimension` | string | no | length 1..1000; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9\/])*$` | The dimension of metrics published. |
| `MetricName` | string | no | length 4..100; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | Returns the name of the metric. |
| `Value` | double | no |  | Returns the value of the metric. |
| `Timestamp` | timestamp | no |  | Timestamp of when the metric was requested. |

### FailureHandlingPolicy

- Kind: enum

| Value | Description |
|---|---|
| `ROLLBACK_ON_FAILURE` |  |
| `DO_NOTHING` |  |

### InternalServiceException

- Kind: structure (error, client)
- An internal failure occurred. Try your request again. If the problem persists, contact Amazon Web Services customer support.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### Model

- Kind: structure
- Information about a model deployed on an edge device that is registered with SageMaker Edge Manager.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelName` | string | no | length 4..255; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The name of the model. |
| `ModelVersion` | string | no | length 1..64; pattern `^[a-zA-Z0-9\ \_\.]+$` | The version of the model. |
| `LatestSampleTime` | timestamp | no |  | The timestamp of the last data sample taken. |
| `LatestInference` | timestamp | no |  | The timestamp of the last inference that was made. |
| `ModelMetrics` | list<[EdgeMetric](shapes-1.md#edgemetric)> | no |  | Information required for model metrics. |

### ModelState

- Kind: enum

| Value | Description |
|---|---|
| `DEPLOY` |  |
| `UNDEPLOY` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sagemaker-edge/service/2020-09-23/sagemaker-edge-2020-09-23.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
