---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/securityhub/service/2018-10-26/securityhub-2018-10-26.json
---

# AWS SecurityHub operations (securityhub) (part 4/5)

## Signature / Usage

Operations of `securityhub` (sdkId `SecurityHub`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `CreateProviderDeployment`

- Creates a provider deployment. A provider deployment is a configuration that you can deploy to the accounts in your organization. It deploys one capability of an Extended plan product.<br>Only the Security Hub delegated administrator account can call this operation. For more information, see [Deploying Extended plan products with auto deployment](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-v2-extended-plan-deployment.html) in the Security Hub User Guide.
- HTTP: `POST /providerdeployments` (success 201)
- CLI: `aws securityhub create-provider-deployment`
- boto3: `create_provider_deployment` (client `securityhub`)
- IAM actions: `securityhub:CreateProviderDeployment`

Request (`CreateProviderDeploymentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TenantId` | string | body | yes | length 1..64; pattern `^[a-z0-9]{1,64}$` | The identifier of the provider tenant to create the deployment for. The tenant must be in your account. |
| `CapabilityId` | string | body | yes | length 1..64; pattern `^[A-Z][A-Z0-9_]*$` | The identifier of the capability to include in the provider deployment. The capability must belong to the product of the tenant that you specify in `TenantId`. For the capabilities of each product, see [Supported products](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-v2-extended-plan-deployment.html#securityhub-v2-extended-plan-deployment-supported-products) in the Security Hub User Guide. |
| `DeploymentTargets` | [DeploymentTargets](shapes-9.md#deploymenttargets) | body | yes |  | The organizational units (OUs) or the organization root to deploy to. |
| `TargetRegions` | list<string> | body | yes | length 1..50 | The Amazon Web Services Regions to deploy to. If the capability supports multiple Regions, specify 1–50 unique Regions. Otherwise, specify only the Region of the endpoint that you call. |
| `DeploymentParameters` | list<[DeploymentParameter](shapes-9.md#deploymentparameter)> | body | no | length 0..100 | Values for the parameters of the capability template, as key-value pairs. You can specify up to 100 parameters. Security Hub validates the parameters against the capability template. For the parameters of each capability, see [Tenant data and deployment parameters](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-v2-extended-plan-deployment-setup.html#securityhub-v2-extended-plan-deployment-prereqs-provider-keys) in the Security Hub User Guide. |
| `AutoDeploymentMode` | [AutoDeploymentMode](shapes-9.md#autodeploymentmode) | body | no |  | Specifies whether Security Hub starts the deployment automatically. If the value is `ENABLED`, Security Hub starts the deployment after the provider completes the provisioning. If the value is `DISABLED`, you start the deployment with `StartProviderDeployment`. |
| `InvokerRoleArn` | string | body | yes | length 20..2048 | The ARN of the deployment invoker role. The principal that calls this operation must have `iam:PassRole` permission on this role. For more information, see [Prerequisites for auto deployment of Extended plan products](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-v2-extended-plan-deployment-prereqs.html) in the Security Hub User Guide. |
| `CrossAccountRoleArns` | list<string> | body | no | length 0..1 | The ARN of a role in the management account of your organization. Security Hub assumes this role by chaining from the deployment invoker role. If the capability deploys from the management account, you must specify this parameter. Otherwise, don't specify it. For the account that each capability deploys from, see [Supported products](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-v2-extended-plan-deployment.html#securityhub-v2-extended-plan-deployment-supported-products) in the Security Hub User Guide. |
| `ClientToken` | string | body | no | length 1..63; pattern `^[\x21-\x7E]{1,64}$` | A unique, case-sensitive identifier that you provide to make sure that the operation completes no more than one time. If this token matches a previous request, Security Hub returns the result of the first request and doesn't perform the operation again. |
| `Tags` | map<string, string> | body | no | length 1..50 | The tags to add to the provider deployment. |

Response (`CreateProviderDeploymentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DeploymentId` | string | body | length 1..64; pattern `^[a-z0-9]{1,64}$` | The unique identifier of the provider deployment. |
| `DeploymentArn` | string | body | length 20..2048 | The Amazon Resource Name (ARN) of the provider deployment. |
| `TenantId` | string | body | length 1..64; pattern `^[a-z0-9]{1,64}$` | The identifier of the provider tenant that the deployment is for. |
| `ProductId` | string | body | length 1..255; pattern `^[\w\-]+$` | The identifier of the Extended plan product that the deployment is for. |
| `CapabilityId` | string | body | length 1..64; pattern `^[A-Z][A-Z0-9_]*$` | The identifier of the capability that the deployment deploys. |
| `CapabilityVersion` | string | body | length 1..64 | The version of the capability template that the deployment uses. |
| `DeploymentTargets` | [DeploymentTargets](shapes-9.md#deploymenttargets) | body |  | The organizational units (OUs) or the organization root that the deployment targets. |
| `TargetRegions` | list<string> | body | length 1..50 | The Amazon Web Services Regions that the deployment targets. |
| `DeploymentParameters` | list<[DeploymentParameter](shapes-9.md#deploymentparameter)> | body | length 0..100 | The values that you specified for the parameters of the capability template. |
| `AutoDeploymentMode` | [AutoDeploymentMode](shapes-9.md#autodeploymentmode) | body |  | Shows whether Security Hub starts the deployment automatically after the provider completes the provisioning. |
| `InvokerRoleArn` | string | body | length 20..2048 | The ARN of the deployment invoker role. |
| `CrossAccountRoleArns` | list<string> | body | length 0..1 | The ARN of the management account role. This parameter is present only if the deployment uses a management account role. |
| `DeploymentStatus` | [DeploymentStatus](shapes-9.md#deploymentstatus) | body |  | The status of the deployment. For the meaning of each status, see [Deployment statuses](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-v2-extended-plan-deployment-monitor.html#securityhub-v2-extended-plan-deployment-status) in the Security Hub User Guide. |
| `DeploymentStatusReason` | string | body | length 0..1024 | Describes why the deployment is in a failed status. This parameter is present when `DeploymentStatus` is `CAPABILITY_PROVISIONING_FAILED`, `DEPLOY_FAILED`, or `DELETE_FAILED`. |
| `DeploymentResourceArn` | string | body | length 20..2048 | The ARN of the CloudFormation stack that the deployment creates. This parameter is present only after the deployment starts for the first time. |
| `DeploymentRequestToken` | string | body | pattern `\S` | The `ClientRequestToken` that Security Hub passed to CloudFormation when it last started the deployment. Use this token to find the matching CloudFormation stack operation. |
| `StartedAt` | timestamp | body |  | The date and time when the most recent deployment started.<br>For more information about the validation and formatting of timestamp fields in Security Hub, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `CreatedAt` | timestamp | body |  | The date and time when the deployment was created.<br>For more information about the validation and formatting of timestamp fields in Security Hub, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `UpdatedAt` | timestamp | body |  | The date and time when the deployment was last updated.<br>For more information about the validation and formatting of timestamp fields in Security Hub, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-5.md#conflictexception), [`InternalServerException`](shapes-6.md#internalserverexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`ValidationException`](shapes-8.md#validationexception)

### `CreateProviderTenant`

- Creates a provider tenant for an Extended plan product. A provider tenant registers your organization with the provider of the product. Security Hub sends the tenant data to the provider, and the provider provisions your tenant.<br>Only the Security Hub delegated administrator account can call this operation. Your organization can have only one tenant for each product. For more information, see [Deploying Extended plan products with auto deployment](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-v2-extended-plan-deployment.html) in the Security Hub User Guide.
- HTTP: `POST /providertenants` (success 201)
- CLI: `aws securityhub create-provider-tenant`
- boto3: `create_provider_tenant` (client `securityhub`)
- IAM actions: `securityhub:CreateProviderTenant`

Request (`CreateProviderTenantRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ProductId` | string | body | yes | length 1..255; pattern `^[\w\-]+$` | The identifier of the Extended plan product. Your account must be subscribed to the product. |
| `TenantData` | list<[TenantDataItem](shapes-9.md#tenantdataitem)> | body | no | length 0..20 | The provider sign-up information, as a list of key-value pairs. The product sets the keys that it requires and the format of each value. You can specify up to 20 items. You can't change the tenant data after you create the tenant. For the keys that each product requires, see [Tenant data and deployment parameters](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-v2-extended-plan-deployment-setup.html#securityhub-v2-extended-plan-deployment-prereqs-provider-keys) in the Security Hub User Guide. |
| `KmsEncryptionKeyId` | string | body | no | length 1..2048; pattern `^[a-zA-Z0-9:/_-]+$` | The customer managed key in Key Management Service (KMS) that Security Hub uses to encrypt the tenant data. Specify one of the following:<br>- The key ID, for example `1234abcd-12ab-34cd-56ef-1234567890ab`<br>- The key ARN, for example `arn:aws:kms:aa-example-1:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab`<br>- The alias name, for example `alias/ExampleAlias`<br>- The alias ARN, for example `arn:aws:kms:aa-example-1:111122223333:alias/ExampleAlias`<br>The key must be in the same Amazon Web Services Region where you call the operation. It must be an enabled symmetric encryption key (`SYMMETRIC_DEFAULT`) with the key usage `ENCRYPT_DECRYPT`. If you specify this parameter, you must also specify `TenantData`. For more information, see [Key requirements](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-v2-extended-plan-deployment-key-policy.html#securityhub-v2-extended-plan-deployment-key-policy-requirements) in the Security Hub User Guide. |
| `EncryptionKeyType` | [EncryptionKeyType](shapes-9.md#encryptionkeytype) | body | no |  | The type of key that Security Hub uses to encrypt the tenant data. If you specify `CUSTOMER_MANAGED_KEY`, you must also specify `KmsEncryptionKeyId`. If you specify `AWS_OWNED_KEY`, don't specify `KmsEncryptionKeyId`.<br>If you don't specify this parameter and you specify `KmsEncryptionKeyId`, Security Hub uses `CUSTOMER_MANAGED_KEY`. If you specify neither parameter, Security Hub uses `AWS_OWNED_KEY`. |
| `ClientToken` | string | body | no | length 1..63; pattern `^[\x21-\x7E]{1,64}$` | A unique, case-sensitive identifier that you provide to make sure that the operation completes no more than one time. If this token matches a previous request, Security Hub returns the result of the first request and doesn't perform the operation again. |
| `Tags` | map<string, string> | body | no | length 1..50 | The tags to add to the provider tenant. |

Response (`CreateProviderTenantResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TenantId` | string | body | length 1..64; pattern `^[a-z0-9]{1,64}$` | The unique identifier of the provider tenant. |
| `TenantArn` | string | body | length 20..2048 | The Amazon Resource Name (ARN) of the provider tenant. |
| `ProductId` | string | body | length 1..255; pattern `^[\w\-]+$` | The identifier of the Extended plan product that the tenant is for. |
| `TenantData` | list<[TenantDataItem](shapes-9.md#tenantdataitem)> | body | length 0..20 | The tenant data, as a list of key-value pairs. The provider uses this information to provision your tenant. |
| `EncryptionKeyType` | [EncryptionKeyType](shapes-9.md#encryptionkeytype) | body |  | The type of key that Security Hub uses to encrypt the tenant data. |
| `KmsEncryptionKeyArn` | string | body | length 20..2048 | The ARN of the customer managed key that encrypts your tenant data. The response includes this parameter only if `EncryptionKeyType` is `CUSTOMER_MANAGED_KEY`. |
| `TenantStatus` | [TenantStatus](shapes-9.md#tenantstatus) | body |  | The status of the tenant. For the meaning of each status, see [Tenant statuses](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-v2-extended-plan-deployment-monitor.html#securityhub-v2-extended-plan-deployment-tenant-status) in the Security Hub User Guide. |
| `TenantStatusReason` | string | body | length 0..1024 | Describes why the tenant is in a failed status. This parameter is present when `TenantStatus` is `PROVIDER_PROVISIONING_FAILED`. |
| `CreatedAt` | timestamp | body |  | The date and time when the tenant was created.<br>For more information about the validation and formatting of timestamp fields in Security Hub, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `UpdatedAt` | timestamp | body |  | The date and time when the tenant was last updated.<br>For more information about the validation and formatting of timestamp fields in Security Hub, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-5.md#conflictexception), [`InternalServerException`](shapes-6.md#internalserverexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`ValidationException`](shapes-8.md#validationexception)

### `DeleteProviderDeployment`

- Deletes a provider deployment and the resources that it deployed to the accounts in your organization. The deletion runs asynchronously. To check the progress, call `GetProviderDeployment`.<br>Only the Security Hub delegated administrator account can call this operation. You can't delete a deployment if its status is `DEPLOYING` or `DELETING`. If you started the deployment before, you also can't delete it if its status is `CAPABILITY_PROVISIONING_IN_PROGRESS`. For more information, see [Deleting a deployment](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-v2-extended-plan-deployment-delete.html#securityhub-v2-extended-plan-deployment-delete-deployment) in the Security Hub User Guide.
- HTTP: `DELETE /providerdeployments/{DeploymentId}` (success 202)
- CLI: `aws securityhub delete-provider-deployment`
- boto3: `delete_provider_deployment` (client `securityhub`)
- IAM actions: `securityhub:DeleteProviderDeployment`

Request (`DeleteProviderDeploymentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DeploymentId` | string | uri | yes | length 1..64; pattern `^[a-z0-9]{1,64}$` | The identifier of the provider deployment to delete. |
| `ClientToken` | string | query `ClientToken` | no | length 1..63; pattern `^[\x21-\x7E]{1,64}$` | A unique, case-sensitive identifier that you provide to make sure that the operation completes no more than one time. If this token matches a previous request, Security Hub returns the result of the first request and doesn't perform the operation again. |

Response (`DeleteProviderDeploymentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DeploymentId` | string | body | length 1..64; pattern `^[a-z0-9]{1,64}$` | The unique identifier of the provider deployment. |
| `DeploymentArn` | string | body | length 20..2048 | The Amazon Resource Name (ARN) of the provider deployment. |
| `DeploymentStatus` | [DeploymentStatus](shapes-9.md#deploymentstatus) | body |  | The status of the deployment after the delete request. For a new request, the value is `DELETING` if you started the deployment before, or `DELETED` if you didn't. For a repeated request with the same `ClientToken`, the value is the current status. |
| `DeploymentStatusReason` | string | body | length 0..1024 | Describes why the deletion failed. This parameter is present when `DeploymentStatus` is `DELETE_FAILED`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-5.md#conflictexception), [`InternalServerException`](shapes-6.md#internalserverexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`ValidationException`](shapes-8.md#validationexception)

### `DeleteProviderTenant`

- Deletes a provider tenant. Security Hub tells the provider to remove your sign-up. Delete all provider deployments of the tenant before you delete the tenant.<br>Only the Security Hub delegated administrator account can call this operation. You can't delete a tenant if its status is `PROVIDER_PROVISIONING_IN_PROGRESS`. For more information, see [Deleting a tenant](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-v2-extended-plan-deployment-delete.html#securityhub-v2-extended-plan-deployment-delete-tenant) in the Security Hub User Guide.
- HTTP: `DELETE /providertenants/{TenantId}` (success 200)
- CLI: `aws securityhub delete-provider-tenant`
- boto3: `delete_provider_tenant` (client `securityhub`)
- IAM actions: `securityhub:DeleteProviderTenant`

Request (`DeleteProviderTenantRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TenantId` | string | uri | yes | length 1..64; pattern `^[a-z0-9]{1,64}$` | The identifier of the provider tenant to delete. |
| `ClientToken` | string | query `ClientToken` | no | length 1..63; pattern `^[\x21-\x7E]{1,64}$` | A unique, case-sensitive identifier that you provide to make sure that the operation completes no more than one time. If this token matches a previous request, Security Hub returns the result of the first request and doesn't perform the operation again. |

Response (`DeleteProviderTenantResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TenantId` | string | body | length 1..64; pattern `^[a-z0-9]{1,64}$` | The unique identifier of the provider tenant. |
| `TenantArn` | string | body | length 20..2048 | The Amazon Resource Name (ARN) of the provider tenant. |
| `TenantStatus` | [TenantStatus](shapes-9.md#tenantstatus) | body |  | The status of the tenant after the delete request. The value is `DELETED`. |
| `TenantStatusReason` | string | body | length 0..1024 | The cause of the current status, if one is available. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-5.md#conflictexception), [`InternalServerException`](shapes-6.md#internalserverexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`ValidationException`](shapes-8.md#validationexception)

### `GetProviderDeployment`

- Returns the details of a provider deployment, including its status. Only the Security Hub delegated administrator account that owns the deployment can call this operation. For the meaning of each status, see [Deployment statuses](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-v2-extended-plan-deployment-monitor.html#securityhub-v2-extended-plan-deployment-status) in the Security Hub User Guide.
- HTTP: `GET /providerdeployments/{DeploymentId}` (success 200)
- CLI: `aws securityhub get-provider-deployment`
- boto3: `get_provider_deployment` (client `securityhub`)
- IAM actions: `securityhub:GetProviderDeployment`
- Read-only

Request (`GetProviderDeploymentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DeploymentId` | string | uri | yes | length 1..64; pattern `^[a-z0-9]{1,64}$` | The identifier of the provider deployment to retrieve. |

Response (`GetProviderDeploymentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DeploymentId` | string | body | length 1..64; pattern `^[a-z0-9]{1,64}$` | The unique identifier of the provider deployment. |
| `DeploymentArn` | string | body | length 20..2048 | The Amazon Resource Name (ARN) of the provider deployment. |
| `TenantId` | string | body | length 1..64; pattern `^[a-z0-9]{1,64}$` | The identifier of the provider tenant that the deployment is for. |
| `ProductId` | string | body | length 1..255; pattern `^[\w\-]+$` | The identifier of the Extended plan product that the deployment is for. |
| `CapabilityId` | string | body | length 1..64; pattern `^[A-Z][A-Z0-9_]*$` | The identifier of the capability that the deployment deploys. |
| `CapabilityVersion` | string | body | length 1..64 | The version of the capability template that the deployment uses. |
| `DeploymentTargets` | [DeploymentTargets](shapes-9.md#deploymenttargets) | body |  | The organizational units (OUs) or the organization root that the deployment targets. |
| `TargetRegions` | list<string> | body | length 1..50 | The Amazon Web Services Regions that the deployment targets. |
| `DeploymentParameters` | list<[DeploymentParameter](shapes-9.md#deploymentparameter)> | body | length 0..100 | The values that you specified for the parameters of the capability template. |
| `AutoDeploymentMode` | [AutoDeploymentMode](shapes-9.md#autodeploymentmode) | body |  | Shows whether Security Hub starts the deployment automatically after the provider completes the provisioning. |
| `InvokerRoleArn` | string | body | length 20..2048 | The ARN of the deployment invoker role. |
| `CrossAccountRoleArns` | list<string> | body | length 0..1 | The ARN of the management account role. This parameter is present only if the deployment uses a management account role. |
| `DeploymentStatus` | [DeploymentStatus](shapes-9.md#deploymentstatus) | body |  | The status of the deployment. For the meaning of each status, see [Deployment statuses](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-v2-extended-plan-deployment-monitor.html#securityhub-v2-extended-plan-deployment-status) in the Security Hub User Guide. |
| `DeploymentStatusReason` | string | body | length 0..1024 | Describes why the deployment is in a failed status. This parameter is present when `DeploymentStatus` is `CAPABILITY_PROVISIONING_FAILED`, `DEPLOY_FAILED`, or `DELETE_FAILED`. |
| `DeploymentResourceArn` | string | body | length 20..2048 | The ARN of the CloudFormation stack that the deployment creates. This parameter is present only after the deployment starts for the first time. |
| `DeploymentRequestToken` | string | body | pattern `\S` | The `ClientRequestToken` that Security Hub passed to CloudFormation when it last started the deployment. Use this token to find the matching CloudFormation stack operation. |
| `StartedAt` | timestamp | body |  | The date and time when the most recent deployment started.<br>For more information about the validation and formatting of timestamp fields in Security Hub, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `CreatedAt` | timestamp | body |  | The date and time when the deployment was created.<br>For more information about the validation and formatting of timestamp fields in Security Hub, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `UpdatedAt` | timestamp | body |  | The date and time when the deployment was last updated.<br>For more information about the validation and formatting of timestamp fields in Security Hub, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-6.md#internalserverexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`ValidationException`](shapes-8.md#validationexception)

### `GetProviderTenant`

- Returns the details of a provider tenant, including the tenant data.<br>The Security Hub delegated administrator account that owns the tenant can call this operation. The provider of the product can also call it through the tenant access role. For more information, see [Prerequisites for auto deployment of Extended plan products](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-v2-extended-plan-deployment-prereqs.html) in the Security Hub User Guide.<br>If the customer managed key that encrypts the tenant data is disabled, scheduled for deletion, or deleted, this operation returns a `ConflictException`. For how to restore access, see [Key availability](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-v2-extended-plan-deployment-key-policy.html#securityhub-v2-extended-plan-deployment-key-policy-availability) in the Security Hub User Guide.
- HTTP: `GET /providertenants/{TenantId}` (success 200)
- CLI: `aws securityhub get-provider-tenant`
- boto3: `get_provider_tenant` (client `securityhub`)
- IAM actions: `securityhub:GetProviderTenant`
- Read-only

Request (`GetProviderTenantRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TenantId` | string | uri | yes | length 1..64; pattern `^[a-z0-9]{1,64}$` | The identifier of the provider tenant to retrieve. |

Response (`GetProviderTenantResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TenantId` | string | body | length 1..64; pattern `^[a-z0-9]{1,64}$` | The unique identifier of the provider tenant. |
| `TenantArn` | string | body | length 20..2048 | The Amazon Resource Name (ARN) of the provider tenant. |
| `ProductId` | string | body | length 1..255; pattern `^[\w\-]+$` | The identifier of the Extended plan product that the tenant is for. |
| `TenantData` | list<[TenantDataItem](shapes-9.md#tenantdataitem)> | body | length 0..20 | The tenant data, as a list of key-value pairs. The provider uses this information to provision your tenant. |
| `EncryptionKeyType` | [EncryptionKeyType](shapes-9.md#encryptionkeytype) | body |  | The type of key that Security Hub uses to encrypt the tenant data. |
| `KmsEncryptionKeyArn` | string | body | length 20..2048 | The ARN of the customer managed key that encrypts your tenant data. The response includes this parameter only if `EncryptionKeyType` is `CUSTOMER_MANAGED_KEY` and you call the operation from the delegated administrator account. The response to the provider doesn't include this parameter. |
| `TenantStatus` | [TenantStatus](shapes-9.md#tenantstatus) | body |  | The status of the tenant. For the meaning of each status, see [Tenant statuses](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-v2-extended-plan-deployment-monitor.html#securityhub-v2-extended-plan-deployment-tenant-status) in the Security Hub User Guide. |
| `TenantStatusReason` | string | body | length 0..1024 | Describes why the tenant is in a failed status. This parameter is present when `TenantStatus` is `PROVIDER_PROVISIONING_FAILED`. |
| `CreatedAt` | timestamp | body |  | The date and time when the tenant was created.<br>For more information about the validation and formatting of timestamp fields in Security Hub, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `UpdatedAt` | timestamp | body |  | The date and time when the tenant was last updated.<br>For more information about the validation and formatting of timestamp fields in Security Hub, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-5.md#conflictexception), [`InternalServerException`](shapes-6.md#internalserverexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`ValidationException`](shapes-8.md#validationexception)

Example from the model (`smithy.api#examples` of `GetProviderTenant`, lines 34293-34318 of the model file, verbatim): To get the details of a provider tenant

```json
          {
            "title": "To get the details of a provider tenant",
            "documentation": "The following example retrieves a provider tenant that the provider has provisioned.",
            "input": {
              "TenantId": "a1b2c3d4e5f60718293a4b5c6d7e8f90"
            },
            "output": {
              "TenantId": "a1b2c3d4e5f60718293a4b5c6d7e8f90",
              "TenantArn": "arn:aws:securityhub:aa-example-1:111122223333:provider-tenant/a1b2c3d4e5f60718293a4b5c6d7e8f90",
              "ProductId": "prod-1234567890abc",
              "TenantData": [
                {
                  "Key": "CompanyName",
                  "Value": "AnyCompany"
                },
                {
                  "Key": "AdminEmail",
                  "Value": "mary_major@example.com"
                }
              ],
              "EncryptionKeyType": "AWS_OWNED_KEY",
              "TenantStatus": "PROVIDER_PROVISIONING_COMPLETED",
              "CreatedAt": "2026-12-14T18:04:11Z",
              "UpdatedAt": "2026-12-14T18:06:30Z"
            }
          }
```

### `ListProviderDeployments`

- Returns a list of the provider deployments in your account. The results don't include deleted deployments. Only the Security Hub delegated administrator account can call this operation.
- HTTP: `GET /providerdeployments` (success 200)
- CLI: `aws securityhub list-provider-deployments`
- boto3: `list_provider_deployments` (client `securityhub`)
- IAM actions: `securityhub:ListProviderDeployments`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ProviderDeployments`, pageSize `MaxResults`
- Read-only

Request (`ListProviderDeploymentsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TenantId` | string | query `TenantId` | no | length 1..64; pattern `^[a-z0-9]{1,64}$` | Filters the results to deployments for the specified provider tenant. |
| `MaxResults` | integer | query `MaxResults` | no | range 1..100 | The maximum number of results to return in a single call. Valid range is 1–100. The default value is 25. |
| `NextToken` | string | query `NextToken` | no |  | The token required for pagination. On your first call, set the value of this parameter to `NULL`. For subsequent calls, to continue listing data, set the value of this parameter to the value returned in the previous response. If you don't specify this parameter, the operation returns the first page of results. |

Response (`ListProviderDeploymentsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ProviderDeployments` | list<[ProviderDeploymentSummary](shapes-9.md#providerdeploymentsummary)> | body |  | The provider deployments in your account, as `ProviderDeploymentSummary` objects. |
| `NextToken` | string | body |  | The pagination token to use to request the next page of results. Otherwise, this parameter is null. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-6.md#internalserverexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`ValidationException`](shapes-8.md#validationexception)

Example from the model (`smithy.api#examples` of `ListProviderDeployments`, lines 38232-38256 of the model file, verbatim): To list the provider deployments of a provider tenant

```json
          {
            "title": "To list the provider deployments of a provider tenant",
            "documentation": "The following example lists the provider deployments of one provider tenant.",
            "input": {
              "TenantId": "a1b2c3d4e5f60718293a4b5c6d7e8f90",
              "MaxResults": 10
            },
            "output": {
              "ProviderDeployments": [
                {
                  "DeploymentId": "0f1e2d3c4b5a69788796a5b4c3d2e1f0",
                  "DeploymentArn": "arn:aws:securityhub:aa-example-1:111122223333:provider-deployment/0f1e2d3c4b5a69788796a5b4c3d2e1f0",
                  "TenantId": "a1b2c3d4e5f60718293a4b5c6d7e8f90",
                  "ProductId": "prod-1234567890abc",
                  "CapabilityId": "BASE_NATIVE",
                  "CapabilityVersion": "1.0",
                  "DeploymentStatus": "DEPLOYED",
                  "AutoDeploymentMode": "DISABLED",
                  "CreatedAt": "2026-12-14T18:10:00Z",
                  "UpdatedAt": "2026-12-14T18:32:45Z",
                  "StartedAt": "2026-12-14T18:20:00Z"
                }
              ]
            }
          }
```

### `ListProviderTenants`

- Returns a list of the provider tenants in your account. The results don't include deleted tenants. Only the Security Hub delegated administrator account can call this operation.
- HTTP: `GET /providertenants` (success 200)
- CLI: `aws securityhub list-provider-tenants`
- boto3: `list_provider_tenants` (client `securityhub`)
- IAM actions: `securityhub:ListProviderTenants`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ProviderTenants`, pageSize `MaxResults`
- Read-only

Request (`ListProviderTenantsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ProductId` | string | query `ProductId` | no | length 1..255; pattern `^[\w\-]+$` | Filters the results to tenants for the specified product. |
| `MaxResults` | integer | query `MaxResults` | no | range 1..100 | The maximum number of results to return in a single call. Valid range is 1–100. The default value is 25. |
| `NextToken` | string | query `NextToken` | no |  | The token required for pagination. On your first call, set the value of this parameter to `NULL`. For subsequent calls, to continue listing data, set the value of this parameter to the value returned in the previous response. If you don't specify this parameter, the operation returns the first page of results. |

Response (`ListProviderTenantsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ProviderTenants` | list<[ProviderTenantSummary](shapes-9.md#providertenantsummary)> | body |  | The provider tenants in your account, as `ProviderTenantSummary` objects. |
| `NextToken` | string | body |  | The pagination token to use to request the next page of results. Otherwise, this parameter is null. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-6.md#internalserverexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`ValidationException`](shapes-8.md#validationexception)

Example from the model (`smithy.api#examples` of `ListProviderTenants`, lines 38348-38367 of the model file, verbatim): To list the provider tenants for a product

```json
          {
            "title": "To list the provider tenants for a product",
            "documentation": "The following example lists the provider tenants in the account for one product.",
            "input": {
              "ProductId": "prod-1234567890abc",
              "MaxResults": 10
            },
            "output": {
              "ProviderTenants": [
                {
                  "TenantId": "a1b2c3d4e5f60718293a4b5c6d7e8f90",
                  "TenantArn": "arn:aws:securityhub:aa-example-1:111122223333:provider-tenant/a1b2c3d4e5f60718293a4b5c6d7e8f90",
                  "ProductId": "prod-1234567890abc",
                  "TenantStatus": "PROVIDER_PROVISIONING_COMPLETED",
                  "CreatedAt": "2026-12-14T18:04:11Z",
                  "UpdatedAt": "2026-12-14T18:06:30Z"
                }
              ]
            }
          }
```

### `ListStandardsControlAssociations`

- Specifies whether a control is currently enabled or disabled in each enabled standard in the calling account.<br>This operation omits standards control associations for standard subscriptions where `StandardsControlsUpdatable` has value `NOT_READY_FOR_UPDATES`.
- HTTP: `GET /associations` (success 200)
- CLI: `aws securityhub list-standards-control-associations`
- boto3: `list_standards_control_associations` (client `securityhub`)
- IAM actions: `securityhub:DescribeStandardsControls`, `securityhub:ListStandardsControlAssociations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `StandardsControlAssociationSummaries`, pageSize `MaxResults`

Request (`ListStandardsControlAssociationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SecurityControlId` | string | query `SecurityControlId` | yes | pattern `\S` | The identifier of the control (identified with `SecurityControlId`, `SecurityControlArn`, or a mix of both parameters) that you want to determine the enablement status of in each enabled standard. |
| `NextToken` | string | query `NextToken` | no |  | Optional pagination parameter. |
| `MaxResults` | integer | query `MaxResults` | no | range 1..100 | An optional parameter that limits the total results of the API response to the specified number. If this parameter isn't provided in the request, the results include the first 25 standard and control associations. The results also include a `NextToken` parameter that you can use in a subsequent API call to get the next 25 associations. This repeats until all associations for the specified control are returned. The number of results is limited by the number of supported Security Hub CSPM standards that you've enabled in the calling account. |

Response (`ListStandardsControlAssociationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `StandardsControlAssociationSummaries` | list<[StandardsControlAssociationSummary](shapes-8.md#standardscontrolassociationsummary)> | body |  | An array that provides the enablement status and other details for each security control that applies to each enabled standard. |
| `NextToken` | string | body |  | A pagination parameter that's included in the response only if it was included in the request. |

Errors: [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception)

### `ListTagsForResource`

- Returns a list of tags associated with a resource.
- HTTP: `GET /tags/{ResourceArn}` (success 200)
- CLI: `aws securityhub list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `securityhub`)
- IAM actions: `securityhub:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | pattern `^arn:aws:securityhub:` | The ARN of the resource to retrieve tags for. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Tags` | map<string, string> | body | length 1..50 | The tags associated with a resource. |

Errors: [`InternalException`](shapes-6.md#internalexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `ListTagsForResource`, lines 38800-38812 of the model file, verbatim): To get a list of tags for a resource

```json
          {
            "title": "To get a list of tags for a resource",
            "documentation": "The following example returns a list of tags associated with the specified resource.",
            "input": {
              "ResourceArn": "arn:aws:securityhub:us-west-1:123456789012:hub/default"
            },
            "output": {
              "Tags": {
                "Department": "Operations",
                "Area": "USMidwest"
              }
            }
          }
```

### `PutProviderParameters`

- Reports the status of a provisioning request to Security Hub, and sends the provider parameters. Security Hub sends a provisioning request to the provider for a provider tenant or a provider deployment. Call this operation to respond to it.<br>Only the provider of an Extended plan product can call this operation, from its registered Amazon Web Services account.
- HTTP: `POST /providerparameters/{MessageId}` (success 200)
- CLI: `aws securityhub put-provider-parameters`
- boto3: `put_provider_parameters` (client `securityhub`)
- IAM actions: `securityhub:PutProviderParameters`

Request (`PutProviderParametersRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MessageId` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The identifier of the provisioning request that Security Hub sent to the provider. Use the value from the provisioning request. |
| `CustomerAccountId` | string | body | yes | length 12..12; pattern `^[0-9]{12}$` | The Amazon Web Services account ID of the customer that the provisioning request is for. The value must match the account in the provisioning request. |
| `ProvisioningStatus` | [ProvisioningStatus](shapes-9.md#provisioningstatus) | body | yes |  | The status of the provisioning.<br>Send `ACKNOWLEDGED` first, then `IN_PROGRESS` zero or more times, and then `COMPLETED` or `FAILED`. `COMPLETED` and `FAILED` are final, and you can't change one to the other. If you send any other status that doesn't follow the current status, Security Hub ignores the request and returns a successful response. |
| `FailedReason` | string | body | no | length 0..1024 | The reason that the provisioning failed. Specify this parameter only if `ProvisioningStatus` is `FAILED`. Your customer can see this value. The value can be up to 1,024 characters. It can't contain control characters, for example, tabs or line breaks. |
| `ProviderParameters` | list<[ProviderParameter](shapes-9.md#providerparameter)> | body | no | length 0..100 | The values of the provider parameters that the capability template declares, as key-value pairs. You can specify up to 100 parameters. Security Hub doesn't store a key that the template doesn't declare. If you specify such a key, the response includes `Error`, which names the key. |
| `ClientToken` | string | body | no | length 1..63; pattern `^[\x21-\x7E]{1,64}$` | A unique, case-sensitive identifier that you provide to make sure that the operation completes no more than one time. If this token matches a previous request, Security Hub returns the result of the first request and doesn't perform the operation again. |

Response (`PutProviderParametersResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `MessageId` | string | body | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The identifier of the provisioning request. |
| `Error` | string | body | pattern `\S` | A message that names the keys in `ProviderParameters` that the capability template doesn't declare. Security Hub doesn't store these keys, and stores the other provider parameters. The response includes this parameter only if the request contains a key that the template doesn't declare. If Security Hub ignores the request, or if the request repeats the `ClientToken` of a previous request, the response doesn't include this parameter. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-5.md#conflictexception), [`InternalServerException`](shapes-6.md#internalserverexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`ValidationException`](shapes-8.md#validationexception)

### `RegisterConnectorV2`

- Grants permission to complete the authorization based on input parameters.
- HTTP: `POST /connectorsv2/register` (success 200)
- CLI: `aws securityhub register-connector-v2`
- boto3: `register_connector_v2` (client `securityhub`)
- IAM actions: not listed in the Service Authorization Reference

Request (`RegisterConnectorV2Request`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AuthCode` | string | body | yes | pattern `\S` | The authCode retrieved from authUrl to complete the OAuth 2.0 authorization code flow. |
| `AuthState` | string | body | yes | pattern `\S` | The authState retrieved from authUrl to complete the OAuth 2.0 authorization code flow. |

Response (`RegisterConnectorV2Response`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ConnectorArn` | string | body | pattern `\S` | The Amazon Resource Name (ARN) of the connectorV2. |
| `ConnectorId` | string | body | pattern `\S` | The UUID of the connectorV2 to identify connectorV2 resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-5.md#conflictexception), [`InternalServerException`](shapes-6.md#internalserverexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`ValidationException`](shapes-8.md#validationexception)

### `StartConfigurationPolicyAssociation`

- Associates a target account, organizational unit, or the root with a specified configuration. The target can be associated with a configuration policy or self-managed behavior. Only the Security Hub CSPM delegated administrator can invoke this operation from the home Region.
- HTTP: `POST /configurationPolicyAssociation/associate` (success 200)
- CLI: `aws securityhub start-configuration-policy-association`
- boto3: `start_configuration_policy_association` (client `securityhub`)
- IAM actions: `securityhub:StartConfigurationPolicyAssociation`

Request (`StartConfigurationPolicyAssociationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConfigurationPolicyIdentifier` | string | body | yes | pattern `\S` | The Amazon Resource Name (ARN) of a configuration policy, the universally unique identifier (UUID) of a configuration policy, or a value of `SELF_MANAGED_SECURITY_HUB` for a self-managed configuration. |
| `Target` | [Target](shapes-8.md#target) | body | yes |  | The identifier of the target account, organizational unit, or the root to associate with the specified configuration. |

Response (`StartConfigurationPolicyAssociationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationPolicyId` | string | body | pattern `\S` | The UUID of the configuration policy. |
| `TargetId` | string | body | pattern `\S` | The identifier of the target account, organizational unit, or the organization root with which the configuration is associated. |
| `TargetType` | [TargetType](shapes-8.md#targettype) | body |  | Indicates whether the target is an Amazon Web Services account, organizational unit, or the organization root. |
| `AssociationType` | [AssociationType](shapes-1.md#associationtype) | body |  | Indicates whether the association between the specified target and the configuration was directly applied by the Security Hub CSPM delegated administrator or inherited from a parent. |
| `UpdatedAt` | timestamp | body |  | The date and time, in UTC and ISO 8601 format, that the configuration policy association was last updated. |
| `AssociationStatus` | [ConfigurationPolicyAssociationStatus](shapes-5.md#configurationpolicyassociationstatus) | body |  | The current status of the association between the specified target and the configuration. Possible values are:<br>- `PENDING` - The association is in progress.<br>- `SUCCESS` - The association succeeded.<br>- `FAILED` - The association failed. For details, see `AssociationStatusMessage`.<br>- `DISABLED` - Central configuration is disabled because the organization is managed by Security Hub CSPM policies in Organizations. |
| `AssociationStatusMessage` | string | body | pattern `\S` | An explanation for a `FAILED` value for `AssociationStatus`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `StartConfigurationPolicyAssociation`, lines 49373-49391 of the model file, verbatim): To associate a configuration with a target

```json
          {
            "title": "To associate a configuration with a target",
            "documentation": "This operation associates a configuration policy or self-managed behavior with the target account, organizational unit, or the root.",
            "input": {
              "ConfigurationPolicyIdentifier": "arn:aws:securityhub:us-east-1:123456789012:configuration-policy/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
              "Target": {
                "AccountId": "111122223333"
              }
            },
            "output": {
              "ConfigurationPolicyId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
              "TargetId": "111122223333",
              "TargetType": "ACCOUNT",
              "AssociationType": "APPLIED",
              "UpdatedAt": "2023-01-11T06:17:17.154Z",
              "AssociationStatus": "SUCCESS",
              "AssociationStatusMessage": "This field is populated only if the association fails"
            }
          }
```

### `StartConfigurationPolicyDisassociation`

- Disassociates a target account, organizational unit, or the root from a specified configuration. When you disassociate a configuration from its target, the target inherits the configuration of the closest parent. If there’s no configuration to inherit, the target retains its settings but becomes a self-managed account. A target can be disassociated from a configuration policy or self-managed behavior. Only the Security Hub CSPM delegated administrator can invoke this operation from the home Region.
- HTTP: `POST /configurationPolicyAssociation/disassociate` (success 200)
- CLI: `aws securityhub start-configuration-policy-disassociation`
- boto3: `start_configuration_policy_disassociation` (client `securityhub`)
- IAM actions: `securityhub:StartConfigurationPolicyDisassociation`

Request (`StartConfigurationPolicyDisassociationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Target` | [Target](shapes-8.md#target) | body | no |  | The identifier of the target account, organizational unit, or the root to disassociate from the specified configuration. |
| `ConfigurationPolicyIdentifier` | string | body | yes | pattern `\S` | The Amazon Resource Name (ARN) of a configuration policy, the universally unique identifier (UUID) of a configuration policy, or a value of `SELF_MANAGED_SECURITY_HUB` for a self-managed configuration. |

Response (`StartConfigurationPolicyDisassociationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `StartConfigurationPolicyDisassociation`, lines 49505-49514 of the model file, verbatim): To disassociate a configuration from a target

```json
          {
            "title": "To disassociate a configuration from a target",
            "documentation": "This operation disassociates a configuration policy or self-managed behavior from the target account, organizational unit, or the root.",
            "input": {
              "Target": {
                "RootId": "r-f6g7h8i9j0example"
              },
              "ConfigurationPolicyIdentifier": "SELF_MANAGED_SECURITY_HUB"
            }
          }
```

### `StartExportJobV2`

- Starts an ad hoc export job that writes Security Hub findings to an Amazon Simple Storage Service (Amazon S3) bucket that you own. Because the export runs asynchronously, this operation returns only the `ExportJobId` of the new job; it doesn't wait for the export to finish. Use `GetExportJobV2` to poll the job, and `ListExportJobsV2` to view the export jobs in your account.<br>Security Hub allows only one export job in the `RUNNING` state per account at a time. If an export job is already running, this operation returns a `ServiceQuotaExceededException`. Wait for the running job to finish, or cancel it with `CancelExportJobV2`, before you start a new one.<br>Specify the destination bucket and Amazon Web Services Key Management Service (Amazon Web Services KMS) key in the `Destination` parameter, and the output format (`CSV` or `OCSF_JSON`), optional filters, and field selection in the `OutputConfiguration` parameter. Before you call this operation, you must grant Security Hub permission to write to your bucket and use your Amazon Web Services KMS key by adding the bucket policy and key policy statements shown in the Examples section.<br>Two identities use your Amazon Web Services KMS key, and each needs its own permission. Security Hub uses the key when it writes the export objects to your bucket. The IAM principal that calls `StartExportJobV2` must also have `kms:GenerateDataKey` and `kms:Decrypt` permissions on the key. The Examples section shows both grants.<br>A delegated administrator can use the optional `Scopes` parameter to export findings for specific organizations or organizational units (OUs).<br>To make the request idempotent, provide a `ClientToken`. If you retry a `StartExportJobV2` request with the same `ClientToken` and the same request parameters, Security Hub returns the `ExportJobId` of the original job instead of starting a new one. If you reuse a `ClientToken` with different request parameters, this operation returns a `ConflictException`.
- HTTP: `POST /exportjobsv2` (success 202)
- CLI: `aws securityhub start-export-job-v2`
- boto3: `start_export_job_v2` (client `securityhub`)
- IAM actions: `securityhub:GetFindings`, `securityhub:StartExportJobV2`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `kms:GenerateDataKey`, `kms:Decrypt`

Request (`StartExportJobV2Request`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | body | no | length 1..256 | An optional, user-provided name for the export job that helps you identify it in `ListExportJobsV2` results. The value can be 1–256 characters. Alphanumeric characters, spaces, and the following ASCII characters are permitted: `. _ , : ( ) / + -`. |
| `Destination` | [ExportDestination](shapes-7.md#exportdestination) | body | yes |  | The destination that Security Hub writes the export to. You must specify exactly one destination type. Currently, the only supported type is Amazon S3. |
| `OutputConfiguration` | [ExportOutput](shapes-8.md#exportoutput) | body | yes |  | Specifies what data to export and how to format it. You must specify exactly one output type. Currently, the only supported type is `Findings`. |
| `Scopes` | [ExportScopes](shapes-5.md#exportscopes) | body | no |  | Limits the export to findings from specific organizational units (OUs) or from the delegated administrator's organization. Only the delegated administrator account can use this parameter; other accounts that specify it receive an `AccessDeniedException`.<br>This parameter is optional. If you omit it, the delegated administrator exports findings from all accounts across the entire organization, and other accounts export only their own findings.<br>You can specify up to 10 entries in `Scopes.AwsOrganizations`. If you specify multiple entries, Security Hub combines them using OR logic. |
| `ClientToken` | string | body | no | length 1..63; pattern `^[\x21-\x7E]{1,64}$` | A unique identifier used to ensure idempotency. |

Response (`StartExportJobV2Response`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ExportJobId` | string | body | length 1..64; pattern `^[a-z0-9]+$` | The unique identifier of the export job that Security Hub started. Use this value with `GetExportJobV2` or `CancelExportJobV2`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-5.md#conflictexception), [`InternalServerException`](shapes-6.md#internalserverexception), [`OrganizationalUnitNotFoundException`](shapes-6.md#organizationalunitnotfoundexception), [`OrganizationNotFoundException`](shapes-6.md#organizationnotfoundexception), [`ServiceQuotaExceededException`](shapes-7.md#servicequotaexceededexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`ValidationException`](shapes-8.md#validationexception)

Example from the model (`smithy.api#examples` of `StartExportJobV2`, lines 49589-49642 of the model file, verbatim): Example – Starting a CSV export of critical findings

```json
          {
            "title": "Example \u2013 Starting a CSV export of critical findings",
            "documentation": "The following example starts an export that writes selected fields of new, critical findings to an Amazon S3 bucket in CSV format.",
            "input": {
              "Name": "quarterly-critical-findings",
              "Destination": {
                "S3": {
                  "BucketArn": "arn:aws:s3:::amzn-s3-demo-bucket",
                  "KmsKeyArn": "arn:aws:kms:aa-example-1:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab",
                  "ObjectPrefix": "security-hub-exports/2026-Q1"
                }
              },
              "OutputConfiguration": {
                "Findings": {
                  "Format": "CSV",
                  "SelectedFields": [
                    "finding_info.title",
                    "severity",
                    "status",
                    "cloud.account.uid",
                    "resources.uid"
                  ],
                  "Filters": {
                    "CompositeOperator": "AND",
                    "CompositeFilters": [
                      {
                        "Operator": "AND",
                        "StringFilters": [
                          {
                            "FieldName": "severity",
                            "Filter": {
                              "Value": "Critical",
                              "Comparison": "EQUALS"
                            }
                          },
                          {
                            "FieldName": "status",
                            "Filter": {
                              "Value": "New",
                              "Comparison": "EQUALS"
                            }
                          }
                        ]
                      }
                    ]
                  }
                }
              },
              "ClientToken": "b3d1f9a2-1c4e-4b9a-9f2e-EXAMPLE11111"
            },
            "output": {
              "ExportJobId": "a1b2c3d4e5f6"
            }
          },
```

Example from the model (`smithy.api#examples` of `StartExportJobV2`, lines 49643-49689 of the model file, verbatim): Example – Starting an OCSF JSON export scoped to an organizational unit

```json
          {
            "title": "Example \u2013 Starting an OCSF JSON export scoped to an organizational unit",
            "documentation": "The following example, run by a delegated administrator, starts an export of the last 30 days of findings for a specific organizational unit (OU) in OCSF JSON format.",
            "input": {
              "Destination": {
                "S3": {
                  "BucketArn": "arn:aws:s3:::amzn-s3-demo-bucket",
                  "KmsKeyArn": "arn:aws:kms:aa-example-1:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab"
                }
              },
              "OutputConfiguration": {
                "Findings": {
                  "Format": "OCSF_JSON",
                  "Filters": {
                    "CompositeOperator": "AND",
                    "CompositeFilters": [
                      {
                        "Operator": "AND",
                        "DateFilters": [
                          {
                            "FieldName": "finding_info.last_seen_time_dt",
                            "Filter": {
                              "DateRange": {
                                "Value": 30,
                                "Unit": "DAYS",
                                "Comparison": "WITHIN"
                              }
                            }
                          }
                        ]
                      }
                    ]
                  }
                }
              },
              "Scopes": {
                "AwsOrganizations": [
                  {
                    "OrganizationalUnitId": "ou-1234-a1b2c3d4"
                  }
                ]
              }
            },
            "output": {
              "ExportJobId": "f6e5d4c3b2a1"
            }
          }
```

### `StartProviderDeployment`

- Starts a provider deployment. Security Hub assumes the deployment invoker role, and then creates or updates an CloudFormation stack from the template of the provider. The deployment runs asynchronously. Use `GetProviderDeployment` to monitor the status.<br>Only the Security Hub delegated administrator account can call this operation. You can start a deployment if its status is `PENDING_DEPLOYMENT`, `DEPLOYED`, or `DEPLOY_FAILED`. Start a deployment that is `DEPLOYED` to run it again with the current provider parameters. For more information, see [Deploying Extended plan products with auto deployment](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-v2-extended-plan-deployment.html) in the Security Hub User Guide.
- HTTP: `POST /providerdeployments/{DeploymentId}/start` (success 202)
- CLI: `aws securityhub start-provider-deployment`
- boto3: `start_provider_deployment` (client `securityhub`)
- IAM actions: `securityhub:StartProviderDeployment`

Request (`StartProviderDeploymentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DeploymentId` | string | uri | yes | length 1..64; pattern `^[a-z0-9]{1,64}$` | The identifier of the provider deployment to start. |
| `ClientToken` | string | body | no | length 1..63; pattern `^[\x21-\x7E]{1,64}$` | A unique, case-sensitive identifier that you provide to make sure that the operation completes no more than one time. If this token matches a previous request, Security Hub returns the result of the first request and doesn't perform the operation again. |

Response (`StartProviderDeploymentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DeploymentId` | string | body | length 1..64; pattern `^[a-z0-9]{1,64}$` | The unique identifier of the provider deployment. |
| `DeploymentArn` | string | body | length 20..2048 | The Amazon Resource Name (ARN) of the provider deployment. |
| `TenantId` | string | body | length 1..64; pattern `^[a-z0-9]{1,64}$` | The identifier of the provider tenant that the deployment is for. |
| `ProductId` | string | body | length 1..255; pattern `^[\w\-]+$` | The identifier of the Extended plan product that the deployment is for. |
| `CapabilityId` | string | body | length 1..64; pattern `^[A-Z][A-Z0-9_]*$` | The identifier of the capability that the deployment deploys. |
| `CapabilityVersion` | string | body | length 1..64 | The version of the capability template that the deployment uses. |
| `DeploymentTargets` | [DeploymentTargets](shapes-9.md#deploymenttargets) | body |  | The organizational units (OUs) or the organization root that the deployment targets. |
| `TargetRegions` | list<string> | body | length 1..50 | The Amazon Web Services Regions that the deployment targets. |
| `DeploymentParameters` | list<[DeploymentParameter](shapes-9.md#deploymentparameter)> | body | length 0..100 | The values that you specified for the parameters of the capability template. |
| `AutoDeploymentMode` | [AutoDeploymentMode](shapes-9.md#autodeploymentmode) | body |  | Shows whether Security Hub starts the deployment automatically after the provider completes the provisioning. |
| `InvokerRoleArn` | string | body | length 20..2048 | The ARN of the deployment invoker role. |
| `CrossAccountRoleArns` | list<string> | body | length 0..1 | The ARN of the management account role. This parameter is present only if the deployment uses a management account role. |
| `DeploymentStatus` | [DeploymentStatus](shapes-9.md#deploymentstatus) | body |  | The status of the deployment. For the meaning of each status, see [Deployment statuses](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-v2-extended-plan-deployment-monitor.html#securityhub-v2-extended-plan-deployment-status) in the Security Hub User Guide. |
| `DeploymentStatusReason` | string | body | length 0..1024 | Describes why the deployment is in a failed status. This parameter is present when `DeploymentStatus` is `CAPABILITY_PROVISIONING_FAILED`, `DEPLOY_FAILED`, or `DELETE_FAILED`. |
| `DeploymentResourceArn` | string | body | length 20..2048 | The ARN of the CloudFormation stack that the deployment creates. This parameter is present only after the deployment starts for the first time. |
| `DeploymentRequestToken` | string | body | pattern `\S` | The `ClientRequestToken` that Security Hub passed to CloudFormation when it last started the deployment. Use this token to find the matching CloudFormation stack operation. |
| `StartedAt` | timestamp | body |  | The date and time when the most recent deployment started.<br>For more information about the validation and formatting of timestamp fields in Security Hub, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `CreatedAt` | timestamp | body |  | The date and time when the deployment was created.<br>For more information about the validation and formatting of timestamp fields in Security Hub, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `UpdatedAt` | timestamp | body |  | The date and time when the deployment was last updated.<br>For more information about the validation and formatting of timestamp fields in Security Hub, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-5.md#conflictexception), [`InternalServerException`](shapes-6.md#internalserverexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`ValidationException`](shapes-8.md#validationexception)

### `TagResource`

- Adds one or more tags to a resource.
- HTTP: `POST /tags/{ResourceArn}` (success 200)
- CLI: `aws securityhub tag-resource`
- boto3: `tag_resource` (client `securityhub`)
- IAM actions: `securityhub:TagResource`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | pattern `^arn:aws:securityhub:` | The ARN of the resource to apply the tags to. |
| `Tags` | map<string, string> | body | yes | length 1..50 | The tags to add to the resource. You can add up to 50 tags at a time. The tag keys can be no longer than 128 characters. The tag values can be no longer than 256 characters. |

Response (`TagResourceResponse`):

(no members)

Errors: [`InternalException`](shapes-6.md#internalexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `TagResource`, lines 50312-50322 of the model file, verbatim): To tag a resource

```json
          {
            "title": "To tag a resource",
            "documentation": "The following example adds the 'Department' and 'Area' tags to the specified resource.",
            "input": {
              "ResourceArn": "arn:aws:securityhub:us-west-1:123456789012:hub/default",
              "Tags": {
                "Department": "Operations",
                "Area": "USMidwest"
              }
            }
          }
```

### `UntagResource`

- Removes one or more tags from a resource.
- HTTP: `DELETE /tags/{ResourceArn}` (success 200)
- CLI: `aws securityhub untag-resource`
- boto3: `untag_resource` (client `securityhub`)
- IAM actions: `securityhub:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | pattern `^arn:aws:securityhub:` | The ARN of the resource to remove the tags from. |
| `TagKeys` | list<string> | query `tagKeys` | yes | length 1..50 | The tag keys associated with the tags to remove from the resource. You can remove up to 50 tags at a time. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`InternalException`](shapes-6.md#internalexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `UntagResource`, lines 51014-51023 of the model file, verbatim): To remove tags from a resource

```json
          {
            "title": "To remove tags from a resource",
            "documentation": "The following example removes the 'Department' tag from the specified resource.",
            "input": {
              "ResourceArn": "arn:aws:securityhub:us-west-1:123456789012:hub/default",
              "TagKeys": [
                "Department"
              ]
            }
          }
```

### `UpdateActionTarget`

- Updates the name and description of a custom action target in Security Hub CSPM.
- HTTP: `PATCH /actionTargets/{ActionTargetArn+}` (success 200)
- CLI: `aws securityhub update-action-target`
- boto3: `update_action_target` (client `securityhub`)
- IAM actions: `securityhub:UpdateActionTarget`

Request (`UpdateActionTargetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ActionTargetArn` | string | uri | yes | pattern `\S` | The ARN of the custom action target to update. |
| `Name` | string | body | no | pattern `\S` | The updated name of the custom action target. |
| `Description` | string | body | no | pattern `\S` | The updated description for the custom action target. |

Response (`UpdateActionTargetResponse`):

(no members)

Errors: [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `UpdateActionTarget`, lines 51127-51135 of the model file, verbatim): To update the name and description of a custom action target

```json
          {
            "title": "To update the name and description of a custom action target",
            "documentation": "The following example updates the name and description of a custom action target in Security Hub. You can create custom actions to automatically respond to Security Hub findings using Amazon EventBridge. ",
            "input": {
              "ActionTargetArn": "arn:aws:securityhub:us-west-1:123456789012:action/custom/Remediation",
              "Name": "Chat custom action",
              "Description": "Sends specified findings to customer service chat"
            }
          }
```

### `UpdateAggregatorV2`

- Udpates the configuration for the Aggregator V2.
- HTTP: `PATCH /aggregatorv2/update/{AggregatorV2Arn+}` (success 200)
- CLI: `aws securityhub update-aggregator-v2`
- boto3: `update_aggregator_v2` (client `securityhub`)
- IAM actions: `securityhub:UpdateAggregatorV2`

Request (`UpdateAggregatorV2Request`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AggregatorV2Arn` | string | uri | yes | pattern `\S` | The ARN of the Aggregator V2. |
| `RegionLinkingMode` | string | body | yes | pattern `\S` | Determines how Amazon Web Services Regions should be linked to the Aggregator V2. |
| `LinkedRegions` | list<string> | body | no |  | A list of Amazon Web Services Regions linked to the aggegation Region. |

Response (`UpdateAggregatorV2Response`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AggregatorV2Arn` | string | body | pattern `\S` | The ARN of the Aggregator V2. |
| `AggregationRegion` | string | body | pattern `\S` | The Amazon Web Services Region where data is aggregated. |
| `RegionLinkingMode` | string | body | pattern `\S` | Determines how Amazon Web Services Regions should be linked to the Aggregator V2. |
| `LinkedRegions` | list<string> | body |  | A list of Amazon Web Services Regions linked to the aggegation Region. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-5.md#conflictexception), [`InternalServerException`](shapes-6.md#internalserverexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`ValidationException`](shapes-8.md#validationexception)

### `UpdateAutomationRuleV2`

- Updates a V2 automation rule.
- HTTP: `PATCH /automationrulesv2/{Identifier}` (success 200)
- CLI: `aws securityhub update-automation-rule-v2`
- boto3: `update_automation_rule_v2` (client `securityhub`)
- IAM actions: `securityhub:UpdateAutomationRuleV2`

Request (`UpdateAutomationRuleV2Request`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Identifier` | string | uri | yes | pattern `\S` | The ARN of the automation rule. |
| `RuleStatus` | [RuleStatusV2](shapes-7.md#rulestatusv2) | body | no |  | The status of the automation rule. |
| `RuleOrder` | float | body | no | range 1.0..1000.0 | Represents a value for the rule priority. |
| `Description` | string | body | no | pattern `\S` | A description of the automation rule. |
| `RuleName` | string | body | no | pattern `\S` | The name of the automation rule. |
| `Criteria` | [Criteria](shapes-8.md#criteria) | body | no |  | The filtering type and configuration of the automation rule. |
| `Actions` | list<[AutomationRulesActionV2](shapes-7.md#automationrulesactionv2)> | body | no | length 1..1 | A list of actions to be performed when the rule criteria is met. |

Response (`UpdateAutomationRuleV2Response`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-5.md#conflictexception), [`InternalServerException`](shapes-6.md#internalserverexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`ValidationException`](shapes-8.md#validationexception)

### `UpdateConfigurationPolicy`

- Updates a configuration policy. Only the Security Hub CSPM delegated administrator can invoke this operation from the home Region.
- HTTP: `PATCH /configurationPolicy/{Identifier}` (success 200)
- CLI: `aws securityhub update-configuration-policy`
- boto3: `update_configuration_policy` (client `securityhub`)
- IAM actions: `securityhub:UpdateConfigurationPolicy`

Request (`UpdateConfigurationPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Identifier` | string | uri | yes | pattern `\S` | The Amazon Resource Name (ARN) or universally unique identifier (UUID) of the configuration policy. |
| `Name` | string | body | no | pattern `\S` | The name of the configuration policy. Alphanumeric characters and the following ASCII characters are permitted: `-, ., !, *, /`. |
| `Description` | string | body | no | pattern `\S` | The description of the configuration policy. |
| `UpdatedReason` | string | body | no | pattern `\S` | The reason for updating the configuration policy. |
| `ConfigurationPolicy` | [Policy](shapes-7.md#policy) | body | no |  | An object that defines how Security Hub CSPM is configured. It includes whether Security Hub CSPM is enabled or disabled, a list of enabled security standards, a list of enabled or disabled security controls, and a list of custom parameter values for specified controls. If you provide a list of security controls that are enabled in the configuration policy, Security Hub CSPM disables all other controls (including newly released controls). If you provide a list of security controls that are disabled in the configuration policy, Security Hub CSPM enables all other controls (including newly released controls).<br>When updating a configuration policy, provide a complete list of standards that you want to enable and a complete list of controls that you want to enable or disable. The updated configuration replaces the current configuration. |

Response (`UpdateConfigurationPolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body | pattern `\S` | The ARN of the configuration policy. |
| `Id` | string | body | pattern `\S` | The UUID of the configuration policy. |
| `Name` | string | body | pattern `\S` | The name of the configuration policy. |
| `Description` | string | body | pattern `\S` | The description of the configuration policy. |
| `UpdatedAt` | timestamp | body |  | The date and time, in UTC and ISO 8601 format, that the configuration policy was last updated. |
| `CreatedAt` | timestamp | body |  | The date and time, in UTC and ISO 8601 format, that the configuration policy was created. |
| `ConfigurationPolicy` | [Policy](shapes-7.md#policy) | body |  | An object that defines how Security Hub CSPM is configured. It includes whether Security Hub CSPM is enabled or disabled, a list of enabled security standards, a list of enabled or disabled security controls, and a list of custom parameter values for specified controls. If the request included a list of security controls that are enabled in the configuration policy, Security Hub CSPM disables all other controls (including newly released controls). If the request included a list of security controls that are disabled in the configuration policy, Security Hub CSPM enables all other controls (including newly released controls). |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception), [`ResourceConflictException`](shapes-7.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `UpdateConfigurationPolicy`, lines 51478-51551 of the model file, verbatim): To update a configuration policy

```json
          {
            "title": "To update a configuration policy",
            "documentation": "This operation updates the specified configuration policy.",
            "input": {
              "Identifier": "arn:aws:securityhub:us-east-1:123456789012:configuration-policy/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
              "Name": "TestConfigurationPolicy",
              "Description": "Updated configuration policy for testing FSBP and CIS",
              "UpdatedReason": "Enabling ACM.2",
              "ConfigurationPolicy": {
                "SecurityHub": {
                  "ServiceEnabled": true,
                  "EnabledStandardIdentifiers": [
                    "arn:aws:securityhub:us-east-1::standards/aws-foundational-security-best-practices/v/1.0.0",
                    "arn:aws:securityhub:::ruleset/cis-aws-foundations-benchmark/v/1.2.0"
                  ],
                  "SecurityControlsConfiguration": {
                    "DisabledSecurityControlIdentifiers": [
                      "CloudWatch.1",
                      "CloudWatch.2"
                    ],
                    "SecurityControlCustomParameters": [
                      {
                        "SecurityControlId": "ACM.1",
                        "Parameters": {
                          "daysToExpiration": {
                            "ValueType": "CUSTOM",
                            "Value": {
                              "Integer": 21
                            }
                          }
                        }
                      }
                    ]
                  }
                }
              }
            },
            "output": {
              "Arn": "arn:aws:securityhub:us-east-1:123456789012:configuration-policy/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
              "Id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
              "Name": "TestConfigurationPolicy",
              "Description": "Updated configuration policy for testing FSBP and CIS",
              "UpdatedAt": "2023-01-12T06:17:17.154Z",
              "CreatedAt": "2023-01-11T06:17:17.154Z",
              "ConfigurationPolicy": {
                "SecurityHub": {
                  "ServiceEnabled": true,
                  "EnabledStandardIdentifiers": [
                    "arn:aws:securityhub:us-east-1::standards/aws-foundational-security-best-practices/v/1.0.0",
                    "arn:aws:securityhub:::ruleset/cis-aws-foundations-benchmark/v/1.2.0"
                  ],
                  "SecurityControlsConfiguration": {
                    "DisabledSecurityControlIdentifiers": [
                      "CloudWatch.1",
                      "CloudWatch.2"
                    ],
                    "SecurityControlCustomParameters": [
                      {
                        "SecurityControlId": "ACM.1",
                        "Parameters": {
                          "daysToExpiration": {
                            "ValueType": "CUSTOM",
                            "Value": {
                              "Integer": 21
                            }
                          }
                        }
                      }
                    ]
                  }
                }
              }
            }
          }
```

### `UpdateConnector`

- Updates a CSPM connector's configuration, such as the scope or regions for the connected cloud provider.
- HTTP: `PATCH /connectors/{ConnectorId+}` (success 200)
- CLI: `aws securityhub update-connector`
- boto3: `update_connector` (client `securityhub`)
- IAM actions: `securityhub:UpdateConnector`

Request (`UpdateConnectorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConnectorId` | string | uri | yes | pattern `\S` | The unique identifier of the connector to update. |
| `Description` | string | body | no | pattern `\S` | The updated description of the connector. |
| `Provider` | [CspmProviderUpdateConfiguration](shapes-7.md#cspmproviderupdateconfiguration) | body | no |  | The updated cloud provider configuration for the connector. |

Response (`UpdateConnectorResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ConnectorStatus` | [CspmConnectorStatus](shapes-5.md#cspmconnectorstatus) | body |  | The connectivity status of the connector after the update. |
| `EnablementStatus` | [CspmEnablementStatus](shapes-5.md#cspmenablementstatus) | body |  | The enablement status of the connector after the update. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-5.md#conflictexception), [`InternalServerException`](shapes-6.md#internalserverexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`ValidationException`](shapes-8.md#validationexception)

Example from the model (`smithy.api#examples` of `UpdateConnector`, lines 51684-51711 of the model file, verbatim): To update a CSPM connector

```json
          {
            "title": "To update a CSPM connector",
            "documentation": "This operation updates the configuration of a CSPM connector.",
            "input": {
              "ConnectorId": "cspm-a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
              "Description": "Updated connector description",
              "Provider": {
                "Azure": {
                  "ScopeConfiguration": {
                    "ScopeType": "SUBSCRIPTION",
                    "ScopeValues": [
                      "sub-1234-5678-abcd",
                      "sub-9012-3456-efgh"
                    ]
                  },
                  "AzureRegions": [
                    "eastus",
                    "westus2",
                    "northeurope"
                  ]
                }
              }
            },
            "output": {
              "ConnectorStatus": "CONNECTED",
              "EnablementStatus": "PENDING_UPDATE"
            }
          }
```

### `UpdateConnectorV2`

- Grants permission to update a connectorV2 based on its id and input parameters.<br>To update an Azure connector, the Security Hub Essentials plan must be enabled for your account. Otherwise, this operation returns an `AccessDeniedException`.
- HTTP: `PATCH /connectorsv2/{ConnectorId+}` (success 200)
- CLI: `aws securityhub update-connector-v2`
- boto3: `update_connector_v2` (client `securityhub`)
- IAM actions: `securityhub:UpdateConnectorV2`

Request (`UpdateConnectorV2Request`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConnectorId` | string | uri | yes | pattern `\S` | The UUID of the connectorV2 to identify connectorV2 resource. |
| `Description` | string | body | no | pattern `\S` | The description of the connectorV2. |
| `Provider` | [ProviderUpdateConfiguration](shapes-7.md#providerupdateconfiguration) | body | no |  | The third-party provider’s service configuration. |

Response (`UpdateConnectorV2Response`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ConnectorStatus` | [ConnectorStatus](shapes-5.md#connectorstatus) | body |  | The status of the connector after the update. |
| `EnablementStatus` | [EnablementStatus](shapes-5.md#enablementstatus) | body |  | The enablement status of the connector after the update. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-5.md#conflictexception), [`InternalServerException`](shapes-6.md#internalserverexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`ValidationException`](shapes-8.md#validationexception)

### `UpdateFindingAggregator`

- Note:<br>The aggregation Region is now called the home Region.<br>Updates cross-Region aggregation settings. You can use this operation to update the Region linking mode and the list of included or excluded Amazon Web Services Regions. However, you can't use this operation to change the home Region.<br>You can invoke this operation from the current home Region only.
- HTTP: `PATCH /findingAggregator/update` (success 200)
- CLI: `aws securityhub update-finding-aggregator`
- boto3: `update_finding_aggregator` (client `securityhub`)
- IAM actions: `securityhub:UpdateFindingAggregator`

Request (`UpdateFindingAggregatorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FindingAggregatorArn` | string | body | yes | pattern `\S` | The ARN of the finding aggregator. To obtain the ARN, use `ListFindingAggregators`. |
| `RegionLinkingMode` | string | body | yes | pattern `\S` | Indicates whether to aggregate findings from all of the available Regions in the current partition. Also determines whether to automatically aggregate findings from new Regions as Security Hub CSPM supports them and you opt into them.<br>The selected option also determines how to use the Regions provided in the Regions list.<br>The options are as follows:<br>- `ALL_REGIONS` - Aggregates findings from all of the Regions where Security Hub CSPM is enabled. When you choose this option, Security Hub CSPM also automatically aggregates findings from new Regions as Security Hub CSPM supports them and you opt into them.<br>- `ALL_REGIONS_EXCEPT_SPECIFIED` - Aggregates findings from all of the Regions where Security Hub CSPM is enabled, except for the Regions listed in the `Regions` parameter. When you choose this option, Security Hub CSPM also automatically aggregates findings from new Regions as Security Hub CSPM supports them and you opt into them.<br>- `SPECIFIED_REGIONS` - Aggregates findings only from the Regions listed in the `Regions` parameter. Security Hub CSPM does not automatically aggregate findings from new Regions.<br>- `NO_REGIONS` - Aggregates no data because no Regions are selected as linked Regions. |
| `Regions` | list<string> | body | no |  | If `RegionLinkingMode` is `ALL_REGIONS_EXCEPT_SPECIFIED`, then this is a space-separated list of Regions that don't replicate and send findings to the home Region.<br>If `RegionLinkingMode` is `SPECIFIED_REGIONS`, then this is a space-separated list of Regions that do replicate and send findings to the home Region.<br>An `InvalidInputException` error results if you populate this field while `RegionLinkingMode` is `NO_REGIONS`. |

Response (`UpdateFindingAggregatorResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `FindingAggregatorArn` | string | body | pattern `\S` | The ARN of the finding aggregator. |
| `FindingAggregationRegion` | string | body | pattern `\S` | The home Region. Findings generated in linked Regions are replicated and sent to the home Region. |
| `RegionLinkingMode` | string | body | pattern `\S` | Indicates whether to link all Regions, all Regions except for a list of excluded Regions, or a list of included Regions. |
| `Regions` | list<string> | body |  | The list of excluded Regions or included Regions. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `UpdateFindingAggregator`, lines 51884-51904 of the model file, verbatim): To update cross-Region aggregation settings

```json
          {
            "title": "To update cross-Region aggregation settings",
            "documentation": "The following example updates the cross-Region aggregation configuration. You use this operation to change the list of linked Regions and the treatment of new Regions. However, you cannot use this operation to change the aggregation Region.",
            "input": {
              "FindingAggregatorArn": "arn:aws:securityhub:us-east-1:123456789012:finding-aggregator/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
              "RegionLinkingMode": "SPECIFIED_REGIONS",
              "Regions": [
                "us-west-1",
                "us-west-2"
              ]
            },
            "output": {
              "FindingAggregatorArn": "arn:aws:securityhub:us-east-1:123456789012:finding-aggregator/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
              "FindingAggregationRegion": "us-east-1",
              "RegionLinkingMode": "SPECIFIED_REGIONS",
              "Regions": [
                "us-west-1",
                "us-west-2"
              ]
            }
          }
```

### `UpdateFindings`

- `UpdateFindings` is a deprecated operation. Instead of `UpdateFindings`, use the `BatchUpdateFindings` operation.<br>The `UpdateFindings` operation updates the `Note` and `RecordState` of the Security Hub CSPM aggregated findings that the filter attributes specify. Any member account that can view the finding can also see the update to the finding.<br>Finding updates made with `UpdateFindings` aren't persisted if the same finding is later updated by the finding provider through the `BatchImportFindings` operation. In addition, Security Hub CSPM doesn't record updates made with `UpdateFindings` in the finding history.
- HTTP: `PATCH /findings` (success 200)
- CLI: `aws securityhub update-findings`
- boto3: `update_findings` (client `securityhub`)
- IAM actions: `securityhub:UpdateFindings`

Request (`UpdateFindingsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Filters` | [AwsSecurityFindingFilters](shapes-8.md#awssecurityfindingfilters) | body | yes |  | A collection of attributes that specify which findings you want to update. |
| `Note` | [NoteUpdate](shapes-6.md#noteupdate) | body | no |  | The updated note for the finding. |
| `RecordState` | [RecordState](shapes-6.md#recordstate) | body | no |  | The updated record state for the finding. |

Response (`UpdateFindingsResponse`):

(no members)

Errors: [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception)

### `UpdateInsight`

- Updates the Security Hub CSPM insight identified by the specified insight ARN.
- HTTP: `PATCH /insights/{InsightArn+}` (success 200)
- CLI: `aws securityhub update-insight`
- boto3: `update_insight` (client `securityhub`)
- IAM actions: `securityhub:UpdateInsight`

Request (`UpdateInsightRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `InsightArn` | string | uri | yes | pattern `\S` | The ARN of the insight that you want to update. |
| `Name` | string | body | no | pattern `\S` | The updated name for the insight. |
| `Filters` | [AwsSecurityFindingFilters](shapes-8.md#awssecurityfindingfilters) | body | no |  | The updated filters that define this insight. |
| `GroupByAttribute` | string | body | no | pattern `\S` | The updated `GroupBy` attribute that defines this insight. |

Response (`UpdateInsightResponse`):

(no members)

Errors: [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `UpdateInsight`, lines 52072-52093 of the model file, verbatim): To update an insight

```json
          {
            "title": "To update an insight",
            "documentation": "The following example updates the specified Security Hub insight.",
            "input": {
              "InsightArn": "arn:aws:securityhub:us-west-1:123456789012:insight/123456789012/custom/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
              "Name": "High severity role findings",
              "Filters": {
                "ResourceType": [
                  {
                    "Comparison": "EQUALS",
                    "Value": "AwsIamRole"
                  }
                ],
                "SeverityLabel": [
                  {
                    "Comparison": "EQUALS",
                    "Value": "HIGH"
                  }
                ]
              }
            }
          }
```

### `UpdateOrganizationConfiguration`

- Updates the configuration of your organization in Security Hub CSPM. Only the Security Hub CSPM administrator account can invoke this operation.
- HTTP: `POST /organization/configuration` (success 200)
- CLI: `aws securityhub update-organization-configuration`
- boto3: `update_organization_configuration` (client `securityhub`)
- IAM actions: `securityhub:UpdateOrganizationConfiguration`

Request (`UpdateOrganizationConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AutoEnable` | boolean | body | yes |  | Whether to automatically enable Security Hub CSPM in new member accounts when they join the organization.<br>If set to `true`, then Security Hub CSPM is automatically enabled in new accounts. If set to `false`, then Security Hub CSPM isn't enabled in new accounts automatically. The default value is `false`.<br>If the `ConfigurationType` of your organization is set to `CENTRAL`, then this field is set to `false` and can't be changed in the home Region and linked Regions. However, in that case, the delegated administrator can create a configuration policy in which Security Hub CSPM is enabled and associate the policy with new organization accounts. |
| `AutoEnableStandards` | [AutoEnableStandards](shapes-1.md#autoenablestandards) | body | no |  | Whether to automatically enable Security Hub CSPM [default standards](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-standards-enable-disable.html) in new member accounts when they join the organization.<br>The default value of this parameter is equal to `DEFAULT`.<br>If equal to `DEFAULT`, then Security Hub CSPM default standards are automatically enabled for new member accounts. If equal to `NONE`, then default standards are not automatically enabled for new member accounts.<br>If the `ConfigurationType` of your organization is set to `CENTRAL`, then this field is set to `NONE` and can't be changed in the home Region and linked Regions. However, in that case, the delegated administrator can create a configuration policy in which specific security standards are enabled and associate the policy with new organization accounts. |
| `OrganizationConfiguration` | [OrganizationConfiguration](shapes-6.md#organizationconfiguration) | body | no |  |  |

Response (`UpdateOrganizationConfigurationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception), [`ResourceConflictException`](shapes-7.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `UpdateOrganizationConfiguration`, lines 52177-52187 of the model file, verbatim): To update organization configuration

```json
          {
            "title": "To update organization configuration",
            "documentation": "This operation updates the way your organization is configured in Security Hub. Only a Security Hub administrator account can invoke this operation.",
            "input": {
              "AutoEnable": false,
              "AutoEnableStandards": "NONE",
              "OrganizationConfiguration": {
                "ConfigurationType": "CENTRAL"
              }
            }
          }
```

### `UpdateProviderDeployment`

- Updates a provider deployment. Specify only the parameters that you want to change. The update doesn't change the resources in your accounts. The changes apply the next time the deployment starts, when you call `StartProviderDeployment` or when Security Hub starts it automatically.<br>Only the Security Hub delegated administrator account can call this operation. You can't update a deployment if its status is `CAPABILITY_PROVISIONING_IN_PROGRESS`, `DEPLOYING`, `DELETING`, or `DELETE_FAILED`. For more information, see [Updating a deployment](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-v2-extended-plan-deployment-update.html#securityhub-v2-extended-plan-deployment-setup-update) in the Security Hub User Guide.
- HTTP: `PATCH /providerdeployments/{DeploymentId}` (success 200)
- CLI: `aws securityhub update-provider-deployment`
- boto3: `update_provider_deployment` (client `securityhub`)
- IAM actions: `securityhub:UpdateProviderDeployment`

Request (`UpdateProviderDeploymentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DeploymentId` | string | uri | yes | length 1..64; pattern `^[a-z0-9]{1,64}$` | The identifier of the provider deployment to update. |
| `DeploymentTargets` | [DeploymentTargets](shapes-9.md#deploymenttargets) | body | no |  | The organizational units (OUs) or the organization root to deploy to. This value replaces the current targets. If you don't specify this parameter, the current targets don't change. |
| `TargetRegions` | list<string> | body | no | length 1..50 | The Amazon Web Services Regions to deploy to. If the capability supports multiple Regions, specify 1–50 unique Regions. Otherwise, specify only the Region of the endpoint that you call. This list replaces the current Regions. If you don't specify this parameter, the current Regions don't change. |
| `DeploymentParameters` | list<[DeploymentParameter](shapes-9.md#deploymentparameter)> | body | no | length 0..100 | Values for the parameters of the capability template, as key-value pairs. You can specify up to 100 parameters. Security Hub validates the parameters against the capability template version of the deployment. This list replaces all current deployment parameters. Include each parameter that you want to keep. If you don't specify this parameter, the current deployment parameters don't change. For the parameters of each capability, see [Tenant data and deployment parameters](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-v2-extended-plan-deployment-setup.html#securityhub-v2-extended-plan-deployment-prereqs-provider-keys) in the Security Hub User Guide. |
| `AutoDeploymentMode` | [AutoDeploymentMode](shapes-9.md#autodeploymentmode) | body | no |  | Specifies whether Security Hub starts the deployment automatically after the provider completes the provisioning. If you don't specify this parameter, the current mode doesn't change. |
| `InvokerRoleArn` | string | body | no | length 20..2048 | The ARN of the deployment invoker role. The principal that calls this operation must have `iam:PassRole` permission on this role. If you don't specify this parameter, the current role doesn't change. For more information, see [Prerequisites for auto deployment of Extended plan products](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-v2-extended-plan-deployment-prereqs.html) in the Security Hub User Guide. |
| `CrossAccountRoleArns` | list<string> | body | no | length 0..1 | The ARN of a role in the management account of your organization. Security Hub assumes this role by chaining from the deployment invoker role. If you don't specify this parameter, the current role doesn't change. If you specify it and the capability deploys from the management account, the list must contain one ARN in the management account of your organization. If the capability doesn't deploy from the management account, don't specify an ARN. For the account that each capability deploys from, see [Supported products](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-v2-extended-plan-deployment.html#securityhub-v2-extended-plan-deployment-supported-products) in the Security Hub User Guide. |
| `ClientToken` | string | body | no | length 1..63; pattern `^[\x21-\x7E]{1,64}$` | A unique, case-sensitive identifier that you provide to make sure that the operation completes no more than one time. If this token matches a previous request, Security Hub returns the result of the first request and doesn't perform the operation again. |

Response (`UpdateProviderDeploymentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DeploymentId` | string | body | length 1..64; pattern `^[a-z0-9]{1,64}$` | The unique identifier of the provider deployment. |
| `DeploymentArn` | string | body | length 20..2048 | The Amazon Resource Name (ARN) of the provider deployment. |
| `TenantId` | string | body | length 1..64; pattern `^[a-z0-9]{1,64}$` | The identifier of the provider tenant that the deployment is for. |
| `ProductId` | string | body | length 1..255; pattern `^[\w\-]+$` | The identifier of the Extended plan product that the deployment is for. |
| `CapabilityId` | string | body | length 1..64; pattern `^[A-Z][A-Z0-9_]*$` | The identifier of the capability that the deployment deploys. |
| `CapabilityVersion` | string | body | length 1..64 | The version of the capability template that the deployment uses. |
| `DeploymentTargets` | [DeploymentTargets](shapes-9.md#deploymenttargets) | body |  | The organizational units (OUs) or the organization root that the deployment targets. |
| `TargetRegions` | list<string> | body | length 1..50 | The Amazon Web Services Regions that the deployment targets. |
| `DeploymentParameters` | list<[DeploymentParameter](shapes-9.md#deploymentparameter)> | body | length 0..100 | The values that you specified for the parameters of the capability template. |
| `AutoDeploymentMode` | [AutoDeploymentMode](shapes-9.md#autodeploymentmode) | body |  | Shows whether Security Hub starts the deployment automatically after the provider completes the provisioning. |
| `InvokerRoleArn` | string | body | length 20..2048 | The ARN of the deployment invoker role. |
| `CrossAccountRoleArns` | list<string> | body | length 0..1 | The ARN of the management account role. This parameter is present only if the deployment uses a management account role. |
| `DeploymentStatus` | [DeploymentStatus](shapes-9.md#deploymentstatus) | body |  | The status of the deployment. For the meaning of each status, see [Deployment statuses](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-v2-extended-plan-deployment-monitor.html#securityhub-v2-extended-plan-deployment-status) in the Security Hub User Guide. |
| `DeploymentStatusReason` | string | body | length 0..1024 | Describes why the deployment is in a failed status. This parameter is present when `DeploymentStatus` is `CAPABILITY_PROVISIONING_FAILED`, `DEPLOY_FAILED`, or `DELETE_FAILED`. |
| `DeploymentResourceArn` | string | body | length 20..2048 | The ARN of the CloudFormation stack that the deployment creates. This parameter is present only after the deployment starts for the first time. |
| `DeploymentRequestToken` | string | body | pattern `\S` | The `ClientRequestToken` that Security Hub passed to CloudFormation when it last started the deployment. Use this token to find the matching CloudFormation stack operation. |
| `StartedAt` | timestamp | body |  | The date and time when the most recent deployment started.<br>For more information about the validation and formatting of timestamp fields in Security Hub, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `CreatedAt` | timestamp | body |  | The date and time when the deployment was created.<br>For more information about the validation and formatting of timestamp fields in Security Hub, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `UpdatedAt` | timestamp | body |  | The date and time when the deployment was last updated.<br>For more information about the validation and formatting of timestamp fields in Security Hub, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-5.md#conflictexception), [`InternalServerException`](shapes-6.md#internalserverexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`ValidationException`](shapes-8.md#validationexception)

### `UpdateProviderTenant`

- Updates a provider tenant. Use this operation to change the key that Security Hub uses to encrypt your tenant data, or to try again after the tenant status is `PROVIDER_PROVISIONING_FAILED`. You can't change the tenant data.<br>Only the Security Hub delegated administrator account can call this operation. You can update a tenant only if its status is `PROVIDER_PROVISIONING_COMPLETED` or `PROVIDER_PROVISIONING_FAILED`. For more information, see [Encryption at rest for Extended plan tenant data](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-v2-extended-plan-deployment-key-policy.html) in the Security Hub User Guide.<br>If the customer managed key that currently encrypts the tenant data is disabled, scheduled for deletion, or deleted, this operation returns a `ConflictException`. For how to restore access, see [Key availability](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-v2-extended-plan-deployment-key-policy.html#securityhub-v2-extended-plan-deployment-key-policy-availability) in the Security Hub User Guide.
- HTTP: `PATCH /providertenants/{TenantId}` (success 200)
- CLI: `aws securityhub update-provider-tenant`
- boto3: `update_provider_tenant` (client `securityhub`)
- IAM actions: `securityhub:UpdateProviderTenant`

Request (`UpdateProviderTenantRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TenantId` | string | uri | yes | length 1..64; pattern `^[a-z0-9]{1,64}$` | The identifier of the provider tenant to update. |
| `KmsEncryptionKeyId` | string | body | no | length 1..2048; pattern `^[a-zA-Z0-9:/_-]+$` | The customer managed key in Key Management Service (KMS) that Security Hub uses to encrypt the tenant data. Specify one of the following:<br>- The key ID, for example `1234abcd-12ab-34cd-56ef-1234567890ab`<br>- The key ARN, for example `arn:aws:kms:aa-example-1:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab`<br>- The alias name, for example `alias/ExampleAlias`<br>- The alias ARN, for example `arn:aws:kms:aa-example-1:111122223333:alias/ExampleAlias`<br>The key must be in the same Amazon Web Services Region where you call the operation. It must be an enabled symmetric encryption key (`SYMMETRIC_DEFAULT`) with the key usage `ENCRYPT_DECRYPT`. To change from an Amazon Web Services owned key to a customer managed key, you must also set `EncryptionKeyType` to `CUSTOMER_MANAGED_KEY`. If you specify neither this parameter nor `EncryptionKeyType`, the encryption settings don't change. |
| `EncryptionKeyType` | [EncryptionKeyType](shapes-9.md#encryptionkeytype) | body | no |  | The type of key that Security Hub uses to encrypt the tenant data. To change to an Amazon Web Services owned key, specify `AWS_OWNED_KEY` and don't specify `KmsEncryptionKeyId`. To change to a customer managed key, specify `CUSTOMER_MANAGED_KEY` and `KmsEncryptionKeyId`. If you specify neither this parameter nor `KmsEncryptionKeyId`, the encryption settings don't change. |
| `ClientToken` | string | body | no | length 1..63; pattern `^[\x21-\x7E]{1,64}$` | A unique, case-sensitive identifier that you provide to make sure that the operation completes no more than one time. If this token matches a previous request, Security Hub returns the result of the first request and doesn't perform the operation again. |

Response (`UpdateProviderTenantResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TenantId` | string | body | length 1..64; pattern `^[a-z0-9]{1,64}$` | The unique identifier of the provider tenant. |
| `TenantArn` | string | body | length 20..2048 | The Amazon Resource Name (ARN) of the provider tenant. |
| `ProductId` | string | body | length 1..255; pattern `^[\w\-]+$` | The identifier of the Extended plan product that the tenant is for. |
| `TenantData` | list<[TenantDataItem](shapes-9.md#tenantdataitem)> | body | length 0..20 | The tenant data, as a list of key-value pairs. The provider uses this information to provision your tenant. |
| `EncryptionKeyType` | [EncryptionKeyType](shapes-9.md#encryptionkeytype) | body |  | The type of key that Security Hub uses to encrypt the tenant data. |
| `KmsEncryptionKeyArn` | string | body | length 20..2048 | The ARN of the customer managed key that encrypts your tenant data. The response includes this parameter only if `EncryptionKeyType` is `CUSTOMER_MANAGED_KEY`. |
| `TenantStatus` | [TenantStatus](shapes-9.md#tenantstatus) | body |  | The status of the tenant. For the meaning of each status, see [Tenant statuses](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-v2-extended-plan-deployment-monitor.html#securityhub-v2-extended-plan-deployment-tenant-status) in the Security Hub User Guide. |
| `TenantStatusReason` | string | body | length 0..1024 | Describes why the tenant is in a failed status. This parameter is present when `TenantStatus` is `PROVIDER_PROVISIONING_FAILED`. |
| `CreatedAt` | timestamp | body |  | The date and time when the tenant was created.<br>For more information about the validation and formatting of timestamp fields in Security Hub, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `UpdatedAt` | timestamp | body |  | The date and time when the tenant was last updated.<br>For more information about the validation and formatting of timestamp fields in Security Hub, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-5.md#conflictexception), [`InternalServerException`](shapes-6.md#internalserverexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`ValidationException`](shapes-8.md#validationexception)

### `UpdateSecurityControl`

- Updates the properties of a security control.
- HTTP: `PATCH /securityControl/update` (success 200)
- CLI: `aws securityhub update-security-control`
- boto3: `update_security_control` (client `securityhub`)
- IAM actions: `securityhub:UpdateSecurityControl`, `securityhub:UpdateStandardsControl`

Request (`UpdateSecurityControlRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SecurityControlId` | string | body | yes | pattern `\S` | The Amazon Resource Name (ARN) or ID of the control to update. |
| `Parameters` | map<string, [ParameterConfiguration](shapes-6.md#parameterconfiguration)> | body | yes |  | An object that specifies which security control parameters to update. |
| `LastUpdateReason` | string | body | no | pattern `^([^\u0000-\u007F]\|[-_ a-zA-Z0-9])+$` | The most recent reason for updating the properties of the security control. This field accepts alphanumeric characters in addition to white spaces, dashes, and underscores. |

Response (`UpdateSecurityControlResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception), [`ResourceInUseException`](shapes-7.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `UpdateSecurityControl`, lines 52746-52762 of the model file, verbatim): To update security control properties

```json
          {
            "title": "To update security control properties",
            "documentation": "The following example updates the specified security control. Specifically, this example updates control parameters.",
            "input": {
              "SecurityControlId": "ACM.1",
              "Parameters": {
                "maxCredentialUsageAge": {
                  "ValueType": "CUSTOM",
                  "Value": {
                    "Integer": 15
                  }
                }
              },
              "LastUpdateReason": "Comply with internal requirements"
            },
            "output": {}
          }
```

### `UpdateSecurityHubConfiguration`

- Updates configuration options for Security Hub CSPM.
- HTTP: `PATCH /accounts` (success 200)
- CLI: `aws securityhub update-security-hub-configuration`
- boto3: `update_security_hub_configuration` (client `securityhub`)
- IAM actions: `securityhub:UpdateSecurityHubConfiguration`

Request (`UpdateSecurityHubConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AutoEnableControls` | boolean | body | no |  | Whether to automatically enable new controls when they are added to standards that are enabled.<br>By default, this is set to `true`, and new controls are enabled automatically. To not automatically enable new controls, set this to `false`.<br>When you automatically enable new controls, you can interact with the controls in the console and programmatically immediately after release. However, automatically enabled controls have a temporary default status of `DISABLED`. It can take up to several days for Security Hub CSPM to process the control release and designate the control as `ENABLED` in your account. During the processing period, you can manually enable or disable a control, and Security Hub CSPM will maintain that designation regardless of whether you have `AutoEnableControls` set to `true`. |
| `ControlFindingGenerator` | [ControlFindingGenerator](shapes-5.md#controlfindinggenerator) | body | no |  | Updates whether the calling account has consolidated control findings turned on. If the value for this field is set to `SECURITY_CONTROL`, Security Hub CSPM generates a single finding for a control check even when the check applies to multiple enabled standards.<br>If the value for this field is set to `STANDARD_CONTROL`, Security Hub CSPM generates separate findings for a control check when the check applies to multiple enabled standards.<br>For accounts that are part of an organization, this value can only be updated in the administrator account. |

Response (`UpdateSecurityHubConfigurationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `UpdateSecurityHubConfiguration`, lines 52839-52846 of the model file, verbatim): To update Security Hub settings

```json
          {
            "title": "To update Security Hub settings",
            "documentation": "The following example updates Security Hub settings to turn on consolidated control findings, and to automatically enable new controls in enabled standards.",
            "input": {
              "AutoEnableControls": true,
              "ControlFindingGenerator": "SECURITY_CONTROL"
            }
          }
```

### `UpdateStandardsControl`

- Used to control whether an individual security standard control is enabled or disabled.<br>Calls to this operation return a `RESOURCE_NOT_FOUND_EXCEPTION` error when the standard subscription for the control has `StandardsControlsUpdatable` value `NOT_READY_FOR_UPDATES`.
- HTTP: `PATCH /standards/control/{StandardsControlArn+}` (success 200)
- CLI: `aws securityhub update-standards-control`
- boto3: `update_standards_control` (client `securityhub`)
- IAM actions: `securityhub:UpdateStandardsControl`

Request (`UpdateStandardsControlRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `StandardsControlArn` | string | uri | yes | pattern `\S` | The ARN of the security standard control to enable or disable. |
| `ControlStatus` | [ControlStatus](shapes-5.md#controlstatus) | body | no |  | The updated status of the security standard control. |
| `DisabledReason` | string | body | no | pattern `\S` | A description of the reason why you are disabling a security standard control. If you are disabling a control, then this is required. |

Response (`UpdateStandardsControlResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `UpdateStandardsControl`, lines 52977-52985 of the model file, verbatim): To update the enablement status of a standard control

```json
          {
            "title": "To update the enablement status of a standard control",
            "documentation": "The following example disables the specified control in the specified security standard.",
            "input": {
              "StandardsControlArn": "arn:aws:securityhub:us-west-1:123456789012:control/pci-dss/v/3.2.1/PCI.AutoScaling.1",
              "ControlStatus": "DISABLED",
              "DisabledReason": "Not applicable to my service"
            }
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/securityhub/service/2018-10-26/securityhub-2018-10-26.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Mentions deprecation: the model description of the operation `UpdateFindings` says "UpdateFindings is a deprecated operation. Instead of UpdateFindings, use the BatchUpdateFindings operation." (no `smithy.api#deprecated` trait; the text may refer to another item or to a status value, so read it for what is deprecated).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_securityhub.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation. "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry does not list these actions, but their own entries in the actions table link to the operation's API Reference page. `CreateProviderDeployment`: `securityhub:CreateProviderDeployment` (linked to https://docs.aws.amazon.com/securityhub/1.0/APIReference/API_CreateProviderDeployment.html) | `CreateProviderTenant`: `securityhub:CreateProviderTenant` (linked to https://docs.aws.amazon.com/securityhub/1.0/APIReference/API_CreateProviderTenant.html).
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/securityhub/2018-10-26/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- 10 official example(s) of the operations on this page are not shown: the secret-pattern gate matched a value that is neither one of the documented AWS example credentials on its allowlist nor a value containing the uppercase placeholder marker `EXAMPLE`.
- Source: https://docs.aws.amazon.com/cli/latest/reference/securityhub/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
