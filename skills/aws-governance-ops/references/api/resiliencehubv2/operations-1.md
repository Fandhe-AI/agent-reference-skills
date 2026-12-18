---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/resiliencehubv2/service/2026-02-17/resiliencehubv2-2026-02-17.json
---

# AWS Resilience Hub V2 operations (resiliencehubv2) (part 1/2)

## Signature / Usage

Operations of `resiliencehubv2` (sdkId `resiliencehubv2`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CreateAssertion`, built from the `smithy.api#http` trait; no values or body.

```http
POST /v2/create-assertion HTTP/1.1
```

## Options / Props

### `CreateAssertion`

- Creates a resilience assertion for a service.
- HTTP: `POST /v2/create-assertion`
- CLI: `aws resiliencehubv2 create-assertion`
- boto3: `create_assertion` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:CreateAssertion`

Request (`CreateAssertionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `serviceArn` | string | body | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `text` | string | body | yes | length 1..1000 | The text content of the assertion. |
| `clientToken` | string | body | no | length 1..64; pattern `^[A-Za-z0-9_.-]{1,64}$` |  |

Response (`CreateAssertionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `assertion` | [Assertion](shapes-1.md#assertion) | body |  | The created assertion. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateInputSource`

- Creates an input source for a service.
- HTTP: `POST /v2/create-input-source`
- CLI: `aws resiliencehubv2 create-input-source`
- boto3: `create_input_source` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:CreateInputSource`

Request (`CreateInputSourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `serviceArn` | string | body | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `resourceConfiguration` | [ResourceConfiguration](shapes-1.md#resourceconfiguration) | body | yes |  |  |
| `clientToken` | string | body | no | length 1..64; pattern `^[A-Za-z0-9_.-]{1,64}$` |  |

Response (`CreateInputSourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `serviceArn` | string | body | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `inputSourceId` | string | body | length 1..255; pattern `^\S{1,255}$` | The unique identifier assigned to the created input source. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreatePolicy`

- Creates a resilience policy that defines availability and disaster recovery requirements.
- HTTP: `POST /v2/create-policy`
- CLI: `aws resiliencehubv2 create-policy`
- boto3: `create_policy` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:CreatePolicy`, `resiliencehub:TagResource`

Request (`CreatePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 2..60; pattern `^[A-Za-z0-9][A-Za-z0-9_\-]{1,59}$` |  |
| `description` | string | body | no | length ..615 |  |
| `availabilitySlo` | [AvailabilitySlo](shapes-1.md#availabilityslo) | body | no |  | The availability SLO for the resilience policy. |
| `multiAz` | [MultiAzTargets](shapes-1.md#multiaztargets) | body | no |  | The multi-AZ disaster recovery targets for the resilience policy. |
| `multiRegion` | [MultiRegionTargets](shapes-1.md#multiregiontargets) | body | no |  | The multi-Region disaster recovery targets for the resilience policy. |
| `dataRecovery` | [DataRecoveryTargets](shapes-1.md#datarecoverytargets) | body | no |  | The data recovery targets for the resilience policy. |
| `sharingEnabled` | boolean | body | no |  | Specifies whether cross-account sharing is enabled for the policy. Only a delegated administrator or the management account can enable sharing. |
| `kmsKeyId` | string | body | no | length 1..2048 |  |
| `tags` | map<string, string> | body | no | length 1..50; sensitive |  |
| `clientToken` | string | body | no | length 1..64; pattern `^[A-Za-z0-9_.-]{1,64}$` |  |

Response (`CreatePolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policy` | [Policy](shapes-1.md#policy) | body |  | The created resilience policy. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateReport`

- On-demand report creation. Idempotent — duplicate requests with same clientToken return existing result.
- HTTP: `POST /v2/create-report`
- CLI: `aws resiliencehubv2 create-report`
- boto3: `create_report` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:CreateReport`

Request (`CreateReportRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `serviceArn` | string | body | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `reportType` | [ReportType](shapes-1.md#reporttype) | body | yes |  | The type of report to generate. |
| `clientToken` | string | body | no | length 1..64; pattern `^[A-Za-z0-9_.-]{1,64}$` |  |

Response (`CreateReportResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `reportGenerationResult` | [ReportGenerationResult](shapes-1.md#reportgenerationresult) | body |  | The result of the report generation request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateService`

- Creates a service.
- HTTP: `POST /v2/create-service`
- CLI: `aws resiliencehubv2 create-service`
- boto3: `create_service` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:CreateService`, `resiliencehub:TagResource`, `iam:PassRole`

Request (`CreateServiceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 2..60; pattern `^[A-Za-z0-9][A-Za-z0-9_\-]{1,59}$` |  |
| `description` | string | body | no | length ..615 |  |
| `associatedSystems` | list<[AssociatedSystem](shapes-1.md#associatedsystem)> | body | no | length ..20 | The systems to associate with the service. |
| `policyArn` | string | body | no | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `regions` | list<string> | body | yes | length 1..5 | The Regions where the service operates. |
| `permissionModel` | [PermissionModel](shapes-1.md#permissionmodel) | body | yes |  | The permission model for the service. |
| `dependencyDiscovery` | [DependencyDiscoveryInput](shapes-1.md#dependencydiscoveryinput) | body | no |  |  |
| `reportConfiguration` | [ServiceReportConfiguration](shapes-1.md#servicereportconfiguration) | body | no |  |  |
| `kmsKeyId` | string | body | no | length 1..2048 |  |
| `devOpsAgentConfiguration` | [DevOpsAgentConfiguration](shapes-1.md#devopsagentconfiguration) | body | no |  | The optional DevOps Agent integration configuration to apply to the new service. If you omit this field, the new service has no DevOps Agent integration. |
| `tags` | map<string, string> | body | no | length 1..50; sensitive |  |
| `clientToken` | string | body | no | length 1..64; pattern `^[A-Za-z0-9_.-]{1,64}$` |  |

Response (`CreateServiceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `service` | [Service](shapes-2.md#service) | body |  | The created service. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateServiceFunction`

- Creates a service function within a service.
- HTTP: `POST /v2/create-service-function`
- CLI: `aws resiliencehubv2 create-service-function`
- boto3: `create_service_function` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:CreateServiceFunction`

Request (`CreateServiceFunctionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 2..60; pattern `^[A-Za-z0-9][A-Za-z0-9 _\-]{1,59}$` |  |
| `serviceArn` | string | body | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `description` | string | body | no | length ..500 |  |
| `criticality` | [ServiceFunctionCriticality](shapes-1.md#servicefunctioncriticality) | body | yes |  | The criticality level of the service function. |
| `clientToken` | string | body | no | length 1..64; pattern `^[A-Za-z0-9_.-]{1,64}$` |  |

Response (`CreateServiceFunctionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `serviceFunction` | [ServiceFunction](shapes-1.md#servicefunction) | body |  | The created service function. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateServiceFunctionResources`

- Associates resources with a service function.
- HTTP: `POST /v2/create-service-function-resources`
- CLI: `aws resiliencehubv2 create-service-function-resources`
- boto3: `create_service_function_resources` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:CreateServiceFunctionResources`

Request (`CreateServiceFunctionResourcesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `serviceArn` | string | body | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `serviceFunctionId` | string | body | yes | length 1..255; pattern `^\S{1,255}$` | The identifier of the service function to associate resources with. |
| `resources` | list<string> | body | yes | length 1..100 | The list of resources to associate with the service function. |

Response (`CreateServiceFunctionResourcesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `serviceArn` | string | body | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `serviceFunctionId` | string | body | length 1..255; pattern `^\S{1,255}$` | The identifier of the service function. |
| `resources` | list<string> | body | length 1..100 | The list of resources that were associated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateSystem`

- Creates a system that represents a logical grouping of services.
- HTTP: `POST /v2/create-system`
- CLI: `aws resiliencehubv2 create-system`
- boto3: `create_system` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:CreateSystem`, `resiliencehub:TagResource`

Request (`CreateSystemRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 2..60; pattern `^[A-Za-z0-9][A-Za-z0-9_\-]{1,59}$` |  |
| `description` | string | body | no | length ..500 |  |
| `sharingEnabled` | boolean | body | no |  | Indicates whether cross-account sharing is enabled for the system. |
| `kmsKeyId` | string | body | no | length 1..2048 |  |
| `tags` | map<string, string> | body | no | length 1..50; sensitive |  |
| `clientToken` | string | body | no | length 1..64; pattern `^[A-Za-z0-9_.-]{1,64}$` |  |

Response (`CreateSystemResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `system` | [System](shapes-2.md#system) | body |  | The created system. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateTest`

- Creates a test for a service by configuring a test template. Each service has one test per template.
- HTTP: `POST /v2/create-test`
- CLI: `aws resiliencehubv2 create-test`
- boto3: `create_test` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:CreateTest`, `iam:PassRole`

Request (`CreateTestRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `serviceArn` | string | body | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | The ARN of the service to create the test for. |
| `testTemplateArn` | string | body | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):([0-9]{12}\|aws):[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | The ARN of the test template to configure. |
| `loggingConfiguration` | [LoggingConfiguration](shapes-1.md#loggingconfiguration) | body | no |  | The logging configuration for the test. |
| `stopConditions` | list<[StopCondition](shapes-2.md#stopcondition)> | body | no |  | The stop conditions for the test. |
| `roleName` | string | body | no | length 1..576; pattern `^([A-Za-z0-9_+=,.@\-]+/)*[A-Za-z0-9_+=,.@\-]+$` | The name of the IAM execution role to use when running the test. |
| `parameters` | map<string, list<string>> | body | no | length ..20 | The parameter values for the test. |

Response (`CreateTestResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `test` | [Test](shapes-2.md#test) | body |  | The created test. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateUserJourney`

- Creates a user journey within a system.
- HTTP: `POST /v2/create-user-journey`
- CLI: `aws resiliencehubv2 create-user-journey`
- boto3: `create_user_journey` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:CreateUserJourney`

Request (`CreateUserJourneyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `systemArn` | string | body | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `name` | string | body | yes | length 2..60; pattern `^[A-Za-z0-9][A-Za-z0-9 _\-]{1,59}$` |  |
| `description` | string | body | no | length ..500 |  |
| `policyArn` | string | body | no | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `clientToken` | string | body | no | length 1..64; pattern `^[A-Za-z0-9_.-]{1,64}$` |  |

Response (`CreateUserJourneyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `userJourney` | [UserJourney](shapes-2.md#userjourney) | body |  | The created user journey. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteAssertion`

- Deletes a resilience assertion from a service.
- HTTP: `POST /v2/delete-assertion`
- CLI: `aws resiliencehubv2 delete-assertion`
- boto3: `delete_assertion` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:DeleteAssertion`

Request (`DeleteAssertionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `serviceArn` | string | body | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `assertionId` | string | body | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-5][0-9a-f]{3}-[089ab][0-9a-f]{3}-[0-9a-f]{12}$` | The unique identifier of the assertion to delete. |

Response (`DeleteAssertionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `assertionId` | string | body | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-5][0-9a-f]{3}-[089ab][0-9a-f]{3}-[0-9a-f]{12}$` | The unique identifier of the deleted assertion. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteInputSource`

- Deletes an input source.
- HTTP: `POST /v2/delete-input-source`
- CLI: `aws resiliencehubv2 delete-input-source`
- boto3: `delete_input_source` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:DeleteInputSource`

Request (`DeleteInputSourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `serviceArn` | string | body | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `inputSourceId` | string | body | yes | length 1..255; pattern `^\S{1,255}$` | The identifier of the input source to delete. |

Response (`DeleteInputSourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `serviceArn` | string | body | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `inputSourceId` | string | body | length 1..255; pattern `^\S{1,255}$` | The identifier of the deleted input source. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeletePolicy`

- Deletes a resilience policy.
- HTTP: `POST /v2/delete-policy`
- CLI: `aws resiliencehubv2 delete-policy`
- boto3: `delete_policy` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:DeletePolicy`

Request (`DeletePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `policyArn` | string | body | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |

Response (`DeletePolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policyArn` | string | body | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteService`

- Deletes a service.
- HTTP: `POST /v2/delete-service`
- CLI: `aws resiliencehubv2 delete-service`
- boto3: `delete_service` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:DeleteService`

Request (`DeleteServiceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `serviceArn` | string | body | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |

Response (`DeleteServiceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `serviceArn` | string | body | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteServiceFunction`

- Deletes a service function.
- HTTP: `POST /v2/delete-function`
- CLI: `aws resiliencehubv2 delete-service-function`
- boto3: `delete_service_function` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:DeleteServiceFunction`

Request (`DeleteServiceFunctionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `serviceArn` | string | body | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `serviceFunctionId` | string | body | yes | length 1..255; pattern `^\S{1,255}$` | The identifier of the service function to delete. |

Response (`DeleteServiceFunctionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `serviceFunctionId` | string | body | length 1..255; pattern `^\S{1,255}$` | The identifier of the deleted service function. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteServiceFunctionResources`

- Removes resources from a service function.
- HTTP: `POST /v2/delete-service-function-resources`
- CLI: `aws resiliencehubv2 delete-service-function-resources`
- boto3: `delete_service_function_resources` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:DeleteServiceFunctionResources`

Request (`DeleteServiceFunctionResourcesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `serviceArn` | string | body | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `serviceFunctionId` | string | body | yes | length 1..255; pattern `^\S{1,255}$` | The identifier of the service function to remove resources from. |
| `resources` | list<string> | body | yes | length 1..100 | The list of resources to remove from the service function. |

Response (`DeleteServiceFunctionResourcesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `serviceArn` | string | body | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `serviceFunctionId` | string | body | length 1..255; pattern `^\S{1,255}$` | The identifier of the service function. |
| `resources` | list<string> | body | length 1..100 | The list of resources that were removed. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteSystem`

- Deletes a system.
- HTTP: `POST /v2/delete-system`
- CLI: `aws resiliencehubv2 delete-system`
- boto3: `delete_system` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:DeleteSystem`

Request (`DeleteSystemRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `systemArn` | string | body | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |

Response (`DeleteSystemResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `systemArn` | string | body | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteTest`

- Deletes a test.
- HTTP: `POST /v2/delete-test`
- CLI: `aws resiliencehubv2 delete-test`
- boto3: `delete_test` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:DeleteTest`

Request (`DeleteTestRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `testId` | string | body | yes | length 1.. | The identifier of the test to delete. |
| `serviceArn` | string | body | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | The ARN of the service the test belongs to. |

Response (`DeleteTestResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `testId` | string | body | length 1.. | The identifier of the deleted test. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteTestSources`

- Removes monitoring sources from a test. The operation is transactional and idempotent — removing a source that is not attached is a no-op.
- HTTP: `POST /v2/delete-test-sources`
- CLI: `aws resiliencehubv2 delete-test-sources`
- boto3: `delete_test_sources` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:DeleteTestSources`

Request (`DeleteTestSourcesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `testId` | string | body | yes | length 1.. | The identifier of the test to remove sources from. |
| `serviceArn` | string | body | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | The ARN of the service the test belongs to. |
| `testSources` | list<[TestSourceInput](shapes-2.md#testsourceinput)> | body | yes | length 1..5 | The monitoring sources to remove. |

Response (`DeleteTestSourcesResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteUserJourney`

- Deletes a user journey.
- HTTP: `POST /v2/delete-user-journey`
- CLI: `aws resiliencehubv2 delete-user-journey`
- boto3: `delete_user_journey` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:DeleteUserJourney`

Request (`DeleteUserJourneyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `systemArn` | string | body | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `userJourneyId` | string | body | yes | length 1..255; pattern `^\S{1,255}$` | The identifier of the user journey to delete. |

Response (`DeleteUserJourneyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `userJourneyId` | string | body | length 1..255; pattern `^\S{1,255}$` | The identifier of the deleted user journey. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetDependencyInsights`

- Retrieves the dependency insights generated for a service. The response reports the current generation status; insights are populated once generation has completed. If generation failed, the response includes an error code, whose possible values are listed under the response's errorCode field, and a message describing the cause. To use this operation, you must have the `resiliencehub:GetDependencyInsights` permission on the service.
- HTTP: `GET /v2/get-dependency-insights`
- CLI: `aws resiliencehubv2 get-dependency-insights`
- boto3: `get_dependency_insights` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:GetDependencyInsights`
- Read-only

Request (`GetDependencyInsightsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `serviceArn` | string | query `serviceArn` | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |

Response (`GetDependencyInsightsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `overview` | string | body | length ..4096 | A summary of the dependency insights for the service. This field is not returned until the status is COMPLETED. |
| `insights` | list<[DependencyInsight](shapes-1.md#dependencyinsight)> | body | length ..5 | The list of dependency insights generated for the service. This field is not returned until the status is COMPLETED. |
| `status` | [DependencyInsightsStatus](shapes-1.md#dependencyinsightsstatus) | body |  | The status of the dependency insights generation. Valid values:<br>- IN_PROGRESS - Insights generation is in progress.<br>- COMPLETED - Insights generation completed successfully.<br>- FAILED - Insights generation failed. See errorCode and errorMessage for details. |
| `createdAt` | timestamp | body |  | The timestamp when the dependency insights were generated. |
| `errorCode` | [DependencyInsightsErrorCode](shapes-1.md#dependencyinsightserrorcode) | body |  | The error code returned when insights generation failed. Valid values:<br>- INSUFFICIENT_DATA - There was not enough dependency data to generate insights.<br>- LLM_GENERATION_FAILED - The insights could not be generated.<br>- INTERNAL_ERROR - An internal error occurred while generating insights. |
| `errorMessage` | string | body | length ..1024 | A message describing why insights generation failed. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetFailureModeFinding`

- Retrieves a finding by findingId.
- HTTP: `GET /v2/get-failure-mode-finding`
- CLI: `aws resiliencehubv2 get-failure-mode-finding`
- boto3: `get_failure_mode_finding` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:GetFailureModeFinding`
- Read-only

Request (`GetFailureModeFindingRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `findingId` | string | query `findingId` | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-5][0-9a-f]{3}-[089ab][0-9a-f]{3}-[0-9a-f]{12}$` | The unique identifier of the finding to retrieve. |
| `serviceArn` | string | query `serviceArn` | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |

Response (`GetFailureModeFindingResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `finding` | [Finding](shapes-2.md#finding) | body |  | The requested finding. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetPolicy`

- Retrieves a resilience policy by ARN.
- HTTP: `GET /v2/get-policy`
- CLI: `aws resiliencehubv2 get-policy`
- boto3: `get_policy` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:GetPolicy`
- Read-only

Request (`GetPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `policyArn` | string | query `policyArn` | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |

Response (`GetPolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policy` | [Policy](shapes-1.md#policy) | body |  | The requested resilience policy. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetService`

- Retrieves a service by ARN.
- HTTP: `GET /v2/get-service`
- CLI: `aws resiliencehubv2 get-service`
- boto3: `get_service` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:GetService`
- Read-only

Request (`GetServiceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `serviceArn` | string | query `serviceArn` | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |

Response (`GetServiceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `service` | [Service](shapes-2.md#service) | body |  | The requested service. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetSystem`

- Retrieves a system by ARN.
- HTTP: `GET /v2/get-system`
- CLI: `aws resiliencehubv2 get-system`
- boto3: `get_system` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:GetSystem`
- Read-only

Request (`GetSystemRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `systemArn` | string | query `systemArn` | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |

Response (`GetSystemResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `system` | [System](shapes-2.md#system) | body |  | The requested system. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetTest`

- Retrieves a test by ID.
- HTTP: `GET /v2/get-test`
- CLI: `aws resiliencehubv2 get-test`
- boto3: `get_test` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:GetTest`
- Read-only

Request (`GetTestRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `testId` | string | query `testId` | yes | length 1.. | The identifier of the test to retrieve. |
| `serviceArn` | string | query `serviceArn` | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | The ARN of the service the test belongs to. |

Response (`GetTestResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `test` | [Test](shapes-2.md#test) | body |  | The requested test. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetTestRun`

- Retrieves a test run by ID, including its status, results, and the configuration snapshotted when the run started.
- HTTP: `GET /v2/get-test-run`
- CLI: `aws resiliencehubv2 get-test-run`
- boto3: `get_test_run` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:GetTestRun`
- Read-only

Request (`GetTestRunRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `testRunId` | string | query `testRunId` | yes | length 1.. | The identifier of the test run to retrieve. |
| `serviceArn` | string | query `serviceArn` | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | The ARN of the service the test run belongs to. |

Response (`GetTestRunResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `testRun` | [TestRun](shapes-2.md#testrun) | body |  | The requested test run. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetTestTemplate`

- Retrieves a resilience test template by ARN, including the parameters it accepts and the fault actions it runs.
- HTTP: `GET /v2/get-test-template`
- CLI: `aws resiliencehubv2 get-test-template`
- boto3: `get_test_template` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:GetTestTemplate`
- Read-only

Request (`GetTestTemplateRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `testTemplateArn` | string | query `testTemplateArn` | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):([0-9]{12}\|aws):[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | The ARN of the test template to retrieve. |

Response (`GetTestTemplateResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `testTemplate` | [TestTemplate](shapes-2.md#testtemplate) | body |  | The requested test template. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetUserJourney`

- Retrieves a user journey.
- HTTP: `GET /v2/get-user-journey`
- CLI: `aws resiliencehubv2 get-user-journey`
- boto3: `get_user_journey` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:GetUserJourney`
- Read-only

Request (`GetUserJourneyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `systemArn` | string | query `systemArn` | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `userJourneyId` | string | query `userJourneyId` | yes | length 1..255; pattern `^\S{1,255}$` | The identifier of the user journey to retrieve. |

Response (`GetUserJourneyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `userJourney` | [UserJourney](shapes-2.md#userjourney) | body |  | The requested user journey. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `ImportApp`

- Imports a V1 app into the V2 resource model, creating a service with the same name.
- HTTP: `POST /v2/import-app`
- CLI: `aws resiliencehubv2 import-app`
- boto3: `import_app` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:ImportApp`, `resiliencehub:TagResource`

Request (`ImportAppRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `v1AppArn` | string | body | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `policyArn` | string | body | no | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `kmsKeyId` | string | body | no | length 1..2048 |  |
| `skipManuallyAddedResources` | boolean | body | no |  | Whether to skip manually added resources during import. |
| `associatedSystems` | list<[AssociatedSystem](shapes-1.md#associatedsystem)> | body | no | length ..20 | The systems to associate with the imported service. |
| `tags` | map<string, string> | body | no | length 1..50; sensitive |  |
| `clientToken` | string | body | no | length 1..64; pattern `^[A-Za-z0-9_.-]{1,64}$` |  |

Response (`ImportAppResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `service` | [Service](shapes-2.md#service) | body |  | The imported service. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-2.md#validationexception)

### `ImportPolicy`

- Imports a V1 policy into V2, mapping RTO/RPO values from V1 scenarios.
- HTTP: `POST /v2/import-policy`
- CLI: `aws resiliencehubv2 import-policy`
- boto3: `import_policy` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:ImportPolicy`, `resiliencehub:TagResource`

Request (`ImportPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `v1PolicyArn` | string | body | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `kmsKeyId` | string | body | no | length 1..2048 |  |
| `availabilitySlo` | [AvailabilitySlo](shapes-1.md#availabilityslo) | body | no |  | The availability SLO to set on the imported policy. |
| `multiAzDisasterRecoveryApproach` | [MultiAzDisasterRecoveryApproach](shapes-1.md#multiazdisasterrecoveryapproach) | body | no |  | The multi-AZ disaster recovery approach for the imported policy. |
| `multiRegionDisasterRecoveryApproach` | [MultiRegionDisasterRecoveryApproach](shapes-1.md#multiregiondisasterrecoveryapproach) | body | no |  | The multi-Region disaster recovery approach for the imported policy. |
| `tags` | map<string, string> | body | no | length 1..50; sensitive |  |
| `clientToken` | string | body | no | length 1..64; pattern `^[A-Za-z0-9_.-]{1,64}$` |  |

Response (`ImportPolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policy` | [Policy](shapes-1.md#policy) | body |  | The imported policy. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListAssertions`

- Lists resilience assertions for a service.
- HTTP: `GET /v2/list-assertions`
- CLI: `aws resiliencehubv2 list-assertions`
- boto3: `list_assertions` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:ListAssertions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `assertions`
- Read-only

Request (`ListAssertionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `serviceArn` | string | query `serviceArn` | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `source` | [AssertionSource](shapes-1.md#assertionsource) | query `source` | no |  | Filter assertions by source type. |
| `maxResults` | integer | query `maxResults` | no | range 1..100; model default `100` |  |
| `nextToken` | string | query `nextToken` | no | length 1..2000; pattern `^\S{1,2000}$` |  |

Response (`ListAssertionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `assertions` | list<[Assertion](shapes-1.md#assertion)> | body |  | The list of assertions. |
| `nextToken` | string | body | length 1..2000; pattern `^\S{1,2000}$` |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListDependencies`

- Lists dependencies discovered for services.
- HTTP: `GET /v2/list-dependencies`
- CLI: `aws resiliencehubv2 list-dependencies`
- boto3: `list_dependencies` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:ListDependencies`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `dependencySummaries`
- Read-only

Request (`ListDependenciesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `serviceArn` | string | query `serviceArn` | no | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `queryRangeStartTime` | timestamp | query `queryRangeStartTime` | no |  | The start time for the dependency query range. |
| `queryRangeEndTime` | timestamp | query `queryRangeEndTime` | no |  | The end time for the dependency query range. |
| `queryRangeGranularity` | [QueryGranularity](shapes-1.md#querygranularity) | query `queryRangeGranularity` | no |  | The granularity for the dependency query range. |
| `maxResults` | integer | query `maxResults` | no | range 1..100; model default `100` |  |
| `nextToken` | string | query `nextToken` | no | length 1..2000; pattern `^\S{1,2000}$` |  |

Response (`ListDependenciesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `dependencySummaries` | list<[DependencySummary](shapes-1.md#dependencysummary)> | body |  | The list of dependency summaries. |
| `nextToken` | string | body | length 1..2000; pattern `^\S{1,2000}$` |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListFailureModeAssessments`

- Lists failure mode assessments.
- HTTP: `GET /v2/list-failure-mode-assessments`
- CLI: `aws resiliencehubv2 list-failure-mode-assessments`
- boto3: `list_failure_mode_assessments` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:ListFailureModeAssessments`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `assessmentSummaries`
- Read-only

Request (`ListFailureModeAssessmentsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `serviceArn` | string | query `serviceArn` | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `assessmentStatuses` | list<[AssessmentStatus](shapes-1.md#assessmentstatus)> | query `assessmentStatuses` | no | length ..5 | Specifies the assessment statuses to include in the results. |
| `startedAfter` | timestamp | query `startedAfter` | no |  | Specifies that only assessments that started at or after this timestamp appear in the results. |
| `endedBefore` | timestamp | query `endedBefore` | no |  | Specifies that only assessments that ended at or before this timestamp appear in the results. |
| `sortBy` | [AssessmentSortField](shapes-1.md#assessmentsortfield) | query `sortBy` | no |  | The field to use for sorting failure mode assessments. |
| `sortOrder` | [SortOrder](shapes-2.md#sortorder) | query `sortOrder` | no |  | The sort order for results. |
| `maxResults` | integer | query `maxResults` | no | range 1..100; model default `100` |  |
| `nextToken` | string | query `nextToken` | no | length 1..2000; pattern `^\S{1,2000}$` |  |

Response (`ListFailureModeAssessmentsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `assessmentSummaries` | list<[AssessmentSummary](shapes-1.md#assessmentsummary)> | body |  | The list of assessment summaries. |
| `nextToken` | string | body | length 1..2000; pattern `^\S{1,2000}$` |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListFailureModeFindings`

- List findings.
- HTTP: `GET /v2/list-failure-mode-findings`
- CLI: `aws resiliencehubv2 list-failure-mode-findings`
- boto3: `list_failure_mode_findings` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:ListFailureModeFindings`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `findingsSummary`
- Read-only

Request (`ListFailureModeFindingsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `serviceArn` | string | query `serviceArn` | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `severity` | [FindingSeverity](shapes-1.md#findingseverity) | query `severity` | no |  | Filter findings by severity. |
| `failureCategory` | [FailureCategory](shapes-1.md#failurecategory) | query `failureCategory` | no |  | Filter findings by failure category. |
| `status` | [FindingStatus](shapes-1.md#findingstatus) | query `status` | no |  | Filter findings by status. |
| `maxResults` | integer | query `maxResults` | no | range 1..100; model default `100` |  |
| `nextToken` | string | query `nextToken` | no | length 1..2000; pattern `^\S{1,2000}$` |  |

Response (`ListFailureModeFindingsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `findingsSummary` | list<[FindingSummary](shapes-1.md#findingsummary)> | body |  | The list of finding summaries. |
| `nextToken` | string | body | length 1..2000; pattern `^\S{1,2000}$` |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListInputSources`

- Lists input sources for a service.
- HTTP: `GET /v2/list-input-sources`
- CLI: `aws resiliencehubv2 list-input-sources`
- boto3: `list_input_sources` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:ListInputSources`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `inputSourceSummaries`
- Read-only

Request (`ListInputSourcesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `serviceArn` | string | query `serviceArn` | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `type` | [InputSourceType](shapes-1.md#inputsourcetype) | query `type` | no |  | Filter input sources by type. |
| `maxResults` | integer | query `maxResults` | no | range 1..100; model default `100` |  |
| `nextToken` | string | query `nextToken` | no | length 1..2000; pattern `^\S{1,2000}$` |  |

Response (`ListInputSourcesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `inputSourceSummaries` | list<[InputSourceSummary](shapes-1.md#inputsourcesummary)> | body |  | The list of input source summaries. |
| `nextToken` | string | body | length 1..2000; pattern `^\S{1,2000}$` |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListPolicies`

- Lists resilience policies.
- HTTP: `GET /v2/list-policies`
- CLI: `aws resiliencehubv2 list-policies`
- boto3: `list_policies` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:ListPolicies`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `policySummaries`
- Read-only

Request (`ListPoliciesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accountId` | string | query `accountId` | no | length 12..12; pattern `^[0-9]{12}$` | The identifier of the account that owns the policies to include in the results. |
| `maxResults` | integer | query `maxResults` | no | range 1..100; model default `100` |  |
| `nextToken` | string | query `nextToken` | no | length 1..2000; pattern `^\S{1,2000}$` |  |

Response (`ListPoliciesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policySummaries` | list<[PolicySummary](shapes-1.md#policysummary)> | body |  | The list of policy summaries. |
| `nextToken` | string | body | length 1..2000; pattern `^\S{1,2000}$` |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListPolicyEvents`

- Lists events for a resilience policy, including services that started or stopped using it, changes to cross-account sharing, and deletion of the policy.
- HTTP: `GET /v2/list-policy-events`
- CLI: `aws resiliencehubv2 list-policy-events`
- boto3: `list_policy_events` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:ListPolicyEvents`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `events`
- Read-only

Request (`ListPolicyEventsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `policyArn` | string | query `policyArn` | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `eventTypes` | list<[PolicyEventType](shapes-1.md#policyeventtype)> | query `eventTypes` | no | length ..4 | The type of events to include in the results. |
| `startTime` | timestamp | query `startTime` | no |  | The start time for filtering events. |
| `endTime` | timestamp | query `endTime` | no |  | The end time for filtering events. |
| `maxResults` | integer | query `maxResults` | no | range 1..100; model default `100` |  |
| `nextToken` | string | query `nextToken` | no | length 1..2000; pattern `^\S{1,2000}$` |  |

Response (`ListPolicyEventsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `events` | list<[PolicyEvent](shapes-1.md#policyevent)> | body |  | The list of policy events. |
| `nextToken` | string | body | length 1..2000; pattern `^\S{1,2000}$` |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListReports`

- List reports for a service, or all reports owned by the account if serviceArn is not provided.
- HTTP: `GET /v2/list-reports`
- CLI: `aws resiliencehubv2 list-reports`
- boto3: `list_reports` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:ListReports`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `reportGenerationResults`
- Read-only

Request (`ListReportsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `serviceArn` | string | query `serviceArn` | no | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | Optional. If not provided, lists all reports owned by the account. |
| `reportType` | [ReportType](shapes-1.md#reporttype) | query `reportType` | no |  | Filter reports by type. |
| `testRunId` | string | query `testRunId` | no | length 1.. |  |
| `maxResults` | integer | query `maxResults` | no | range 1..100; model default `100` |  |
| `nextToken` | string | query `nextToken` | no | length 1..2000; pattern `^\S{1,2000}$` |  |

Response (`ListReportsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `reportGenerationResults` | list<[ReportGenerationResult](shapes-1.md#reportgenerationresult)> | body |  | The list of report generation results. |
| `nextToken` | string | body | length 1..2000; pattern `^\S{1,2000}$` |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListResolvedTestRunTargetResources`

- Lists the AWS resources that AWS Fault Injection Service (AWS FIS) resolved as targets for a test run.
- HTTP: `GET /v2/test-runs/{testRunId}/resolved-target-resources`
- CLI: `aws resiliencehubv2 list-resolved-test-run-target-resources`
- boto3: `list_resolved_test_run_target_resources` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:ListResolvedTestRunTargetResources`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `resolvedTargetResources`
- Read-only

Request (`ListResolvedTestRunTargetResourcesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `testRunId` | string | uri | yes | length 1.. | The identifier of the test run to list resolved target resources for. |
| `serviceArn` | string | query `serviceArn` | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | The ARN of the service the test run belongs to. |
| `maxResults` | integer | query `maxResults` | no | range 1..100; model default `100` |  |
| `nextToken` | string | query `nextToken` | no | length 1..2000; pattern `^\S{1,2000}$` |  |

Response (`ListResolvedTestRunTargetResourcesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `resolvedTargetResources` | list<[ResolvedTargetResource](shapes-1.md#resolvedtargetresource)> | body | length ..100 | The list of resolved target resources. |
| `nextToken` | string | body | length 1..2000; pattern `^\S{1,2000}$` |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListResources`

- List resources.
- HTTP: `GET /v2/list-resources`
- CLI: `aws resiliencehubv2 list-resources`
- boto3: `list_resources` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:ListResources`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `serviceResources`
- Read-only

Request (`ListResourcesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `serviceArn` | string | query `serviceArn` | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `serviceFunctionId` | string | query `serviceFunctionId` | no | length 1..255; pattern `^\S{1,255}$` | Filter resources by service function identifier. |
| `awsRegion` | string | query `awsRegion` | no | length 6..; pattern `^[a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]$` | Filter resources by AWS Region. |
| `resourceTypes` | list<string> | query `resourceTypes` | no | length 1..5 | The CloudFormation resource types to include in the response. |
| `billable` | boolean | query `billable` | no | model default `true` | Specifies whether to filter non-billable resources. When true (the default), the operation returns only billable resources. |
| `maxResults` | integer | query `maxResults` | no | range 1..100; model default `100` |  |
| `nextToken` | string | query `nextToken` | no | length 1..2000; pattern `^\S{1,2000}$` |  |

Response (`ListResourcesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `serviceFunctionId` | string | body | length 1..255; pattern `^\S{1,255}$` | The service function identifier for the returned resources. |
| `serviceResources` | list<[ServiceResource](shapes-1.md#serviceresource)> | body |  | The list of service resources. |
| `nextToken` | string | body | length 1..2000; pattern `^\S{1,2000}$` |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListServiceEvents`

- Lists events for a service.
- HTTP: `GET /v2/list-service-events`
- CLI: `aws resiliencehubv2 list-service-events`
- boto3: `list_service_events` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:ListServiceEvents`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `events`
- Read-only

Request (`ListServiceEventsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `serviceArn` | string | query `serviceArn` | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `eventTypes` | list<[ServiceEventType](shapes-1.md#serviceeventtype)> | query `eventTypes` | no |  | The type of events to include in the results. |
| `startTime` | timestamp | query `startTime` | no |  | The start time for filtering events. |
| `endTime` | timestamp | query `endTime` | no |  | The end time for filtering events. |
| `maxResults` | integer | query `maxResults` | no | range 1..100; model default `100` |  |
| `nextToken` | string | query `nextToken` | no | length 1..2000; pattern `^\S{1,2000}$` |  |

Response (`ListServiceEventsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `events` | list<[ServiceEvent](shapes-2.md#serviceevent)> | body |  | The list of service events. |
| `nextToken` | string | body | length 1..2000; pattern `^\S{1,2000}$` |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListServiceFunctions`

- Lists service functions for a service.
- HTTP: `GET /v2/list-functions`
- CLI: `aws resiliencehubv2 list-service-functions`
- boto3: `list_service_functions` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:ListServiceFunctions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `serviceFunctions`
- Read-only

Request (`ListServiceFunctionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `serviceArn` | string | query `serviceArn` | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `maxResults` | integer | query `maxResults` | no | range 1..100; model default `100` |  |
| `nextToken` | string | query `nextToken` | no | length 1..2000; pattern `^\S{1,2000}$` |  |

Response (`ListServiceFunctionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `serviceFunctions` | list<[ServiceFunction](shapes-1.md#servicefunction)> | body |  | The list of service functions. |
| `nextToken` | string | body | length 1..2000; pattern `^\S{1,2000}$` |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListServiceTopologyEdges`

- Lists topology edges for a service.
- HTTP: `GET /v2/list-service-topology-edges`
- CLI: `aws resiliencehubv2 list-service-topology-edges`
- boto3: `list_service_topology_edges` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:ListServiceTopologyEdges`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `serviceTopologyEdgeSummaries`
- Read-only

Request (`ListServiceTopologyEdgesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `serviceArn` | string | query `serviceArn` | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `maxResults` | integer | query `maxResults` | no | range 1..100; model default `100` |  |
| `nextToken` | string | query `nextToken` | no | length 1..2000; pattern `^\S{1,2000}$` |  |

Response (`ListServiceTopologyEdgesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `serviceTopologyEdgeSummaries` | list<[ServiceTopologyEdgeSummary](shapes-2.md#servicetopologyedgesummary)> | body |  | The list of service topology edge summaries. |
| `nextToken` | string | body | length 1..2000; pattern `^\S{1,2000}$` |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListServices`

- Lists services.
- HTTP: `GET /v2/list-services`
- CLI: `aws resiliencehubv2 list-services`
- boto3: `list_services` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:ListServices`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `serviceSummaries`
- Read-only

Request (`ListServicesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `systemArn` | string | query `systemArn` | no | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `userJourneyId` | string | query `userJourneyId` | no | length 1..255; pattern `^\S{1,255}$` | Filter services by user journey identifier. |
| `ouId` | string | query `ouId` | no | length 16..68; pattern `^ou-[a-z0-9]{4,32}-[a-z0-9]{8,32}$` | Filter services by organizational unit (OU) identifier. |
| `accountId` | string | query `accountId` | no | length 12..12; pattern `^[0-9]{12}$` | Filter services by AWS account ID. |
| `assessmentStatus` | [AssessmentStatus](shapes-1.md#assessmentstatus) | query `assessmentStatus` | no |  | Filter services by assessment status. |
| `policyArn` | string | query `policyArn` | no | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `maxResults` | integer | query `maxResults` | no | range 1..100; model default `100` |  |
| `nextToken` | string | query `nextToken` | no | length 1..2000; pattern `^\S{1,2000}$` |  |

Response (`ListServicesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `serviceSummaries` | list<[ServiceSummary](shapes-1.md#servicesummary)> | body |  | The list of service summaries. |
| `nextToken` | string | body | length 1..2000; pattern `^\S{1,2000}$` |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListSystemEvents`

- Lists events for a system.
- HTTP: `GET /v2/list-system-events`
- CLI: `aws resiliencehubv2 list-system-events`
- boto3: `list_system_events` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:ListSystemEvents`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `events`
- Read-only

Request (`ListSystemEventsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `systemArn` | string | query `systemArn` | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |
| `eventTypes` | list<[SystemEventType](shapes-2.md#systemeventtype)> | query `eventTypes` | no |  | The type of events to include in the results. |
| `startTime` | timestamp | query `startTime` | no |  | The start time for filtering events. |
| `endTime` | timestamp | query `endTime` | no |  | The end time for filtering events. |
| `maxResults` | integer | query `maxResults` | no | range 1..100; model default `100` |  |
| `nextToken` | string | query `nextToken` | no | length 1..2000; pattern `^\S{1,2000}$` |  |

Response (`ListSystemEventsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `events` | list<[SystemEvent](shapes-2.md#systemevent)> | body |  | The list of system events. |
| `nextToken` | string | body | length 1..2000; pattern `^\S{1,2000}$` |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListSystems`

- Lists systems.
- HTTP: `GET /v2/list-systems`
- CLI: `aws resiliencehubv2 list-systems`
- boto3: `list_systems` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:ListSystems`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `systemSummaries`
- Read-only

Request (`ListSystemsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ouId` | string | query `ouId` | no | length 16..68; pattern `^ou-[a-z0-9]{4,32}-[a-z0-9]{8,32}$` | Filter systems by organizational unit (OU) identifier. |
| `maxResults` | integer | query `maxResults` | no | range 1..100; model default `100` |  |
| `nextToken` | string | query `nextToken` | no | length 1..2000; pattern `^\S{1,2000}$` |  |

Response (`ListSystemsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `systemSummaries` | list<[SystemSummary](shapes-2.md#systemsummary)> | body |  | The list of system summaries. |
| `nextToken` | string | body | length 1..2000; pattern `^\S{1,2000}$` |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListTagsForResource`

- Lists the tags for a resource.
- HTTP: `GET /v2/tags/{resourceArn}` (success 200)
- CLI: `aws resiliencehubv2 list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` |  |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tags` | map<string, string> | body | length 1..50; sensitive |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListTestRunDependencies`

- Lists the dependencies that a test run blocked. Each dependency reflects the discovered classification captured when the run started, so results do not change if a dependency is reclassified after the run.
- HTTP: `GET /v2/test-runs/{testRunId}/dependencies`
- CLI: `aws resiliencehubv2 list-test-run-dependencies`
- boto3: `list_test_run_dependencies` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:ListTestRunDependencies`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `dependencies`
- Read-only

Request (`ListTestRunDependenciesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `testRunId` | string | uri | yes | length 1.. | The identifier of the test run to list dependencies for. |
| `serviceArn` | string | query `serviceArn` | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | The ARN of the service the test run belongs to. |
| `maxResults` | integer | query `maxResults` | no | range 1..100; model default `100` |  |
| `nextToken` | string | query `nextToken` | no | length 1..2000; pattern `^\S{1,2000}$` |  |

Response (`ListTestRunDependenciesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `dependencies` | list<[TestRunDependencySummary](shapes-2.md#testrundependencysummary)> | body | length ..100 | The list of dependencies the test run blocked. |
| `nextToken` | string | body | length 1..2000; pattern `^\S{1,2000}$` |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListTestRunEvents`

- Lists the events in a test run's timeline.
- HTTP: `GET /v2/test-runs/{testRunId}/events`
- CLI: `aws resiliencehubv2 list-test-run-events`
- boto3: `list_test_run_events` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:ListTestRunEvents`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `events`
- Read-only

Request (`ListTestRunEventsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `testRunId` | string | uri | yes | length 1.. | The identifier of the test run to list events for. |
| `serviceArn` | string | query `serviceArn` | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | The ARN of the service the test run belongs to. |
| `startedAt` | timestamp | query `startedAt` | no |  | Return events at or after this timestamp. |
| `endedAt` | timestamp | query `endedAt` | no |  | Return events at or before this timestamp. |
| `maxResults` | integer | query `maxResults` | no | range 1..100; model default `100` |  |
| `nextToken` | string | query `nextToken` | no | length 1..2000; pattern `^\S{1,2000}$` |  |

Response (`ListTestRunEventsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `events` | list<[TestRunEvent](shapes-2.md#testrunevent)> | body | length ..100 | The list of test run events. |
| `nextToken` | string | body | length 1..2000; pattern `^\S{1,2000}$` |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListTestRunSourceEvents`

- Lists the state-change events observed for a test run monitoring source. Events are returned for one source per call, in chronological order.
- HTTP: `GET /v2/test-runs/{testRunId}/source-events`
- CLI: `aws resiliencehubv2 list-test-run-source-events`
- boto3: `list_test_run_source_events` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:ListTestRunSourceEvents`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `testRunSourceEvents`
- Read-only

Request (`ListTestRunSourceEventsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `testRunId` | string | uri | yes | length 1.. | The identifier of the test run to list source events for. |
| `serviceArn` | string | query `serviceArn` | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | The ARN of the service the test run belongs to. |
| `sourceArn` | string | query `sourceArn` | yes | length 31..1024; pattern `^arn:aws[a-zA-Z-]*:[a-z][a-z0-9-]*:[a-z]{2}(-[a-z]+)+-\d{1}:\d{12}:.+$` | The ARN of the monitoring source to list events for, such as the ARN of a CloudWatch alarm. If the source was not monitored during the test run, the response is an empty list. |
| `maxResults` | integer | query `maxResults` | no | range 1..100; model default `100` |  |
| `nextToken` | string | query `nextToken` | no | length 1..2000; pattern `^\S{1,2000}$` |  |

Response (`ListTestRunSourceEventsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `testRunSourceEvents` | list<[TestRunSourceEvent](shapes-2.md#testrunsourceevent)> | body | length ..100 | The list of source events, in chronological order. |
| `nextToken` | string | body | length 1..2000; pattern `^\S{1,2000}$` |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListTestRunSources`

- Lists the monitoring source snapshots captured for a test run, optionally filtered by type.
- HTTP: `GET /v2/test-runs/{testRunId}/sources`
- CLI: `aws resiliencehubv2 list-test-run-sources`
- boto3: `list_test_run_sources` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:ListTestRunSources`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `testRunSources`
- Read-only

Request (`ListTestRunSourcesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `testRunId` | string | uri | yes | length 1.. | The identifier of the test run to list sources for. |
| `serviceArn` | string | query `serviceArn` | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | The ARN of the service the test run belongs to. |
| `type` | [TestRunSourceType](shapes-2.md#testrunsourcetype) | query `type` | no |  | Filter sources by type. |
| `maxResults` | integer | query `maxResults` | no | range 1..100; model default `100` |  |
| `nextToken` | string | query `nextToken` | no | length 1..2000; pattern `^\S{1,2000}$` |  |

Response (`ListTestRunSourcesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `testRunSources` | list<[TestRunSourceSummary](shapes-2.md#testrunsourcesummary)> | body | length ..25 | The list of monitoring source snapshots. |
| `nextToken` | string | body | length 1..2000; pattern `^\S{1,2000}$` |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListTestRuns`

- Lists the runs of a test, or all test runs for a service.
- HTTP: `GET /v2/list-test-runs`
- CLI: `aws resiliencehubv2 list-test-runs`
- boto3: `list_test_runs` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:ListTestRuns`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `testRuns`
- Read-only

Request (`ListTestRunsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `serviceArn` | string | query `serviceArn` | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | The ARN of the service to list test runs for. |
| `testId` | string | query `testId` | no | length 1.. | Filter test runs by test identifier. |
| `maxResults` | integer | query `maxResults` | no | range 1..100; model default `100` |  |
| `nextToken` | string | query `nextToken` | no | length 1..2000; pattern `^\S{1,2000}$` |  |

Response (`ListTestRunsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `testRuns` | list<[TestRunSummary](shapes-2.md#testrunsummary)> | body |  | The list of test run summaries. |
| `nextToken` | string | body | length 1..2000; pattern `^\S{1,2000}$` |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListTestSources`

- Lists the monitoring sources attached to a test, optionally filtered by type.
- HTTP: `GET /v2/tests/{testId}/sources`
- CLI: `aws resiliencehubv2 list-test-sources`
- boto3: `list_test_sources` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:ListTestSources`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `testSources`
- Read-only

Request (`ListTestSourcesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `testId` | string | uri | yes | length 1.. | The identifier of the test to list sources for. |
| `serviceArn` | string | query `serviceArn` | yes | length 31..; pattern `^arn:(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov):[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:([a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-[0-9]):[0-9]{12}:[A-Za-z0-9/][A-Za-z0-9:_/+.-]{0,1023}$` | The ARN of the service the test belongs to. |
| `type` | [TestSourceType](shapes-2.md#testsourcetype) | query `type` | no |  | Filter sources by type. |
| `maxResults` | integer | query `maxResults` | no | range 1..100; model default `100` |  |
| `nextToken` | string | query `nextToken` | no | length 1..2000; pattern `^\S{1,2000}$` |  |

Response (`ListTestSourcesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `testSources` | list<[TestSourceSummary](shapes-2.md#testsourcesummary)> | body | length ..25 | The list of configured monitoring sources. |
| `nextToken` | string | body | length 1..2000; pattern `^\S{1,2000}$` |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListTestTemplates`

- Lists the available resilience test templates. A test template is a pre-configured, AWS recommended test that defines which resilience capability to validate.
- HTTP: `GET /v2/list-test-templates`
- CLI: `aws resiliencehubv2 list-test-templates`
- boto3: `list_test_templates` (client `resiliencehubv2`)
- IAM actions: `resiliencehub:ListTestTemplates`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `testTemplates`
- Read-only

Request (`ListTestTemplatesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..100; model default `100` |  |
| `nextToken` | string | query `nextToken` | no | length 1..2000; pattern `^\S{1,2000}$` |  |

Response (`ListTestTemplatesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `testTemplates` | list<[TestTemplateSummary](shapes-2.md#testtemplatesummary)> | body |  | The list of test template summaries. |
| `nextToken` | string | body | length 1..2000; pattern `^\S{1,2000}$` |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/resiliencehubv2/service/2026-02-17/resiliencehubv2-2026-02-17.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_resilience-hub.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/resiliencehubv2/2026-02-17/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/resiliencehubv2/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
