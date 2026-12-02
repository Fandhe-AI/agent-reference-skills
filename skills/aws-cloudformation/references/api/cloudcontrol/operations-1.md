---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudcontrol/service/2021-09-30/cloudcontrol-2021-09-30.json
---

# AWS Cloud Control API operations (cloudcontrol)

## Signature / Usage

Operations of `cloudcontrol` (sdkId `CloudControl`, protocol `awsJson1_0`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CancelResourceRequest`, built from the `awsJson1_0` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: CloudApiService.CancelResourceRequest
```

## Options / Props

### `CancelResourceRequest`

- Cancels the specified resource operation request. For more information, see [Canceling resource operation requests](https://docs.aws.amazon.com/cloudcontrolapi/latest/userguide/resource-operations-manage-requests.html#resource-operations-manage-requests-cancel) in the Amazon Web Services Cloud Control API User Guide.<br>Only resource operations requests with a status of `PENDING` or `IN_PROGRESS` can be canceled.
- HTTP: `POST /` with `X-Amz-Target: CloudApiService.CancelResourceRequest`
- CLI: `aws cloudcontrol cancel-resource-request`
- boto3: `cancel_resource_request` (client `cloudcontrol`)
- IAM actions: not listed in the Service Authorization Reference
- Idempotent

Request (`CancelResourceRequestInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RequestToken` | string | yes | length 1..128; pattern `^[-A-Za-z0-9+/=]+$` | The `RequestToken` of the `ProgressEvent` object returned by the resource operation request. |

Response (`CancelResourceRequestOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ProgressEvent` | [ProgressEvent](shapes-1.md#progressevent) |  |  |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`RequestTokenNotFoundException`](shapes-1.md#requesttokennotfoundexception)

### `CreateResource`

- Creates the specified resource. For more information, see [Creating a resource](https://docs.aws.amazon.com/cloudcontrolapi/latest/userguide/resource-operations-create.html) in the Amazon Web Services Cloud Control API User Guide.<br>After you have initiated a resource creation request, you can monitor the progress of your request by calling [GetResourceRequestStatus](https://docs.aws.amazon.com/cloudcontrolapi/latest/APIReference/API_GetResourceRequestStatus.html) using the `RequestToken` of the `ProgressEvent` type returned by `CreateResource`.
- HTTP: `POST /` with `X-Amz-Target: CloudApiService.CreateResource`
- CLI: `aws cloudcontrol create-resource`
- boto3: `create_resource` (client `cloudcontrol`)
- IAM actions: not listed in the Service Authorization Reference

Request (`CreateResourceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TypeName` | string | yes | length 10..196; pattern `^[A-Za-z0-9]{2,64}::[A-Za-z0-9]{2,64}::[A-Za-z0-9]{2,64}$` | The name of the resource type. |
| `TypeVersionId` | string | no | length 1..128; pattern `^[A-Za-z0-9-]+$` | For private resource types, the type version to use in this resource operation. If you do not specify a resource version, CloudFormation uses the default version. |
| `RoleArn` | string | no | length 20..2048; pattern `^arn:.+:iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of the Identity and Access Management (IAM) role for Cloud Control API to use when performing this resource operation. The role specified must have the permissions required for this operation. The necessary permissions for each event handler are defined in the `[handlers](https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-schema.html#schema-properties-handlers)` section of the [resource type definition schema](https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-schema.html).<br>If you do not specify a role, Cloud Control API uses a temporary session created using your Amazon Web Services user credentials.<br>For more information, see [Specifying credentials](https://docs.aws.amazon.com/cloudcontrolapi/latest/userguide/resource-operations.html#resource-operations-permissions) in the Amazon Web Services Cloud Control API User Guide. |
| `ClientToken` | string | no | length 1..128; pattern `^[-A-Za-z0-9+/=]+$` | A unique identifier to ensure the idempotency of the resource request. As a best practice, specify this token to ensure idempotency, so that Amazon Web Services Cloud Control API can accurately distinguish between request retries and new resource requests. You might retry a resource request to ensure that it was successfully received.<br>A client token is valid for 36 hours once used. After that, a resource request with the same client token is treated as a new request.<br>If you do not specify a client token, one is generated for inclusion in the request.<br>For more information, see [Ensuring resource operation requests are unique](https://docs.aws.amazon.com/cloudcontrolapi/latest/userguide/resource-operations.html#resource-operations-idempotency) in the Amazon Web Services Cloud Control API User Guide. |
| `DesiredState` | string | yes | length 1..262144; pattern `^[\s\S]*$`; sensitive | Structured data format representing the desired state of the resource, consisting of that resource's properties and their desired values.<br>Note:<br>Cloud Control API currently supports JSON as a structured data format.<br>Specify the desired state as one of the following:<br>- A JSON blob<br>- A local path containing the desired state in JSON data format<br>For more information, see [Composing the desired state of the resource](https://docs.aws.amazon.com/cloudcontrolapi/latest/userguide/resource-operations-create.html#resource-operations-create-desiredstate) in the Amazon Web Services Cloud Control API User Guide.<br>For more information about the properties of a specific resource, refer to the related topic for the resource in the [Resource and property types reference](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-template-resource-type-ref.html) in the CloudFormation Users Guide. |

Response (`CreateResourceOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ProgressEvent` | [ProgressEvent](shapes-1.md#progressevent) |  | Represents the current status of the resource creation request.<br>After you have initiated a resource creation request, you can monitor the progress of your request by calling [GetResourceRequestStatus](https://docs.aws.amazon.com/cloudcontrolapi/latest/APIReference/API_GetResourceRequestStatus.html) using the `RequestToken` of the `ProgressEvent` returned by `CreateResource`. |

Errors: [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`ClientTokenConflictException`](shapes-1.md#clienttokenconflictexception), [`ConcurrentOperationException`](shapes-1.md#concurrentoperationexception), [`GeneralServiceException`](shapes-1.md#generalserviceexception), [`HandlerFailureException`](shapes-1.md#handlerfailureexception), [`HandlerInternalFailureException`](shapes-1.md#handlerinternalfailureexception), [`InvalidCredentialsException`](shapes-1.md#invalidcredentialsexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`NetworkFailureException`](shapes-1.md#networkfailureexception), [`NotStabilizedException`](shapes-1.md#notstabilizedexception), [`NotUpdatableException`](shapes-1.md#notupdatableexception), [`PrivateTypeException`](shapes-1.md#privatetypeexception), [`ResourceConflictException`](shapes-1.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceInternalErrorException`](shapes-1.md#serviceinternalerrorexception), [`ServiceLimitExceededException`](shapes-1.md#servicelimitexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`TypeNotFoundException`](shapes-1.md#typenotfoundexception), [`UnsupportedActionException`](shapes-1.md#unsupportedactionexception)

### `DeleteResource`

- Deletes the specified resource. For details, see [Deleting a resource](https://docs.aws.amazon.com/cloudcontrolapi/latest/userguide/resource-operations-delete.html) in the Amazon Web Services Cloud Control API User Guide.<br>After you have initiated a resource deletion request, you can monitor the progress of your request by calling [GetResourceRequestStatus](https://docs.aws.amazon.com/cloudcontrolapi/latest/APIReference/API_GetResourceRequestStatus.html) using the `RequestToken` of the `ProgressEvent` returned by `DeleteResource`.
- HTTP: `POST /` with `X-Amz-Target: CloudApiService.DeleteResource`
- CLI: `aws cloudcontrol delete-resource`
- boto3: `delete_resource` (client `cloudcontrol`)
- IAM actions: not listed in the Service Authorization Reference

Request (`DeleteResourceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TypeName` | string | yes | length 10..196; pattern `^[A-Za-z0-9]{2,64}::[A-Za-z0-9]{2,64}::[A-Za-z0-9]{2,64}$` | The name of the resource type. |
| `TypeVersionId` | string | no | length 1..128; pattern `^[A-Za-z0-9-]+$` | For private resource types, the type version to use in this resource operation. If you do not specify a resource version, CloudFormation uses the default version. |
| `RoleArn` | string | no | length 20..2048; pattern `^arn:.+:iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of the Identity and Access Management (IAM) role for Cloud Control API to use when performing this resource operation. The role specified must have the permissions required for this operation. The necessary permissions for each event handler are defined in the `[handlers](https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-schema.html#schema-properties-handlers)` section of the [resource type definition schema](https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-schema.html).<br>If you do not specify a role, Cloud Control API uses a temporary session created using your Amazon Web Services user credentials.<br>For more information, see [Specifying credentials](https://docs.aws.amazon.com/cloudcontrolapi/latest/userguide/resource-operations.html#resource-operations-permissions) in the Amazon Web Services Cloud Control API User Guide. |
| `ClientToken` | string | no | length 1..128; pattern `^[-A-Za-z0-9+/=]+$` | A unique identifier to ensure the idempotency of the resource request. As a best practice, specify this token to ensure idempotency, so that Amazon Web Services Cloud Control API can accurately distinguish between request retries and new resource requests. You might retry a resource request to ensure that it was successfully received.<br>A client token is valid for 36 hours once used. After that, a resource request with the same client token is treated as a new request.<br>If you do not specify a client token, one is generated for inclusion in the request.<br>For more information, see [Ensuring resource operation requests are unique](https://docs.aws.amazon.com/cloudcontrolapi/latest/userguide/resource-operations.html#resource-operations-idempotency) in the Amazon Web Services Cloud Control API User Guide. |
| `Identifier` | string | yes | length 1..1024; pattern `^.+$` | The identifier for the resource.<br>You can specify the primary identifier, or any secondary identifier defined for the resource type in its resource schema. You can only specify one identifier. Primary identifiers can be specified as a string or JSON; secondary identifiers must be specified as JSON.<br>For compound primary identifiers (that is, one that consists of multiple resource properties strung together), to specify the primary identifier as a string, list the property values in the order they are specified in the primary identifier definition, separated by `\|`.<br>For more information, see [Identifying resources](https://docs.aws.amazon.com/cloudcontrolapi/latest/userguide/resource-identifier.html) in the Amazon Web Services Cloud Control API User Guide. |

Response (`DeleteResourceOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ProgressEvent` | [ProgressEvent](shapes-1.md#progressevent) |  | Represents the current status of the resource deletion request.<br>After you have initiated a resource deletion request, you can monitor the progress of your request by calling [GetResourceRequestStatus](https://docs.aws.amazon.com/cloudcontrolapi/latest/APIReference/API_GetResourceRequestStatus.html) using the `RequestToken` of the `ProgressEvent` returned by `DeleteResource`. |

Errors: [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`ClientTokenConflictException`](shapes-1.md#clienttokenconflictexception), [`ConcurrentOperationException`](shapes-1.md#concurrentoperationexception), [`GeneralServiceException`](shapes-1.md#generalserviceexception), [`HandlerFailureException`](shapes-1.md#handlerfailureexception), [`HandlerInternalFailureException`](shapes-1.md#handlerinternalfailureexception), [`InvalidCredentialsException`](shapes-1.md#invalidcredentialsexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`NetworkFailureException`](shapes-1.md#networkfailureexception), [`NotStabilizedException`](shapes-1.md#notstabilizedexception), [`NotUpdatableException`](shapes-1.md#notupdatableexception), [`PrivateTypeException`](shapes-1.md#privatetypeexception), [`ResourceConflictException`](shapes-1.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceInternalErrorException`](shapes-1.md#serviceinternalerrorexception), [`ServiceLimitExceededException`](shapes-1.md#servicelimitexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`TypeNotFoundException`](shapes-1.md#typenotfoundexception), [`UnsupportedActionException`](shapes-1.md#unsupportedactionexception)

### `GetResource`

- Returns information about the current state of the specified resource. For details, see [Reading a resource's current state](https://docs.aws.amazon.com/cloudcontrolapi/latest/userguide/resource-operations-read.html).<br>You can use this action to return information about an existing resource in your account and Amazon Web Services Region, whether those resources were provisioned using Cloud Control API.
- HTTP: `POST /` with `X-Amz-Target: CloudApiService.GetResource`
- CLI: `aws cloudcontrol get-resource`
- boto3: `get_resource` (client `cloudcontrol`)
- IAM actions: not listed in the Service Authorization Reference

Request (`GetResourceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TypeName` | string | yes | length 10..196; pattern `^[A-Za-z0-9]{2,64}::[A-Za-z0-9]{2,64}::[A-Za-z0-9]{2,64}$` | The name of the resource type. |
| `TypeVersionId` | string | no | length 1..128; pattern `^[A-Za-z0-9-]+$` | For private resource types, the type version to use in this resource operation. If you do not specify a resource version, CloudFormation uses the default version. |
| `RoleArn` | string | no | length 20..2048; pattern `^arn:.+:iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of the Identity and Access Management (IAM) role for Cloud Control API to use when performing this resource operation. The role specified must have the permissions required for this operation. The necessary permissions for each event handler are defined in the `[handlers](https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-schema.html#schema-properties-handlers)` section of the [resource type definition schema](https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-schema.html).<br>If you do not specify a role, Cloud Control API uses a temporary session created using your Amazon Web Services user credentials.<br>For more information, see [Specifying credentials](https://docs.aws.amazon.com/cloudcontrolapi/latest/userguide/resource-operations.html#resource-operations-permissions) in the Amazon Web Services Cloud Control API User Guide. |
| `Identifier` | string | yes | length 1..1024; pattern `^.+$` | The identifier for the resource.<br>You can specify the primary identifier, or any secondary identifier defined for the resource type in its resource schema. You can only specify one identifier. Primary identifiers can be specified as a string or JSON; secondary identifiers must be specified as JSON.<br>For compound primary identifiers (that is, one that consists of multiple resource properties strung together), to specify the primary identifier as a string, list the property values in the order they are specified in the primary identifier definition, separated by `\|`.<br>For more information, see [Identifying resources](https://docs.aws.amazon.com/cloudcontrolapi/latest/userguide/resource-identifier.html) in the Amazon Web Services Cloud Control API User Guide. |

Response (`GetResourceOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TypeName` | string | length 10..196; pattern `^[A-Za-z0-9]{2,64}::[A-Za-z0-9]{2,64}::[A-Za-z0-9]{2,64}$` | The name of the resource type. |
| `ResourceDescription` | [ResourceDescription](shapes-1.md#resourcedescription) |  |  |

Errors: [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`GeneralServiceException`](shapes-1.md#generalserviceexception), [`HandlerFailureException`](shapes-1.md#handlerfailureexception), [`HandlerInternalFailureException`](shapes-1.md#handlerinternalfailureexception), [`InvalidCredentialsException`](shapes-1.md#invalidcredentialsexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`NetworkFailureException`](shapes-1.md#networkfailureexception), [`NotStabilizedException`](shapes-1.md#notstabilizedexception), [`NotUpdatableException`](shapes-1.md#notupdatableexception), [`PrivateTypeException`](shapes-1.md#privatetypeexception), [`ResourceConflictException`](shapes-1.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceInternalErrorException`](shapes-1.md#serviceinternalerrorexception), [`ServiceLimitExceededException`](shapes-1.md#servicelimitexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`TypeNotFoundException`](shapes-1.md#typenotfoundexception), [`UnsupportedActionException`](shapes-1.md#unsupportedactionexception)

### `GetResourceRequestStatus`

- Returns the current status of a resource operation request. For more information, see [Tracking the progress of resource operation requests](https://docs.aws.amazon.com/cloudcontrolapi/latest/userguide/resource-operations-manage-requests.html#resource-operations-manage-requests-track) in the Amazon Web Services Cloud Control API User Guide.
- HTTP: `POST /` with `X-Amz-Target: CloudApiService.GetResourceRequestStatus`
- CLI: `aws cloudcontrol get-resource-request-status`
- boto3: `get_resource_request_status` (client `cloudcontrol`)
- IAM actions: not listed in the Service Authorization Reference

Request (`GetResourceRequestStatusInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RequestToken` | string | yes | length 1..128; pattern `^[-A-Za-z0-9+/=]+$` | A unique token used to track the progress of the resource operation request.<br>Request tokens are included in the `ProgressEvent` type returned by a resource operation request. |

Response (`GetResourceRequestStatusOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ProgressEvent` | [ProgressEvent](shapes-1.md#progressevent) |  | Represents the current status of the resource operation request. |
| `HooksProgressEvent` | list<[HookProgressEvent](shapes-1.md#hookprogressevent)> |  | Lists Hook invocations for the specified target in the request. This is a list since the same target can invoke multiple Hooks. |

Errors: [`RequestTokenNotFoundException`](shapes-1.md#requesttokennotfoundexception)

### `ListResourceRequests`

- Returns existing resource operation requests. This includes requests of all status types. For more information, see [Listing active resource operation requests](https://docs.aws.amazon.com/cloudcontrolapi/latest/userguide/resource-operations-manage-requests.html#resource-operations-manage-requests-list) in the Amazon Web Services Cloud Control API User Guide.<br>Note:<br>Resource operation requests expire after 7 days.
- HTTP: `POST /` with `X-Amz-Target: CloudApiService.ListResourceRequests`
- CLI: `aws cloudcontrol list-resource-requests`
- boto3: `list_resource_requests` (client `cloudcontrol`)
- IAM actions: not listed in the Service Authorization Reference
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `ResourceRequestStatusSummaries`

Request (`ListResourceRequestsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to be returned with a single call. If the number of available results exceeds this maximum, the response includes a `NextToken` value that you can assign to the `NextToken` request parameter to get the next set of results.<br>The default is `20`. |
| `NextToken` | string | no | length 1..2048; pattern `^[-A-Za-z0-9+/=]+$` | If the previous paginated request didn't return all of the remaining results, the response object's `NextToken` parameter value is set to a token. To retrieve the next set of results, call this action again and assign that token to the request object's `NextToken` parameter. If there are no remaining results, the previous response object's `NextToken` parameter is set to `null`. |
| `ResourceRequestStatusFilter` | [ResourceRequestStatusFilter](shapes-1.md#resourcerequeststatusfilter) | no |  | The filter criteria to apply to the requests returned. |

Response (`ListResourceRequestsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourceRequestStatusSummaries` | list<[ProgressEvent](shapes-1.md#progressevent)> |  | The requests that match the specified filter criteria. |
| `NextToken` | string | length 1..2048; pattern `^[-A-Za-z0-9+/=]+$` | If the request doesn't return all of the remaining results, `NextToken` is set to a token. To retrieve the next set of results, call `ListResources` again and assign that token to the request object's `NextToken` parameter. If the request returns all results, `NextToken` is set to null. |

### `ListResources`

- Returns information about the specified resources. For more information, see [Discovering resources](https://docs.aws.amazon.com/cloudcontrolapi/latest/userguide/resource-operations-list.html) in the Amazon Web Services Cloud Control API User Guide.<br>You can use this action to return information about existing resources in your account and Amazon Web Services Region, whether those resources were provisioned using Cloud Control API.
- HTTP: `POST /` with `X-Amz-Target: CloudApiService.ListResources`
- CLI: `aws cloudcontrol list-resources`
- boto3: `list_resources` (client `cloudcontrol`)
- IAM actions: not listed in the Service Authorization Reference
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `ResourceDescriptions`

Request (`ListResourcesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TypeName` | string | yes | length 10..196; pattern `^[A-Za-z0-9]{2,64}::[A-Za-z0-9]{2,64}::[A-Za-z0-9]{2,64}$` | The name of the resource type. |
| `TypeVersionId` | string | no | length 1..128; pattern `^[A-Za-z0-9-]+$` | For private resource types, the type version to use in this resource operation. If you do not specify a resource version, CloudFormation uses the default version. |
| `RoleArn` | string | no | length 20..2048; pattern `^arn:.+:iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of the Identity and Access Management (IAM) role for Cloud Control API to use when performing this resource operation. The role specified must have the permissions required for this operation. The necessary permissions for each event handler are defined in the `[handlers](https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-schema.html#schema-properties-handlers)` section of the [resource type definition schema](https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-schema.html).<br>If you do not specify a role, Cloud Control API uses a temporary session created using your Amazon Web Services user credentials.<br>For more information, see [Specifying credentials](https://docs.aws.amazon.com/cloudcontrolapi/latest/userguide/resource-operations.html#resource-operations-permissions) in the Amazon Web Services Cloud Control API User Guide. |
| `NextToken` | string | no | length 1..4096; pattern `^.+$` | If the previous paginated request didn't return all of the remaining results, the response object's `NextToken` parameter value is set to a token. To retrieve the next set of results, call this action again and assign that token to the request object's `NextToken` parameter. If there are no remaining results, the previous response object's `NextToken` parameter is set to `null`. |
| `MaxResults` | integer | no | range 1..100 | Reserved. |
| `ResourceModel` | string | no | length 1..262144; pattern `^[\s\S]*$`; sensitive | The resource model to use to select the resources to return. |

Response (`ListResourcesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TypeName` | string | length 10..196; pattern `^[A-Za-z0-9]{2,64}::[A-Za-z0-9]{2,64}::[A-Za-z0-9]{2,64}$` | The name of the resource type. |
| `ResourceDescriptions` | list<[ResourceDescription](shapes-1.md#resourcedescription)> |  | Information about the specified resources, including primary identifier and resource model. |
| `NextToken` | string | length 1..4096; pattern `^.+$` | If the request doesn't return all of the remaining results, `NextToken` is set to a token. To retrieve the next set of results, call `ListResources` again and assign that token to the request object's `NextToken` parameter. If the request returns all results, `NextToken` is set to null. |

Errors: [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`GeneralServiceException`](shapes-1.md#generalserviceexception), [`HandlerFailureException`](shapes-1.md#handlerfailureexception), [`HandlerInternalFailureException`](shapes-1.md#handlerinternalfailureexception), [`InvalidCredentialsException`](shapes-1.md#invalidcredentialsexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`NetworkFailureException`](shapes-1.md#networkfailureexception), [`NotStabilizedException`](shapes-1.md#notstabilizedexception), [`NotUpdatableException`](shapes-1.md#notupdatableexception), [`PrivateTypeException`](shapes-1.md#privatetypeexception), [`ResourceConflictException`](shapes-1.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceInternalErrorException`](shapes-1.md#serviceinternalerrorexception), [`ServiceLimitExceededException`](shapes-1.md#servicelimitexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`TypeNotFoundException`](shapes-1.md#typenotfoundexception), [`UnsupportedActionException`](shapes-1.md#unsupportedactionexception)

### `UpdateResource`

- Updates the specified property values in the resource.<br>You specify your resource property updates as a list of patch operations contained in a JSON patch document that adheres to the [RFC 6902 - JavaScript Object Notation (JSON) Patch](https://datatracker.ietf.org/doc/html/rfc6902) standard.<br>For details on how Cloud Control API performs resource update operations, see [Updating a resource](https://docs.aws.amazon.com/cloudcontrolapi/latest/userguide/resource-operations-update.html) in the Amazon Web Services Cloud Control API User Guide.<br>After you have initiated a resource update request, you can monitor the progress of your request by calling [GetResourceRequestStatus](https://docs.aws.amazon.com/cloudcontrolapi/latest/APIReference/API_GetResourceRequestStatus.html) using the `RequestToken` of the `ProgressEvent` returned by `UpdateResource`.<br>For more information about the properties of a specific resource, refer to the related topic for the resource in the [Resource and property types reference](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-template-resource-type-ref.html) in the CloudFormation Users Guide.
- HTTP: `POST /` with `X-Amz-Target: CloudApiService.UpdateResource`
- CLI: `aws cloudcontrol update-resource`
- boto3: `update_resource` (client `cloudcontrol`)
- IAM actions: not listed in the Service Authorization Reference

Request (`UpdateResourceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TypeName` | string | yes | length 10..196; pattern `^[A-Za-z0-9]{2,64}::[A-Za-z0-9]{2,64}::[A-Za-z0-9]{2,64}$` | The name of the resource type. |
| `TypeVersionId` | string | no | length 1..128; pattern `^[A-Za-z0-9-]+$` | For private resource types, the type version to use in this resource operation. If you do not specify a resource version, CloudFormation uses the default version. |
| `RoleArn` | string | no | length 20..2048; pattern `^arn:.+:iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of the Identity and Access Management (IAM) role for Cloud Control API to use when performing this resource operation. The role specified must have the permissions required for this operation. The necessary permissions for each event handler are defined in the `[handlers](https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-schema.html#schema-properties-handlers)` section of the [resource type definition schema](https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-schema.html).<br>If you do not specify a role, Cloud Control API uses a temporary session created using your Amazon Web Services user credentials.<br>For more information, see [Specifying credentials](https://docs.aws.amazon.com/cloudcontrolapi/latest/userguide/resource-operations.html#resource-operations-permissions) in the Amazon Web Services Cloud Control API User Guide. |
| `ClientToken` | string | no | length 1..128; pattern `^[-A-Za-z0-9+/=]+$` | A unique identifier to ensure the idempotency of the resource request. As a best practice, specify this token to ensure idempotency, so that Amazon Web Services Cloud Control API can accurately distinguish between request retries and new resource requests. You might retry a resource request to ensure that it was successfully received.<br>A client token is valid for 36 hours once used. After that, a resource request with the same client token is treated as a new request.<br>If you do not specify a client token, one is generated for inclusion in the request.<br>For more information, see [Ensuring resource operation requests are unique](https://docs.aws.amazon.com/cloudcontrolapi/latest/userguide/resource-operations.html#resource-operations-idempotency) in the Amazon Web Services Cloud Control API User Guide. |
| `Identifier` | string | yes | length 1..1024; pattern `^.+$` | The identifier for the resource.<br>You can specify the primary identifier, or any secondary identifier defined for the resource type in its resource schema. You can only specify one identifier. Primary identifiers can be specified as a string or JSON; secondary identifiers must be specified as JSON.<br>For compound primary identifiers (that is, one that consists of multiple resource properties strung together), to specify the primary identifier as a string, list the property values in the order they are specified in the primary identifier definition, separated by `\|`.<br>For more information, see [Identifying resources](https://docs.aws.amazon.com/cloudcontrolapi/latest/userguide/resource-identifier.html) in the Amazon Web Services Cloud Control API User Guide. |
| `PatchDocument` | string | yes | length 1..262144; pattern `^[\s\S]*$`; sensitive | A JavaScript Object Notation (JSON) document listing the patch operations that represent the updates to apply to the current resource properties. For details, see [Composing the patch document](https://docs.aws.amazon.com/cloudcontrolapi/latest/userguide/resource-operations-update.html#resource-operations-update-patch) in the Amazon Web Services Cloud Control API User Guide. |

Response (`UpdateResourceOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ProgressEvent` | [ProgressEvent](shapes-1.md#progressevent) |  | Represents the current status of the resource update request.<br>Use the `RequestToken` of the `ProgressEvent` with [GetResourceRequestStatus](https://docs.aws.amazon.com/cloudcontrolapi/latest/APIReference/API_GetResourceRequestStatus.html) to return the current status of a resource operation request. |

Errors: [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`ClientTokenConflictException`](shapes-1.md#clienttokenconflictexception), [`ConcurrentOperationException`](shapes-1.md#concurrentoperationexception), [`GeneralServiceException`](shapes-1.md#generalserviceexception), [`HandlerFailureException`](shapes-1.md#handlerfailureexception), [`HandlerInternalFailureException`](shapes-1.md#handlerinternalfailureexception), [`InvalidCredentialsException`](shapes-1.md#invalidcredentialsexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`NetworkFailureException`](shapes-1.md#networkfailureexception), [`NotStabilizedException`](shapes-1.md#notstabilizedexception), [`NotUpdatableException`](shapes-1.md#notupdatableexception), [`PrivateTypeException`](shapes-1.md#privatetypeexception), [`ResourceConflictException`](shapes-1.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceInternalErrorException`](shapes-1.md#serviceinternalerrorexception), [`ServiceLimitExceededException`](shapes-1.md#servicelimitexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`TypeNotFoundException`](shapes-1.md#typenotfoundexception), [`UnsupportedActionException`](shapes-1.md#unsupportedactionexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudcontrol/service/2021-09-30/cloudcontrol-2021-09-30.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/reference_policies_actions-resources-contextkeys.html (no section maps operations of this service) (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/cloudcontrol/2021-09-30/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Source inconsistency: the model documentation of `ListResourceRequestsOutput.NextToken` says "call `ListResources` again"; the operation that returns this token is `ListResourceRequests`, whose input `NextToken` (and the paginated definition: inputToken `NextToken`, outputToken `NextToken`) takes it. To get the next page, call `ListResourceRequests` again and assign the token to its `NextToken` request parameter; `ListResources` has its own, separate token. The table keeps the model text.
- Not published (counts for the whole service): the Service Authorization Reference JSON maps 8 operation(s) of this service to IAM actions that the documentation does not map (shown as "not listed"). The JSON states no license, so it is used only for a local cross-check and nothing from it is shown.
- Source: https://docs.aws.amazon.com/cli/latest/reference/cloudcontrol/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
