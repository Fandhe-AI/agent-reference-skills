---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sagemaker-edge/service/2020-09-23/sagemaker-edge-2020-09-23.json
---

# Amazon Sagemaker Edge Manager operations (sagemaker-edge)

## Signature / Usage

Operations of `sagemaker-edge` (sdkId `Sagemaker Edge`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `GetDeployments`, built from the `smithy.api#http` trait; no values or body.

```http
POST /GetDeployments HTTP/1.1
```

## Options / Props

### `GetDeployments`

- Use to get the active deployments from a device.
- HTTP: `POST /GetDeployments` (success 200)
- CLI: `aws sagemaker-edge get-deployments`
- boto3: `get_deployments` (client `sagemaker-edge`)
- IAM actions: `sagemaker:GetDeployments`

Request (`GetDeploymentsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DeviceName` | string | body | yes | length 1..63; pattern `^[a-zA-Z0-9](-*_*[a-zA-Z0-9])*$` | The unique name of the device you want to get the configuration of active deployments from. |
| `DeviceFleetName` | string | body | yes | length 1..63; pattern `^[a-zA-Z0-9](-*_*[a-zA-Z0-9])*$` | The name of the fleet that the device belongs to. |

Response (`GetDeploymentsResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Deployments` | list<[EdgeDeployment](shapes-1.md#edgedeployment)> | body |  | Returns a list of the configurations of the active deployments on the device. |

Errors: [`InternalServiceException`](shapes-1.md#internalserviceexception)

### `GetDeviceRegistration`

- Use to check if a device is registered with SageMaker Edge Manager.
- HTTP: `POST /GetDeviceRegistration` (success 200)
- CLI: `aws sagemaker-edge get-device-registration`
- boto3: `get_device_registration` (client `sagemaker-edge`)
- IAM actions: `sagemaker:GetDeviceRegistration`

Request (`GetDeviceRegistrationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DeviceName` | string | body | yes | length 1..63; pattern `^[a-zA-Z0-9](-*_*[a-zA-Z0-9])*$` | The unique name of the device you want to get the registration status from. |
| `DeviceFleetName` | string | body | yes | length 1..63; pattern `^[a-zA-Z0-9](-*_*[a-zA-Z0-9])*$` | The name of the fleet that the device belongs to. |

Response (`GetDeviceRegistrationResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DeviceRegistration` | string | body | length 1..1000 | Describes if the device is currently registered with SageMaker Edge Manager. |
| `CacheTTL` | string | body | length 1..1000 | The amount of time, in seconds, that the registration status is stored on the device’s cache before it is refreshed. |

Errors: [`InternalServiceException`](shapes-1.md#internalserviceexception)

### `SendHeartbeat`

- Use to get the current status of devices registered on SageMaker Edge Manager.
- HTTP: `POST /SendHeartbeat` (success 200)
- CLI: `aws sagemaker-edge send-heartbeat`
- boto3: `send_heartbeat` (client `sagemaker-edge`)
- IAM actions: `sagemaker:SendHeartbeat`

Request (`SendHeartbeatRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AgentMetrics` | list<[EdgeMetric](shapes-1.md#edgemetric)> | body | no |  | For internal use. Returns a list of SageMaker Edge Manager agent operating metrics. |
| `Models` | list<[Model](shapes-1.md#model)> | body | no |  | Returns a list of models deployed on the the device. |
| `AgentVersion` | string | body | yes | length 1..64; pattern `^[a-zA-Z0-9\ \_\.]+$` | Returns the version of the agent. |
| `DeviceName` | string | body | yes | length 1..63; pattern `^[a-zA-Z0-9](-*_*[a-zA-Z0-9])*$` | The unique name of the device. |
| `DeviceFleetName` | string | body | yes | length 1..63; pattern `^[a-zA-Z0-9](-*_*[a-zA-Z0-9])*$` | The name of the fleet that the device belongs to. |
| `DeploymentResult` | [DeploymentResult](shapes-1.md#deploymentresult) | body | no |  | Returns the result of a deployment on the device. |

Response: none

Errors: [`InternalServiceException`](shapes-1.md#internalserviceexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sagemaker-edge/service/2020-09-23/sagemaker-edge-2020-09-23.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_sagemaker.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry does not list these actions, but their own entries in the actions table link to the operation's API Reference page. `GetDeployments`: `sagemaker:GetDeployments` (linked to https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_edge_GetDeployments.html) | `GetDeviceRegistration`: `sagemaker:GetDeviceRegistration` (linked to https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_edge_GetDeviceRegistration.html) | `SendHeartbeat`: `sagemaker:SendHeartbeat` (linked to https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_edge_SendHeartbeat.html).
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/sagemaker-edge/2020-09-23/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/sagemaker-edge/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
