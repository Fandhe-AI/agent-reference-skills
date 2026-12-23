---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/license-manager-user-subscriptions/service/2018-05-10/license-manager-user-subscriptions-2018-05-10.json
---

# AWS License Manager User Subscriptions operations (license-manager-user-subscriptions)

## Signature / Usage

Operations of `license-manager-user-subscriptions` (sdkId `License Manager User Subscriptions`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AssociateUser`, built from the `smithy.api#http` trait; no values or body.

```http
POST /user/AssociateUser HTTP/1.1
```

## Options / Props

### `AssociateUser`

- Associates the user to an EC2 instance to utilize user-based subscriptions.<br>Note:<br>Your estimated bill for charges on the number of users and related costs will take 48 hours to appear for billing periods that haven't closed (marked as Pending billing status) in Amazon Web Services Billing. For more information, see [Viewing your monthly charges](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/invoice.html) in the Amazon Web Services Billing User Guide.
- HTTP: `POST /user/AssociateUser` (success 200)
- CLI: `aws license-manager-user-subscriptions associate-user`
- boto3: `associate_user` (client `license-manager-user-subscriptions`)
- IAM actions: `license-manager-user-subscriptions:AssociateUser`, `license-manager-user-subscriptions:TagResource`
- Idempotent

Request (`AssociateUserRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Username` | string | body | yes |  | The user name from the identity provider. |
| `InstanceId` | string | body | yes |  | The ID of the EC2 instance that provides the user-based subscription. |
| `IdentityProvider` | [IdentityProvider](shapes-1.md#identityprovider) | body | yes |  | The identity provider for the user. |
| `Domain` | string | body | no |  | The domain name of the Active Directory that contains information for the user to associate. |
| `Tags` | map<string, string> | body | no | length 0..50; sensitive | The tags that apply for the user association. |

Response (`AssociateUserResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `InstanceUserSummary` | [InstanceUserSummary](shapes-1.md#instanceusersummary) | body |  | Metadata that describes the associate user operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateLicenseServerEndpoint`

- Creates a network endpoint for the Remote Desktop Services (RDS) license server.
- HTTP: `POST /license-server/CreateLicenseServerEndpoint` (success 200)
- CLI: `aws license-manager-user-subscriptions create-license-server-endpoint`
- boto3: `create_license_server_endpoint` (client `license-manager-user-subscriptions`)
- IAM actions: `license-manager-user-subscriptions:CreateLicenseServerEndpoint`, `license-manager-user-subscriptions:TagResource`
- Idempotent

Request (`CreateLicenseServerEndpointRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `IdentityProviderArn` | string | body | yes | pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{1,63}:[a-zA-Z0-9-\.]{1,510}/[a-zA-Z0-9-\.]{1,510}$` | The Amazon Resource Name (ARN) that identifies the `IdentityProvider` resource that contains details about a registered identity provider. In the case of Active Directory, that can be a self-managed Active Directory or an Amazon Web Services Managed Active Directory that contains user identity details. |
| `LicenseServerSettings` | [LicenseServerSettings](shapes-1.md#licenseserversettings) | body | yes |  | The `LicenseServerSettings` resource to create for the endpoint. The settings include the type of license server and the Secrets Manager secret that enables administrators to add or remove users associated with the license server. |
| `Tags` | map<string, string> | body | no | length 0..50; sensitive | The tags that apply for the license server endpoint. |

Response (`CreateLicenseServerEndpointResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `IdentityProviderArn` | string | body | pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{1,63}:[a-zA-Z0-9-\.]{1,510}/[a-zA-Z0-9-\.]{1,510}$` | The Amazon Resource Name (ARN) of the identity provider specified in the request. |
| `LicenseServerEndpointArn` | string | body | pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{1,63}:[a-zA-Z0-9-\.]{1,510}/[a-zA-Z0-9-\.]{1,510}$` | The ARN of the `LicenseServerEndpoint` resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteLicenseServerEndpoint`

- Deletes a `LicenseServerEndpoint` resource.
- HTTP: `POST /license-server/DeleteLicenseServerEndpoint` (success 200)
- CLI: `aws license-manager-user-subscriptions delete-license-server-endpoint`
- boto3: `delete_license_server_endpoint` (client `license-manager-user-subscriptions`)
- IAM actions: `license-manager-user-subscriptions:DeleteLicenseServerEndpoint`
- Idempotent

Request (`DeleteLicenseServerEndpointRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `LicenseServerEndpointArn` | string | body | yes | pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{1,63}:[a-zA-Z0-9-\.]{1,510}/[a-zA-Z0-9-\.]{1,510}$` | The Amazon Resource Name (ARN) that identifies the `LicenseServerEndpoint` resource to delete. |
| `ServerType` | string | body | yes |  | The type of License Server that the delete request refers to. |

Response (`DeleteLicenseServerEndpointResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `LicenseServerEndpoint` | [LicenseServerEndpoint](shapes-1.md#licenseserverendpoint) | body |  | Shows details from the `LicenseServerEndpoint` resource that was deleted. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeregisterIdentityProvider`

- Deregisters the Active Directory identity provider from License Manager user-based subscriptions.
- HTTP: `POST /identity-provider/DeregisterIdentityProvider` (success 200)
- CLI: `aws license-manager-user-subscriptions deregister-identity-provider`
- boto3: `deregister_identity_provider` (client `license-manager-user-subscriptions`)
- IAM actions: `license-manager-user-subscriptions:DeregisterIdentityProvider`
- Idempotent

Request (`DeregisterIdentityProviderRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `IdentityProvider` | [IdentityProvider](shapes-1.md#identityprovider) | body | no |  | An object that specifies details for the Active Directory identity provider. |
| `Product` | string | body | no |  | The name of the user-based subscription product.<br>Valid values: `VISUAL_STUDIO_ENTERPRISE` \| `VISUAL_STUDIO_PROFESSIONAL` \| `OFFICE_PROFESSIONAL_PLUS` \| `OFFICE_STANDARD` \| `REMOTE_DESKTOP_SERVICES` |
| `IdentityProviderArn` | string | body | no | pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{1,63}:[a-zA-Z0-9-\.]{1,510}/[a-zA-Z0-9-\.]{1,510}$` | The Amazon Resource Name (ARN) that identifies the identity provider to deregister. |

Response (`DeregisterIdentityProviderResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `IdentityProviderSummary` | [IdentityProviderSummary](shapes-1.md#identityprovidersummary) | body |  | Metadata that describes the results of an identity provider operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DisassociateUser`

- Disassociates the user from an EC2 instance providing user-based subscriptions.
- HTTP: `POST /user/DisassociateUser` (success 200)
- CLI: `aws license-manager-user-subscriptions disassociate-user`
- boto3: `disassociate_user` (client `license-manager-user-subscriptions`)
- IAM actions: `license-manager-user-subscriptions:DisassociateUser`
- Idempotent

Request (`DisassociateUserRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Username` | string | body | no |  | The user name from the Active Directory identity provider for the user. |
| `InstanceId` | string | body | no |  | The ID of the EC2 instance which provides user-based subscriptions. |
| `IdentityProvider` | [IdentityProvider](shapes-1.md#identityprovider) | body | no |  | An object that specifies details for the Active Directory identity provider. |
| `InstanceUserArn` | string | body | no | pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{1,63}:[a-zA-Z0-9-\.]{1,510}/[a-zA-Z0-9-\.]{1,510}$` | The Amazon Resource Name (ARN) of the user to disassociate from the EC2 instance. |
| `Domain` | string | body | no |  | The domain name of the Active Directory that contains information for the user to disassociate. |

Response (`DisassociateUserResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `InstanceUserSummary` | [InstanceUserSummary](shapes-1.md#instanceusersummary) | body |  | Metadata that describes the associate user operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListIdentityProviders`

- Lists the Active Directory identity providers for user-based subscriptions.
- HTTP: `POST /identity-provider/ListIdentityProviders` (success 200)
- CLI: `aws license-manager-user-subscriptions list-identity-providers`
- boto3: `list_identity_providers` (client `license-manager-user-subscriptions`)
- IAM actions: `license-manager-user-subscriptions:ListIdentityProviders`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `IdentityProviderSummaries`

Request (`ListIdentityProvidersRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | body | no |  | The maximum number of results to return from a single request. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | body | no |  | You can use the following filters to streamline results:<br>- Product<br>- DirectoryId |
| `NextToken` | string | body | no |  | A token to specify where to start paginating. This is the nextToken from a previously truncated response. |

Response (`ListIdentityProvidersResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `IdentityProviderSummaries` | list<[IdentityProviderSummary](shapes-1.md#identityprovidersummary)> | body |  | An array of `IdentityProviderSummary` resources that contain details about the Active Directory identity providers that meet the request criteria. |
| `NextToken` | string | body |  | The next token used for paginated responses. When this field isn't empty, there are additional elements that the service hasn't included in this request. Use this token with the next request to retrieve additional objects. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListInstances`

- Lists the EC2 instances providing user-based subscriptions.
- HTTP: `POST /instance/ListInstances` (success 200)
- CLI: `aws license-manager-user-subscriptions list-instances`
- boto3: `list_instances` (client `license-manager-user-subscriptions`)
- IAM actions: `license-manager-user-subscriptions:ListInstances`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `InstanceSummaries`

Request (`ListInstancesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | body | no |  | The maximum number of results to return from a single request. |
| `NextToken` | string | body | no |  | A token to specify where to start paginating. This is the nextToken from a previously truncated response. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | body | no |  | You can use the following filters to streamline results:<br>- Status<br>- InstanceId |

Response (`ListInstancesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `InstanceSummaries` | list<[InstanceSummary](shapes-1.md#instancesummary)> | body |  | An array of `InstanceSummary` resources that contain details about the instances that provide user-based subscriptions and also meet the request criteria. |
| `NextToken` | string | body |  | The next token used for paginated responses. When this field isn't empty, there are additional elements that the service hasn't included in this request. Use this token with the next request to retrieve additional objects. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListLicenseServerEndpoints`

- List the Remote Desktop Services (RDS) License Server endpoints
- HTTP: `POST /license-server/ListLicenseServerEndpoints` (success 200)
- CLI: `aws license-manager-user-subscriptions list-license-server-endpoints`
- boto3: `list_license_server_endpoints` (client `license-manager-user-subscriptions`)
- IAM actions: `license-manager-user-subscriptions:ListLicenseServerEndpoints`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `LicenseServerEndpoints`

Request (`ListLicenseServerEndpointsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | body | no | range 1..100 | The maximum number of results to return from a single request. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | body | no |  | You can use the following filters to streamline results:<br>- IdentityProviderArn |
| `NextToken` | string | body | no |  | A token to specify where to start paginating. This is the nextToken from a previously truncated response. |

Response (`ListLicenseServerEndpointsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `LicenseServerEndpoints` | list<[LicenseServerEndpoint](shapes-1.md#licenseserverendpoint)> | body |  | An array of `LicenseServerEndpoint` resources that contain detailed information about the RDS License Servers that meet the request criteria. |
| `NextToken` | string | body |  | The next token used for paginated responses. When this field isn't empty, there are additional elements that the service hasn't included in this request. Use this token with the next request to retrieve additional objects. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListProductSubscriptions`

- Lists the user-based subscription products available from an identity provider.
- HTTP: `POST /user/ListProductSubscriptions` (success 200)
- CLI: `aws license-manager-user-subscriptions list-product-subscriptions`
- boto3: `list_product_subscriptions` (client `license-manager-user-subscriptions`)
- IAM actions: `license-manager-user-subscriptions:ListProductSubscriptions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `ProductUserSummaries`

Request (`ListProductSubscriptionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Product` | string | body | no |  | The name of the user-based subscription product.<br>Valid values: `VISUAL_STUDIO_ENTERPRISE` \| `VISUAL_STUDIO_PROFESSIONAL` \| `OFFICE_PROFESSIONAL_PLUS` \| `OFFICE_STANDARD` \| `REMOTE_DESKTOP_SERVICES` |
| `IdentityProvider` | [IdentityProvider](shapes-1.md#identityprovider) | body | yes |  | An object that specifies details for the identity provider. |
| `MaxResults` | integer | body | no |  | The maximum number of results to return from a single request. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | body | no |  | You can use the following filters to streamline results:<br>- Status<br>- Username<br>- Domain |
| `NextToken` | string | body | no |  | A token to specify where to start paginating. This is the nextToken from a previously truncated response. |

Response (`ListProductSubscriptionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ProductUserSummaries` | list<[ProductUserSummary](shapes-1.md#productusersummary)> | body |  | Metadata that describes the list product subscriptions operation. |
| `NextToken` | string | body |  | The next token used for paginated responses. When this field isn't empty, there are additional elements that the service hasn't included in this request. Use this token with the next request to retrieve additional objects. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- Returns the list of tags for the specified resource.
- HTTP: `GET /tags/{ResourceArn}`
- CLI: `aws license-manager-user-subscriptions list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `license-manager-user-subscriptions`)
- IAM actions: `license-manager-user-subscriptions:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | pattern `^arn:([a-z0-9-\.]{1,63}):([a-z0-9-\.]{1,63}):([a-z0-9-\.]{1,63}):([a-z0-9-\.]{1,63}):([a-z0-9-\.]{1,510})/([a-z0-9-\.]{1,510})$` | The Amazon Resource Name (ARN) of the resource whose tags you want to retrieve. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Tags` | map<string, string> | body | length 0..50; sensitive | The tags for the specified resource. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListUserAssociations`

- Lists user associations for an identity provider.
- HTTP: `POST /user/ListUserAssociations` (success 200)
- CLI: `aws license-manager-user-subscriptions list-user-associations`
- boto3: `list_user_associations` (client `license-manager-user-subscriptions`)
- IAM actions: `license-manager-user-subscriptions:ListUserAssociations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `InstanceUserSummaries`

Request (`ListUserAssociationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `InstanceId` | string | body | yes |  | The ID of the EC2 instance, which provides user-based subscriptions. |
| `IdentityProvider` | [IdentityProvider](shapes-1.md#identityprovider) | body | yes |  | An object that specifies details for the identity provider. |
| `MaxResults` | integer | body | no |  | The maximum number of results to return from a single request. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | body | no |  | You can use the following filters to streamline results:<br>- Status<br>- Username<br>- Domain |
| `NextToken` | string | body | no |  | A token to specify where to start paginating. This is the nextToken from a previously truncated response. |

Response (`ListUserAssociationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `InstanceUserSummaries` | list<[InstanceUserSummary](shapes-1.md#instanceusersummary)> | body |  | Metadata that describes the list user association operation. |
| `NextToken` | string | body |  | The next token used for paginated responses. When this field isn't empty, there are additional elements that the service hasn't included in this request. Use this token with the next request to retrieve additional objects. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `RegisterIdentityProvider`

- Registers an identity provider for user-based subscriptions.
- HTTP: `POST /identity-provider/RegisterIdentityProvider` (success 200)
- CLI: `aws license-manager-user-subscriptions register-identity-provider`
- boto3: `register_identity_provider` (client `license-manager-user-subscriptions`)
- IAM actions: `license-manager-user-subscriptions:RegisterIdentityProvider`, `license-manager-user-subscriptions:TagResource`
- Idempotent

Request (`RegisterIdentityProviderRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `IdentityProvider` | [IdentityProvider](shapes-1.md#identityprovider) | body | yes |  | An object that specifies details for the identity provider to register. |
| `Product` | string | body | yes |  | The name of the user-based subscription product.<br>Valid values: `VISUAL_STUDIO_ENTERPRISE` \| `VISUAL_STUDIO_PROFESSIONAL` \| `OFFICE_PROFESSIONAL_PLUS` \| `OFFICE_STANDARD` \| `REMOTE_DESKTOP_SERVICES` |
| `Settings` | [Settings](shapes-1.md#settings) | body | no |  | The registered identity provider’s product related configuration settings such as the subnets to provision VPC endpoints. |
| `Tags` | map<string, string> | body | no | length 0..50; sensitive | The tags that apply to the identity provider's registration. |

Response (`RegisterIdentityProviderResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `IdentityProviderSummary` | [IdentityProviderSummary](shapes-1.md#identityprovidersummary) | body |  | Metadata that describes the results of an identity provider operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `StartProductSubscription`

- Starts a product subscription for a user with the specified identity provider.<br>Note:<br>Your estimated bill for charges on the number of users and related costs will take 48 hours to appear for billing periods that haven't closed (marked as Pending billing status) in Amazon Web Services Billing. For more information, see [Viewing your monthly charges](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/invoice.html) in the Amazon Web Services Billing User Guide.
- HTTP: `POST /user/StartProductSubscription` (success 200)
- CLI: `aws license-manager-user-subscriptions start-product-subscription`
- boto3: `start_product_subscription` (client `license-manager-user-subscriptions`)
- IAM actions: `license-manager-user-subscriptions:StartProductSubscription`, `license-manager-user-subscriptions:TagResource`

Request (`StartProductSubscriptionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Username` | string | body | yes |  | The user name from the identity provider of the user. |
| `IdentityProvider` | [IdentityProvider](shapes-1.md#identityprovider) | body | yes |  | An object that specifies details for the identity provider. |
| `Product` | string | body | yes |  | The name of the user-based subscription product.<br>Valid values: `VISUAL_STUDIO_ENTERPRISE` \| `VISUAL_STUDIO_PROFESSIONAL` \| `OFFICE_PROFESSIONAL_PLUS` \| `OFFICE_STANDARD` \| `REMOTE_DESKTOP_SERVICES` |
| `Domain` | string | body | no |  | The domain name of the Active Directory that contains the user for whom to start the product subscription. |
| `Tags` | map<string, string> | body | no | length 0..50; sensitive | The tags that apply to the product subscription. |

Response (`StartProductSubscriptionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ProductUserSummary` | [ProductUserSummary](shapes-1.md#productusersummary) | body |  | Metadata that describes the start product subscription operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `StopProductSubscription`

- Stops a product subscription for a user with the specified identity provider.
- HTTP: `POST /user/StopProductSubscription` (success 200)
- CLI: `aws license-manager-user-subscriptions stop-product-subscription`
- boto3: `stop_product_subscription` (client `license-manager-user-subscriptions`)
- IAM actions: `license-manager-user-subscriptions:StopProductSubscription`

Request (`StopProductSubscriptionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Username` | string | body | no |  | The user name from the identity provider for the user. |
| `IdentityProvider` | [IdentityProvider](shapes-1.md#identityprovider) | body | no |  | An object that specifies details for the identity provider. |
| `Product` | string | body | no |  | The name of the user-based subscription product.<br>Valid values: `VISUAL_STUDIO_ENTERPRISE` \| `VISUAL_STUDIO_PROFESSIONAL` \| `OFFICE_PROFESSIONAL_PLUS` \| `OFFICE_STANDARD` \| `REMOTE_DESKTOP_SERVICES` |
| `ProductUserArn` | string | body | no | pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{1,63}:[a-zA-Z0-9-\.]{1,510}/[a-zA-Z0-9-\.]{1,510}$` | The Amazon Resource Name (ARN) of the product user. |
| `Domain` | string | body | no |  | The domain name of the Active Directory that contains the user for whom to stop the product subscription. |

Response (`StopProductSubscriptionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ProductUserSummary` | [ProductUserSummary](shapes-1.md#productusersummary) | body |  | Metadata that describes the start product subscription operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Adds tags to a resource.
- HTTP: `PUT /tags/{ResourceArn}`
- CLI: `aws license-manager-user-subscriptions tag-resource`
- boto3: `tag_resource` (client `license-manager-user-subscriptions`)
- IAM actions: `license-manager-user-subscriptions:TagResource`
- Idempotent

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | pattern `^arn:([a-z0-9-\.]{1,63}):([a-z0-9-\.]{1,63}):([a-z0-9-\.]{1,63}):([a-z0-9-\.]{1,63}):([a-z0-9-\.]{1,510})/([a-z0-9-\.]{1,510})$` | The Amazon Resource Name (ARN) of the resource that you want to tag. |
| `Tags` | map<string, string> | body | yes | length 0..50; sensitive | The tags to apply to the specified resource. |

Response (`TagResourceResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Removes tags from a resource.
- HTTP: `DELETE /tags/{ResourceArn}`
- CLI: `aws license-manager-user-subscriptions untag-resource`
- boto3: `untag_resource` (client `license-manager-user-subscriptions`)
- IAM actions: `license-manager-user-subscriptions:UntagResource`
- Idempotent

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | pattern `^arn:([a-z0-9-\.]{1,63}):([a-z0-9-\.]{1,63}):([a-z0-9-\.]{1,63}):([a-z0-9-\.]{1,63}):([a-z0-9-\.]{1,510})/([a-z0-9-\.]{1,510})$` | The Amazon Resource Name (ARN) of the resource that you want to remove tags from. |
| `TagKeys` | list<string> | query `tagKeys` | yes | length 0..50; sensitive | The tag keys to remove from the resource. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UpdateIdentityProviderSettings`

- Updates additional product configuration settings for the registered identity provider.
- HTTP: `POST /identity-provider/UpdateIdentityProviderSettings` (success 200)
- CLI: `aws license-manager-user-subscriptions update-identity-provider-settings`
- boto3: `update_identity_provider_settings` (client `license-manager-user-subscriptions`)
- IAM actions: `license-manager-user-subscriptions:UpdateIdentityProviderSettings`
- Idempotent

Request (`UpdateIdentityProviderSettingsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `IdentityProvider` | [IdentityProvider](shapes-1.md#identityprovider) | body | no |  |  |
| `Product` | string | body | no |  | The name of the user-based subscription product.<br>Valid values: `VISUAL_STUDIO_ENTERPRISE` \| `VISUAL_STUDIO_PROFESSIONAL` \| `OFFICE_PROFESSIONAL_PLUS` \| `OFFICE_STANDARD` \| `REMOTE_DESKTOP_SERVICES` |
| `IdentityProviderArn` | string | body | no | pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{1,63}:[a-zA-Z0-9-\.]{1,510}/[a-zA-Z0-9-\.]{1,510}$` | The Amazon Resource Name (ARN) of the identity provider to update. |
| `UpdateSettings` | [UpdateSettings](shapes-1.md#updatesettings) | body | yes |  | Updates the registered identity provider’s product related configuration settings. You can update any combination of settings in a single operation such as the:<br>- Subnets which you want to add to provision VPC endpoints.<br>- Subnets which you want to remove the VPC endpoints from.<br>- Security group ID which permits traffic to the VPC endpoints. |

Response (`UpdateIdentityProviderSettingsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `IdentityProviderSummary` | [IdentityProviderSummary](shapes-1.md#identityprovidersummary) | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/license-manager-user-subscriptions/service/2018-05-10/license-manager-user-subscriptions-2018-05-10.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_license-manager-user-subscriptions.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/license-manager-user-subscriptions/2018-05-10/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/license-manager-user-subscriptions/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
