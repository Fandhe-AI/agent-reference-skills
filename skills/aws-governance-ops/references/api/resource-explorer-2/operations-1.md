---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/resource-explorer-2/service/2022-07-28/resource-explorer-2-2022-07-28.json
---

# AWS Resource Explorer operations (resource-explorer-2)

## Signature / Usage

Operations of `resource-explorer-2` (sdkId `Resource Explorer 2`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AssociateDefaultView`, built from the `smithy.api#http` trait; no values or body.

```http
POST /AssociateDefaultView HTTP/1.1
```

## Options / Props

### `AssociateDefaultView`

- Sets the specified view as the default for the Amazon Web Services Region in which you call this operation. When a user performs a Search that doesn't explicitly specify which view to use, then Amazon Web Services Resource Explorer automatically chooses this default view for searches performed in this Amazon Web Services Region.<br>If an Amazon Web Services Region doesn't have a default view configured, then users must explicitly specify a view with every `Search` operation performed in that Region.
- HTTP: `POST /AssociateDefaultView`
- CLI: `aws resource-explorer-2 associate-default-view`
- boto3: `associate_default_view` (client `resource-explorer-2`)
- IAM actions: `resource-explorer-2:AssociateDefaultView`
- Idempotent

Request (`AssociateDefaultViewInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ViewArn` | string | body | yes | length 1..1011 | The [Amazon resource name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the view to set as the default for the Amazon Web Services Region and Amazon Web Services account in which you call this operation. The specified view must already exist in the called Region. |

Response (`AssociateDefaultViewOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ViewArn` | string | body |  | The [Amazon resource name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the view that the operation set as the default for queries made in the Amazon Web Services Region and Amazon Web Services account in which you called this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `BatchGetView`

- Retrieves details about a list of views.
- HTTP: `POST /BatchGetView`
- CLI: `aws resource-explorer-2 batch-get-view`
- boto3: `batch_get_view` (client `resource-explorer-2`)
- IAM actions: `resource-explorer-2:BatchGetView`, `resource-explorer-2:GetView`
- Read-only

Request (`BatchGetViewInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ViewArns` | list<string> | body | no | length 1..20 | A list of [Amazon resource names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) that identify the views you want details for. |

Response (`BatchGetViewOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Views` | list<[View](shapes-1.md#view)> | body |  | A structure with a list of objects with details for each of the specified views. |
| `Errors` | list<[BatchGetViewError](shapes-1.md#batchgetviewerror)> | body |  | If any of the specified ARNs result in an error, then this structure describes the error. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateIndex`

- Turns on Amazon Web Services Resource Explorer in the Amazon Web Services Region in which you called this operation by creating an index. Resource Explorer begins discovering the resources in this Region and stores the details about the resources in the index so that they can be queried by using the Search operation. You can create only one index in a Region.<br>Note:<br>This operation creates only a local index. To promote the local index in one Amazon Web Services Region into the aggregator index for the Amazon Web Services account, use the UpdateIndexType operation. For more information, see [Turning on cross-Region search by creating an aggregator index](https://docs.aws.amazon.com/resource-explorer/latest/userguide/manage-aggregator-region.html) in the Amazon Web Services Resource Explorer User Guide.<br>For more details about what happens when you turn on Resource Explorer in an Amazon Web Services Region, see [Turn on Resource Explorer to index your resources in an Amazon Web Services Region](https://docs.aws.amazon.com/resource-explorer/latest/userguide/manage-service-activate.html) in the Amazon Web Services Resource Explorer User Guide.<br>If this is the first Amazon Web Services Region in which you've created an index for Resource Explorer, then this operation also [creates a service-linked role](https://docs.aws.amazon.com/resource-explorer/latest/userguide/security_iam_service-linked-roles.html) in your Amazon Web Services account that allows Resource Explorer to enumerate your resources to populate the index.<br>- Action: `resource-explorer-2:CreateIndex`<br>Resource: The ARN of the index (as it will exist after the operation completes) in the Amazon Web Services Region and account in which you're trying to create the index. Use the wildcard character (`*`) at the end of the string to match the eventual UUID. For example, the following `Resource` element restricts the role or user to creating an index in only the `us-east-2` Region of the specified account.<br>`"Resource": "arn:aws:resource-explorer-2:us-west-2:<account-id>:index/*"`<br>Alternatively, you can use `"Resource": "*"` to allow the role or user to create an index in any Region.<br>- Action: `iam:CreateServiceLinkedRole`<br>Resource: No specific resource (\*).<br>This permission is required only the first time you create an index to turn on Resource Explorer in the account. Resource Explorer uses this to create the [service-linked role needed to index the resources in your account](https://docs.aws.amazon.com/resource-explorer/latest/userguide/security_iam_service-linked-roles.html). Resource Explorer uses the same service-linked role for all additional indexes you create afterwards.
- HTTP: `POST /CreateIndex`
- CLI: `aws resource-explorer-2 create-index`
- boto3: `create_index` (client `resource-explorer-2`)
- IAM actions: `resource-explorer-2:CreateIndex`, `resource-explorer-2:TagResource`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `iam:CreateServiceLinkedRole`
- Idempotent

Request (`CreateIndexInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ClientToken` | string | body | no |  | This value helps ensure idempotency. Resource Explorer uses this value to prevent the accidental creation of duplicate versions. We recommend that you generate a [UUID-type value](https://wikipedia.org/wiki/Universally_unique_identifier) to ensure the uniqueness of your index. |
| `Tags` | map<string, string> | body | no | sensitive | The specified tags are attached only to the index created in this Amazon Web Services Region. The tags aren't attached to any of the resources listed in the index. |

Response (`CreateIndexOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The ARN of the new local index for the Region. You can reference this ARN in IAM permission policies to authorize the following operations: DeleteIndex \| GetIndex \| UpdateIndexType \| CreateView |
| `State` | string | body |  | Indicates the current state of the index. You can check for changes to the state for asynchronous operations by calling the GetIndex operation.<br>Note:<br>The state can remain in the `CREATING` or `UPDATING` state for several hours as Resource Explorer discovers the information about your resources and populates the index. |
| `CreatedAt` | timestamp | body |  | The date and timestamp when the index was created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateResourceExplorerSetup`

- Creates a Resource Explorer setup configuration across multiple Amazon Web Services Regions. This operation sets up indexes and views in the specified Regions. This operation can also be used to set an aggregator Region for cross-Region resource search.
- HTTP: `POST /CreateResourceExplorerSetup`
- CLI: `aws resource-explorer-2 create-resource-explorer-setup`
- boto3: `create_resource_explorer_setup` (client `resource-explorer-2`)
- IAM actions: `resource-explorer-2:CreateResourceExplorerSetup`
- Idempotent

Request (`CreateResourceExplorerSetupInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RegionList` | list<string> | body | yes | length 1.. | A list of Amazon Web Services Regions where Resource Explorer should be configured. Each Region in the list will have a user-owned index created. |
| `AggregatorRegions` | list<string> | body | no | length 0..1 | A list of Amazon Web Services Regions that should be configured as aggregator Regions. Aggregator Regions receive replicated index information from all other Regions where there is a user-owned index. |
| `ViewName` | string | body | yes | pattern `^[a-zA-Z0-9-]{1,64}$` | The name for the view to be created as part of the Resource Explorer setup. The view name must be unique within the Amazon Web Services account and Region. |

Response (`CreateResourceExplorerSetupOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TaskId` | string | body | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier for the setup task. Use this ID with `GetResourceExplorerSetup` to monitor the progress of the configuration operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateView`

- Creates a view that users can query by using the Search operation. Results from queries that you make using this view include only resources that match the view's `Filters`. For more information about Amazon Web Services Resource Explorer views, see [Managing views](https://docs.aws.amazon.com/resource-explorer/latest/userguide/manage-views.html) in the Amazon Web Services Resource Explorer User Guide.<br>Only the principals with an IAM identity-based policy that grants `Allow` to the `Search` action on a `Resource` with the [Amazon resource name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of this view can Search using views you create with this operation.
- HTTP: `POST /CreateView`
- CLI: `aws resource-explorer-2 create-view`
- boto3: `create_view` (client `resource-explorer-2`)
- IAM actions: `resource-explorer-2:CreateView`, `resource-explorer-2:TagResource`

Request (`CreateViewInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ClientToken` | string | body | no | length 1..2048 | This value helps ensure idempotency. Resource Explorer uses this value to prevent the accidental creation of duplicate versions. We recommend that you generate a [UUID-type value](https://wikipedia.org/wiki/Universally_unique_identifier) to ensure the uniqueness of your views. |
| `ViewName` | string | body | yes | pattern `^[a-zA-Z0-9\-]{1,64}$` | The name of the new view. This name appears in the list of views in Resource Explorer.<br>The name must be no more than 64 characters long, and can include letters, digits, and the dash (-) character. The name must be unique within its Amazon Web Services Region. |
| `IncludedProperties` | list<[IncludedProperty](shapes-1.md#includedproperty)> | body | no |  | Specifies optional fields that you want included in search results from this view. It is a list of objects that each describe a field to include.<br>The default is an empty list, with no optional fields included in the results. |
| `Scope` | string | body | no | length 1..2048 | The root ARN of the account, an organizational unit (OU), or an organization ARN. If left empty, the default is account. |
| `Filters` | [SearchFilter](shapes-1.md#searchfilter) | body | no | sensitive | An array of strings that specify which resources are included in the results of queries made using this view. When you use this view in a Search operation, the filter string is combined with the search's `QueryString` parameter using a logical `AND` operator.<br>For information about the supported syntax, see [Search query reference for Resource Explorer](https://docs.aws.amazon.com/resource-explorer/latest/userguide/using-search-query-syntax.html) in the Amazon Web Services Resource Explorer User Guide.<br>Important:<br>This query string in the context of this operation supports only [filter prefixes](https://docs.aws.amazon.com/resource-explorer/latest/userguide/using-search-query-syntax.html#query-syntax-filters) with optional [operators](https://docs.aws.amazon.com/resource-explorer/latest/userguide/using-search-query-syntax.html#query-syntax-operators). It doesn't support free-form text. For example, the string `region:us* service:ec2 -tag:stage=prod` includes all Amazon EC2 resources in any Amazon Web Services Region that begins with the letters `us` and is not tagged with a key `Stage` that has the value `prod`. |
| `Tags` | map<string, string> | body | no | sensitive | Tag key and value pairs that are attached to the view. |

Response (`CreateViewOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `View` | [View](shapes-1.md#view) | body |  | A structure that contains the details about the new view. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteIndex`

- Deletes the specified index and turns off Amazon Web Services Resource Explorer in the specified Amazon Web Services Region. When you delete an index, Resource Explorer stops discovering and indexing resources in that Region. Resource Explorer also deletes all views in that Region. These actions occur as asynchronous background tasks. You can check to see when the actions are complete by using the GetIndex operation and checking the `Status` response value.<br>Note:<br>If the index you delete is the aggregator index for the Amazon Web Services account, you must wait 24 hours before you can promote another local index to be the aggregator index for the account. Users can't perform account-wide searches using Resource Explorer until another aggregator index is configured.
- HTTP: `POST /DeleteIndex`
- CLI: `aws resource-explorer-2 delete-index`
- boto3: `delete_index` (client `resource-explorer-2`)
- IAM actions: `resource-explorer-2:DeleteIndex`
- Idempotent

Request (`DeleteIndexInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Arn` | string | body | yes |  | The [Amazon resource name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the index that you want to delete. |

Response (`DeleteIndexOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The [Amazon resource name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the index that you successfully started the deletion process.<br>Note:<br>This operation is asynchronous. To check its status, call the GetIndex operation. |
| `State` | string | body |  | Indicates the current state of the index. |
| `LastUpdatedAt` | timestamp | body |  | The date and time when you last updated this index. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteResourceExplorerSetup`

- Deletes a Resource Explorer setup configuration. This operation removes indexes and views from the specified Regions or all Regions where Resource Explorer is configured.
- HTTP: `POST /DeleteResourceExplorerSetup`
- CLI: `aws resource-explorer-2 delete-resource-explorer-setup`
- boto3: `delete_resource_explorer_setup` (client `resource-explorer-2`)
- IAM actions: `resource-explorer-2:DeleteResourceExplorerSetup`
- Idempotent

Request (`DeleteResourceExplorerSetupInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RegionList` | list<string> | body | no |  | A list of Amazon Web Services Regions from which to delete the Resource Explorer configuration. If not specified, the operation uses the `DeleteInAllRegions` parameter to determine scope. |
| `DeleteInAllRegions` | boolean | body | no |  | Specifies whether to delete Resource Explorer configuration from all Regions where it is currently enabled. If this parameter is set to `true`, a value for `RegionList` must not be provided. Otherwise, the operation fails with a `ValidationException` error. |

Response (`DeleteResourceExplorerSetupOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TaskId` | string | body | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier for the deletion task. Use this ID with `GetResourceExplorerSetup` to monitor the progress of the deletion operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteView`

- Deletes the specified view.<br>If the specified view is the default view for its Amazon Web Services Region, then all Search operations in that Region must explicitly specify the view to use until you configure a new default by calling the AssociateDefaultView operation.
- HTTP: `POST /DeleteView`
- CLI: `aws resource-explorer-2 delete-view`
- boto3: `delete_view` (client `resource-explorer-2`)
- IAM actions: `resource-explorer-2:DeleteView`
- Idempotent

Request (`DeleteViewInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ViewArn` | string | body | yes | length 1..1011 | The [Amazon resource name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the view that you want to delete. |

Response (`DeleteViewOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ViewArn` | string | body |  | The [Amazon resource name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the view that you successfully deleted. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception), [`ValidationException`](shapes-1.md#validationexception)

### `DisassociateDefaultView`

- After you call this operation, the affected Amazon Web Services Region no longer has a default view. All Search operations in that Region must explicitly specify a view or the operation fails. You can configure a new default by calling the AssociateDefaultView operation.<br>If an Amazon Web Services Region doesn't have a default view configured, then users must explicitly specify a view with every `Search` operation performed in that Region.
- HTTP: `POST /DisassociateDefaultView`
- CLI: `aws resource-explorer-2 disassociate-default-view`
- boto3: `disassociate_default_view` (client `resource-explorer-2`)
- IAM actions: `resource-explorer-2:DisassociateDefaultView`
- Idempotent

Request: none

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetAccountLevelServiceConfiguration`

- Retrieves the status of your account's Amazon Web Services service access, and validates the service linked role required to access the multi-account search feature. Only the management account can invoke this API call.
- HTTP: `POST /GetAccountLevelServiceConfiguration`
- CLI: `aws resource-explorer-2 get-account-level-service-configuration`
- boto3: `get_account_level_service_configuration` (client `resource-explorer-2`)
- IAM actions: `resource-explorer-2:GetAccountLevelServiceConfiguration`
- Read-only

Request: none

Response (`GetAccountLevelServiceConfigurationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `OrgConfiguration` | [OrgConfiguration](shapes-1.md#orgconfiguration) | body |  | Details about the organization, and whether configuration is `ENABLED` or `DISABLED`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `GetDefaultView`

- Retrieves the Amazon Resource Name (ARN) of the view that is the default for the Amazon Web Services Region in which you call this operation. You can then call GetView to retrieve the details of that view.
- HTTP: `POST /GetDefaultView`
- CLI: `aws resource-explorer-2 get-default-view`
- boto3: `get_default_view` (client `resource-explorer-2`)
- IAM actions: `resource-explorer-2:GetDefaultView`
- Read-only

Request: none

Response (`GetDefaultViewOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ViewArn` | string | body |  | The [Amazon resource name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the view that is the current default for the Amazon Web Services Region in which you called this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetIndex`

- Retrieves details about the Amazon Web Services Resource Explorer index in the Amazon Web Services Region in which you invoked the operation.
- HTTP: `POST /GetIndex`
- CLI: `aws resource-explorer-2 get-index`
- boto3: `get_index` (client `resource-explorer-2`)
- IAM actions: `resource-explorer-2:GetIndex`

Request: none

Response (`GetIndexOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The [Amazon resource name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the index. |
| `Type` | string | body |  | The type of the index in this Region. For information about the aggregator index and how it differs from a local index, see [Turning on cross-Region search by creating an aggregator index](https://docs.aws.amazon.com/resource-explorer/latest/userguide/manage-aggregator-region.html). |
| `State` | string | body |  | The current state of the index in this Amazon Web Services Region. |
| `ReplicatingFrom` | list<string> | body |  | This response value is present only if this index is `Type=AGGREGATOR`.<br>A list of the Amazon Web Services Regions that replicate their content to the index in this Region. |
| `ReplicatingTo` | list<string> | body |  | This response value is present only if this index is `Type=LOCAL`.<br>The Amazon Web Services Region that contains the aggregator index, if one exists. If an aggregator index does exist then the Region in which you called this operation replicates its index information to the Region specified in this response value. |
| `CreatedAt` | timestamp | body |  | The date and time when the index was originally created. |
| `LastUpdatedAt` | timestamp | body |  | The date and time when the index was last updated. |
| `Tags` | map<string, string> | body | sensitive | Tag key and value pairs that are attached to the index. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetManagedView`

- Retrieves details of the specified [Amazon Web Services-managed view](https://docs.aws.amazon.com/resource-explorer/latest/userguide/aws-managed-views.html).
- HTTP: `POST /GetManagedView`
- CLI: `aws resource-explorer-2 get-managed-view`
- boto3: `get_managed_view` (client `resource-explorer-2`)
- IAM actions: `resource-explorer-2:GetManagedView`
- Read-only

Request (`GetManagedViewInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ManagedViewArn` | string | body | yes | length 1..1011 | The Amazon resource name (ARN) of the managed view. |

Response (`GetManagedViewOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ManagedView` | [ManagedView](shapes-1.md#managedview) | body |  | Details about the specified managed view. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetResourceExplorerSetup`

- Retrieves the status and details of a Resource Explorer setup operation. This operation returns information about the progress of creating or deleting Resource Explorer configurations across Regions.
- HTTP: `POST /GetResourceExplorerSetup`
- CLI: `aws resource-explorer-2 get-resource-explorer-setup`
- boto3: `get_resource_explorer_setup` (client `resource-explorer-2`)
- IAM actions: `resource-explorer-2:GetResourceExplorerSetup`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `Regions`
- Read-only

Request (`GetResourceExplorerSetupInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TaskId` | string | body | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the setup task to retrieve status information for. This ID is returned by `CreateResourceExplorerSetup` or `DeleteResourceExplorerSetup` operations. |
| `MaxResults` | integer | body | no | range 1..100 | The maximum number of Region status results to return in a single response. Valid values are between `1` and `100`. |
| `NextToken` | string | body | no | length 1..2048 | The pagination token from a previous `GetResourceExplorerSetup` response. Use this token to retrieve the next set of results. |

Response (`GetResourceExplorerSetupOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Regions` | list<[RegionStatus](shapes-1.md#regionstatus)> | body |  | A list of Region status objects that describe the current state of Resource Explorer configuration in each Region. |
| `NextToken` | string | body | length 1..2048 | The pagination token to use in a subsequent `GetResourceExplorerSetup` request to retrieve the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetServiceIndex`

- Retrieves information about the Resource Explorer index in the current Amazon Web Services Region. This operation returns the ARN and type of the index if one exists.
- HTTP: `POST /GetServiceIndex`
- CLI: `aws resource-explorer-2 get-service-index`
- boto3: `get_service_index` (client `resource-explorer-2`)
- IAM actions: `resource-explorer-2:GetServiceIndex`
- Read-only

Request: none

Response (`GetServiceIndexOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The Amazon Resource Name (ARN) of the Resource Explorer index in the current Region. |
| `Type` | string | body |  | The type of the index. Valid values are `LOCAL` (contains resources from the current Region only) or `AGGREGATOR` (contains replicated resource information from all Regions). |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetServiceView`

- Retrieves details about a specific Resource Explorer service view. This operation returns the configuration and properties of the specified view.
- HTTP: `POST /GetServiceView`
- CLI: `aws resource-explorer-2 get-service-view`
- boto3: `get_service_view` (client `resource-explorer-2`)
- IAM actions: `resource-explorer-2:GetServiceView`
- Read-only

Request (`GetServiceViewInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ServiceViewArn` | string | body | yes | length 1..1011 | The Amazon Resource Name (ARN) of the service view to retrieve details for. |

Response (`GetServiceViewOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `View` | [ServiceView](shapes-1.md#serviceview) | body |  | A `ServiceView` object that contains the details and configuration of the requested service view. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetView`

- Retrieves details of the specified view.
- HTTP: `POST /GetView`
- CLI: `aws resource-explorer-2 get-view`
- boto3: `get_view` (client `resource-explorer-2`)
- IAM actions: `resource-explorer-2:GetView`
- Read-only

Request (`GetViewInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ViewArn` | string | body | yes | length 1..1011 | The [Amazon resource name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the view that you want information about. |

Response (`GetViewOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `View` | [View](shapes-1.md#view) | body |  | A structure that contains the details for the requested view. |
| `Tags` | map<string, string> | body | sensitive | Tag key and value pairs that are attached to the view. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListIndexes`

- Retrieves a list of all of the indexes in Amazon Web Services Regions that are currently collecting resource information for Amazon Web Services Resource Explorer.
- HTTP: `POST /ListIndexes`
- CLI: `aws resource-explorer-2 list-indexes`
- boto3: `list_indexes` (client `resource-explorer-2`)
- IAM actions: `resource-explorer-2:ListIndexes`
- Paginated: inputToken `NextToken`, pageSize `MaxResults`, outputToken `NextToken`, items `Indexes`
- Read-only

Request (`ListIndexesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Type` | string | body | no |  | If specified, limits the output to only indexes of the specified Type, either `LOCAL` or `AGGREGATOR`.<br>Use this option to discover the aggregator index for your account. |
| `Regions` | list<string> | body | no | length 0..20 | If specified, limits the response to only information about the index in the specified list of Amazon Web Services Regions. |
| `MaxResults` | integer | body | no | range 1..100 | The maximum number of results that you want included on each page of the response. If you do not include this parameter, it defaults to a value appropriate to the operation. If additional items exist beyond those included in the current response, the `NextToken` response element is present and has a value (is not null). Include that value as the `NextToken` request parameter in the next call to the operation to get the next part of the results.<br>Note:<br>An API operation can return fewer results than the maximum even when there are more results available. You should check `NextToken` after every operation to ensure that you receive all of the results. |
| `NextToken` | string | body | no | length 1..2048 | The parameter for receiving additional results if you receive a `NextToken` response in a previous request. A `NextToken` response indicates that more output is available. Set this parameter to the value of the previous call's `NextToken` response to indicate where the output should continue from. The pagination tokens expire after 24 hours. |

Response (`ListIndexesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Indexes` | list<[Index](shapes-1.md#index)> | body |  | A structure that contains the details and status of each index. |
| `NextToken` | string | body |  | If present, indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the `NextToken` response element comes back as `null`. The pagination tokens expire after 24 hours. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListIndexesForMembers`

- Retrieves a list of a member's indexes in all Amazon Web Services Regions that are currently collecting resource information for Amazon Web Services Resource Explorer. Only the management account or a delegated administrator with service access enabled can invoke this API call.
- HTTP: `POST /ListIndexesForMembers`
- CLI: `aws resource-explorer-2 list-indexes-for-members`
- boto3: `list_indexes_for_members` (client `resource-explorer-2`)
- IAM actions: `resource-explorer-2:ListIndexesForMembers`
- Paginated: inputToken `NextToken`, pageSize `MaxResults`, outputToken `NextToken`, items `Indexes`
- Read-only

Request (`ListIndexesForMembersInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountIdList` | list<string> | body | yes | length 1..10 | The account IDs will limit the output to only indexes from these accounts. |
| `MaxResults` | integer | body | no | range 1..10 | The maximum number of results that you want included on each page of the response. If you do not include this parameter, it defaults to a value appropriate to the operation. If additional items exist beyond those included in the current response, the `NextToken` response element is present and has a value (is not null). Include that value as the `NextToken` request parameter in the next call to the operation to get the next part of the results.<br>Note:<br>An API operation can return fewer results than the maximum even when there are more results available. You should check `NextToken` after every operation to ensure that you receive all of the results. |
| `NextToken` | string | body | no | length 1..2048 | The parameter for receiving additional results if you receive a `NextToken` response in a previous request. A `NextToken` response indicates that more output is available. Set this parameter to the value of the previous call's `NextToken` response to indicate where the output should continue from. The pagination tokens expire after 24 hours. |

Response (`ListIndexesForMembersOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Indexes` | list<[MemberIndex](shapes-1.md#memberindex)> | body |  | A structure that contains the details and status of each index. |
| `NextToken` | string | body |  | If present, indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the `NextToken` response element comes back as `null`. The pagination tokens expire after 24 hours. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListManagedViews`

- Lists the Amazon resource names (ARNs) of the [Amazon Web Services-managed views](https://docs.aws.amazon.com/resource-explorer/latest/userguide/aws-managed-views.html) available in the Amazon Web Services Region in which you call this operation.
- HTTP: `POST /ListManagedViews`
- CLI: `aws resource-explorer-2 list-managed-views`
- boto3: `list_managed_views` (client `resource-explorer-2`)
- IAM actions: `resource-explorer-2:ListManagedViews`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `ManagedViews`

Request (`ListManagedViewsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | body | no | range 1..50 | The maximum number of results that you want included on each page of the response. If you do not include this parameter, it defaults to a value appropriate to the operation. If additional items exist beyond those included in the current response, the `NextToken` response element is present and has a value (is not null). Include that value as the `NextToken` request parameter in the next call to the operation to get the next part of the results.<br>Note:<br>An API operation can return fewer results than the maximum even when there are more results available. You should check `NextToken` after every operation to ensure that you receive all of the results. |
| `NextToken` | string | body | no | length 1..2048 | The parameter for receiving additional results if you receive a `NextToken` response in a previous request. A `NextToken` response indicates that more output is available. Set this parameter to the value of the previous call's `NextToken` response to indicate where the output should continue from. The pagination tokens expire after 24 hours. |
| `ServicePrincipal` | string | body | no | length 1..1024 | Specifies a service principal name. If specified, then the operation only returns the managed views that are managed by the input service. |

Response (`ListManagedViewsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body |  | If present, indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the `NextToken` response element comes back as `null`. The pagination tokens expire after 24 hours. |
| `ManagedViews` | list<string> | body |  | The list of managed views available in the Amazon Web Services Region in which you called this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListResources`

- Returns a list of resources and their details that match the specified criteria. This query must use a view. If you don’t explicitly specify a view, then Resource Explorer uses the default view for the Amazon Web Services Region in which you call this operation.
- HTTP: `POST /ListResources`
- CLI: `aws resource-explorer-2 list-resources`
- boto3: `list_resources` (client `resource-explorer-2`)
- IAM actions: `resource-explorer-2:Search`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `Resources`
- Read-only

Request (`ListResourcesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Filters` | [SearchFilter](shapes-1.md#searchfilter) | body | no | sensitive | An array of strings that specify which resources are included in the results of queries made using this view. When you use this view in a Search operation, the filter string is combined with the search's `QueryString` parameter using a logical `AND` operator.<br>For information about the supported syntax, see [Search query reference for Resource Explorer](https://docs.aws.amazon.com/resource-explorer/latest/userguide/using-search-query-syntax.html) in the Amazon Web Services Resource Explorer User Guide.<br>Important:<br>This query string in the context of this operation supports only [filter prefixes](https://docs.aws.amazon.com/resource-explorer/latest/userguide/using-search-query-syntax.html#query-syntax-filters) with optional [operators](https://docs.aws.amazon.com/resource-explorer/latest/userguide/using-search-query-syntax.html#query-syntax-operators). It doesn't support free-form text. For example, the string `region:us* service:ec2 -tag:stage=prod` includes all Amazon EC2 resources in any Amazon Web Services Region that begins with the letters `us` and is not tagged with a key `Stage` that has the value `prod`. |
| `MaxResults` | integer | body | no | range 1..1000 | The maximum number of results that you want included on each page of the response. If you do not include this parameter, it defaults to a value appropriate to the operation. If additional items exist beyond those included in the current response, the `NextToken` response element is present and has a value (is not null). Include that value as the `NextToken` request parameter in the next call to the operation to get the next part of the results.<br>Note:<br>An API operation can return fewer results than the maximum even when there are more results available. You should check `NextToken` after every operation to ensure that you receive all of the results. |
| `ViewArn` | string | body | no | length 0..1000 | Specifies the Amazon resource name (ARN) of the view to use for the query. If you don't specify a value for this parameter, then the operation automatically uses the default view for the Amazon Web Services Region in which you called this operation. If the Region either doesn't have a default view or if you don't have permission to use the default view, then the operation fails with a 401 Unauthorized exception. |
| `NextToken` | string | body | no | length 1..2048 | The parameter for receiving additional results if you receive a `NextToken` response in a previous request. A `NextToken` response indicates that more output is available. Set this parameter to the value of the previous call's `NextToken` response to indicate where the output should continue from. The pagination tokens expire after 24 hours.<br>Note:<br>The `ListResources` operation does not generate a `NextToken` if you set `MaxResults` to 1000. |

Response (`ListResourcesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Resources` | list<[Resource](shapes-1.md#resource)> | body |  | The list of structures that describe the resources that match the query. |
| `NextToken` | string | body | length 1..2048 | If present, indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the `NextToken` response element comes back as `null`. The pagination tokens expire after 24 hours. |
| `ViewArn` | string | body | length 1..1011 | The Amazon resource name (ARN) of the view that this operation used to perform the search. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListServiceIndexes`

- Lists all Resource Explorer indexes across the specified Amazon Web Services Regions. This operation returns information about indexes including their ARNs, types, and Regions.
- HTTP: `POST /ListServiceIndexes`
- CLI: `aws resource-explorer-2 list-service-indexes`
- boto3: `list_service_indexes` (client `resource-explorer-2`)
- IAM actions: `resource-explorer-2:ListServiceIndexes`
- Paginated: inputToken `NextToken`, pageSize `MaxResults`, outputToken `NextToken`, items `Indexes`
- Read-only

Request (`ListServiceIndexesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Regions` | list<string> | body | no | length 0..20 | A list of Amazon Web Services Regions to include in the search for indexes. If not specified, indexes from all Regions are returned. |
| `MaxResults` | integer | body | no | range 1..100 | The maximum number of index results to return in a single response. Valid values are between `1` and `100`. |
| `NextToken` | string | body | no | length 1..2048 | The pagination token from a previous `ListServiceIndexes` response. Use this token to retrieve the next set of results. |

Response (`ListServiceIndexesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Indexes` | list<[Index](shapes-1.md#index)> | body |  | A list of `Index` objects that describe the Resource Explorer indexes found in the specified Regions. |
| `NextToken` | string | body |  | The pagination token to use in a subsequent `ListServiceIndexes` request to retrieve the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListServiceViews`

- Lists all Resource Explorer service views available in the current Amazon Web Services account. This operation returns the ARNs of available service views.
- HTTP: `POST /ListServiceViews`
- CLI: `aws resource-explorer-2 list-service-views`
- boto3: `list_service_views` (client `resource-explorer-2`)
- IAM actions: `resource-explorer-2:ListServiceViews`
- Paginated: inputToken `NextToken`, pageSize `MaxResults`, outputToken `NextToken`, items `ServiceViews`
- Read-only

Request (`ListServiceViewsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | body | no | range 1..50 | The maximum number of service view results to return in a single response. Valid values are between `1` and `50`. |
| `NextToken` | string | body | no |  | The pagination token from a previous `ListServiceViews` response. Use this token to retrieve the next set of results. |

Response (`ListServiceViewsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body |  | The pagination token to use in a subsequent `ListServiceViews` request to retrieve the next set of results. |
| `ServiceViews` | list<string> | body |  | A list of Amazon Resource Names (ARNs) for the service views available in the current Amazon Web Services account. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListStreamingAccessForServices`

- Returns a list of Amazon Web Services services that have been granted streaming access to your Resource Explorer data. Streaming access allows Amazon Web Services services to receive real-time updates about your resources as they are indexed by Resource Explorer.
- HTTP: `POST /ListStreamingAccessForServices`
- CLI: `aws resource-explorer-2 list-streaming-access-for-services`
- boto3: `list_streaming_access_for_services` (client `resource-explorer-2`)
- IAM actions: `resource-explorer-2:ListStreamingAccessForServices`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `StreamingAccessForServices`

Request (`ListStreamingAccessForServicesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | body | no | range 1..50 | The maximum number of streaming access entries to return in the response. If there are more results available, the response includes a NextToken value that you can use in a subsequent call to get the next set of results. The value must be between 1 and 50. If you don't specify a value, the default is 50. |
| `NextToken` | string | body | no |  | The parameter for receiving additional results if you receive a `NextToken` response in a previous request. A `NextToken` response indicates that more output is available. Set this parameter to the value of the previous call's `NextToken` response to indicate where the output should continue from. The pagination tokens expire after 24 hours. |

Response (`ListStreamingAccessForServicesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `StreamingAccessForServices` | list<[StreamingAccessDetails](shapes-1.md#streamingaccessdetails)> | body |  | A list of Amazon Web Services services that have streaming access to your Resource Explorer data, including details about when the access was granted. |
| `NextToken` | string | body |  | If present, indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the `NextToken` response element comes back as `null`. The pagination tokens expire after 24 hours. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListSupportedResourceTypes`

- Retrieves a list of all resource types currently supported by Amazon Web Services Resource Explorer.
- HTTP: `POST /ListSupportedResourceTypes`
- CLI: `aws resource-explorer-2 list-supported-resource-types`
- boto3: `list_supported_resource_types` (client `resource-explorer-2`)
- IAM actions: `resource-explorer-2:ListSupportedResourceTypes`
- Paginated: inputToken `NextToken`, pageSize `MaxResults`, outputToken `NextToken`, items `ResourceTypes`
- Read-only

Request (`ListSupportedResourceTypesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | body | no |  | The parameter for receiving additional results if you receive a `NextToken` response in a previous request. A `NextToken` response indicates that more output is available. Set this parameter to the value of the previous call's `NextToken` response to indicate where the output should continue from. The pagination tokens expire after 24 hours. |
| `MaxResults` | integer | body | no | range 1..1000 | The maximum number of results that you want included on each page of the response. If you do not include this parameter, it defaults to a value appropriate to the operation. If additional items exist beyond those included in the current response, the `NextToken` response element is present and has a value (is not null). Include that value as the `NextToken` request parameter in the next call to the operation to get the next part of the results.<br>Note:<br>An API operation can return fewer results than the maximum even when there are more results available. You should check `NextToken` after every operation to ensure that you receive all of the results. |

Response (`ListSupportedResourceTypesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ResourceTypes` | list<[SupportedResourceType](shapes-1.md#supportedresourcetype)> | body |  | The list of resource types supported by Resource Explorer. |
| `NextToken` | string | body |  | If present, indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the `NextToken` response element comes back as `null`. The pagination tokens expire after 24 hours. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- Lists the tags that are attached to the specified resource.
- HTTP: `GET /tags/{resourceArn}`
- CLI: `aws resource-explorer-2 list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `resource-explorer-2`)
- IAM actions: `resource-explorer-2:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes |  | The [Amazon resource name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the view or index that you want to attach tags to. |

Response (`ListTagsForResourceOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Tags` | map<string, string> | body | sensitive | The tag key and value pairs that you want to attach to the specified view or index. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListViews`

- Lists the [Amazon resource names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the views available in the Amazon Web Services Region in which you call this operation.<br>Note:<br>Always check the `NextToken` response parameter for a `null` value when calling a paginated operation. These operations can occasionally return an empty set of results even when there are more results available. The `NextToken` response parameter value is `null` only when there are no more results to display.
- HTTP: `POST /ListViews`
- CLI: `aws resource-explorer-2 list-views`
- boto3: `list_views` (client `resource-explorer-2`)
- IAM actions: `resource-explorer-2:ListViews`
- Paginated: inputToken `NextToken`, pageSize `MaxResults`, outputToken `NextToken`, items `Views`
- Read-only

Request (`ListViewsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | body | no |  | The parameter for receiving additional results if you receive a `NextToken` response in a previous request. A `NextToken` response indicates that more output is available. Set this parameter to the value of the previous call's `NextToken` response to indicate where the output should continue from. The pagination tokens expire after 24 hours. |
| `MaxResults` | integer | body | no | range 1..50 | The maximum number of results that you want included on each page of the response. If you do not include this parameter, it defaults to a value appropriate to the operation. If additional items exist beyond those included in the current response, the `NextToken` response element is present and has a value (is not null). Include that value as the `NextToken` request parameter in the next call to the operation to get the next part of the results.<br>Note:<br>An API operation can return fewer results than the maximum even when there are more results available. You should check `NextToken` after every operation to ensure that you receive all of the results. |

Response (`ListViewsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Views` | list<string> | body |  | The list of views available in the Amazon Web Services Region in which you called this operation. |
| `NextToken` | string | body |  | If present, indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the `NextToken` response element comes back as `null`. The pagination tokens expire after 24 hours. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `Search`

- Searches for resources and displays details about all resources that match the specified criteria. You must specify a query string.<br>All search queries must use a view. If you don't explicitly specify a view, then Amazon Web Services Resource Explorer uses the default view for the Amazon Web Services Region in which you call this operation. The results are the logical intersection of the results that match both the `QueryString` parameter supplied to this operation and the `SearchFilter` parameter attached to the view.<br>For the complete syntax supported by the `QueryString` parameter, see [Search query syntax reference for Resource Explorer](https://docs.aws.amazon.com/resource-explorer/latest/APIReference/about-query-syntax.html).<br>If your search results are empty, or are missing results that you think should be there, see [Troubleshooting Resource Explorer search](https://docs.aws.amazon.com/resource-explorer/latest/userguide/troubleshooting_search.html).
- HTTP: `POST /Search`
- CLI: `aws resource-explorer-2 search`
- boto3: `search` (client `resource-explorer-2`)
- IAM actions: `resource-explorer-2:Search`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `Resources`
- Read-only

Request (`SearchInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `QueryString` | string | body | yes | length 0..1280; sensitive | A string that includes keywords and filters that specify the resources that you want to include in the results.<br>For the complete syntax supported by the `QueryString` parameter, see [Search query syntax reference for Resource Explorer](https://docs.aws.amazon.com/resource-explorer/latest/userguide/using-search-query-syntax.html).<br>The search is completely case insensitive. You can specify an empty string to return all results up to the limit of 1,000 total results.<br>Note:<br>The operation can return only the first 1,000 results. If the resource you want is not included, then use a different value for `QueryString` to refine the results. |
| `MaxResults` | integer | body | no | range 1..1000 | The maximum number of results that you want included on each page of the response. If you do not include this parameter, it defaults to a value appropriate to the operation. If additional items exist beyond those included in the current response, the `NextToken` response element is present and has a value (is not null). Include that value as the `NextToken` request parameter in the next call to the operation to get the next part of the results.<br>Note:<br>An API operation can return fewer results than the maximum even when there are more results available. You should check `NextToken` after every operation to ensure that you receive all of the results. |
| `ViewArn` | string | body | no | length 0..1000 | Specifies the [Amazon resource name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the view to use for the query. If you don't specify a value for this parameter, then the operation automatically uses the default view for the Amazon Web Services Region in which you called this operation. If the Region either doesn't have a default view or if you don't have permission to use the default view, then the operation fails with a `401 Unauthorized` exception. |
| `NextToken` | string | body | no | length 1..2048 | The parameter for receiving additional results if you receive a `NextToken` response in a previous request. A `NextToken` response indicates that more output is available. Set this parameter to the value of the previous call's `NextToken` response to indicate where the output should continue from. The pagination tokens expire after 24 hours. |

Response (`SearchOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Resources` | list<[Resource](shapes-1.md#resource)> | body |  | The list of structures that describe the resources that match the query. |
| `NextToken` | string | body | length 1..2048 | If present, indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the `NextToken` response element comes back as `null`. The pagination tokens expire after 24 hours. |
| `ViewArn` | string | body | length 1..1011 | The [Amazon resource name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the view that this operation used to perform the search. |
| `Count` | [ResourceCount](shapes-1.md#resourcecount) | body |  | The number of resources that match the query. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Adds one or more tag key and value pairs to an Amazon Web Services Resource Explorer view or index.
- HTTP: `POST /tags/{resourceArn}`
- CLI: `aws resource-explorer-2 tag-resource`
- boto3: `tag_resource` (client `resource-explorer-2`)
- IAM actions: `resource-explorer-2:TagResource`
- Idempotent

Request (`TagResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the view or index that you want to attach tags to. |
| `Tags` | map<string, string> | body | no | sensitive | A list of tag key and value pairs that you want to attach to the specified view or index. |

Response (`TagResourceOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Removes one or more tag key and value pairs from an Amazon Web Services Resource Explorer view or index.
- HTTP: `DELETE /tags/{resourceArn}`
- CLI: `aws resource-explorer-2 untag-resource`
- boto3: `untag_resource` (client `resource-explorer-2`)
- IAM actions: `resource-explorer-2:UntagResource`

Request (`UntagResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the view or index that you want to remove tags from. |
| `tagKeys` | list<string> | query `tagKeys` | yes | sensitive | A list of the keys for the tags that you want to remove from the specified view or index. |

Response (`UntagResourceOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateIndexType`

- Changes the type of the index from one of the following types to the other. For more information about indexes and the role they perform in Amazon Web Services Resource Explorer, see [Turning on cross-Region search by creating an aggregator index](https://docs.aws.amazon.com/resource-explorer/latest/userguide/manage-aggregator-region.html) in the Amazon Web Services Resource Explorer User Guide.<br>- `AGGREGATOR` index type<br>The index contains information about resources from all Amazon Web Services Regions in the Amazon Web Services account in which you've created a Resource Explorer index. Resource information from all other Regions is replicated to this Region's index.<br>When you change the index type to `AGGREGATOR`, Resource Explorer turns on replication of all discovered resource information from the other Amazon Web Services Regions in your account to this index. You can then, from this Region only, perform resource search queries that span all Amazon Web Services Regions in the Amazon Web Services account. Turning on replication from all other Regions is performed by asynchronous background tasks. You can check the status of the asynchronous tasks by using the GetIndex operation. When the asynchronous tasks complete, the `Status` response of that operation changes from `UPDATING` to `ACTIVE`. After that, you can start to see results from other Amazon Web Services Regions in query results. However, it can take several hours for replication from all other Regions to complete.<br>Important:<br>You can have only one aggregator index per Amazon Web Services account. Before you can promote a different index to be the aggregator index for the account, you must first demote the existing aggregator index to type `LOCAL`.<br>- `LOCAL` index type<br>The index contains information about resources in only the Amazon Web Services Region in which the index exists. If an aggregator index in another Region exists, then information in this local index is replicated to the aggregator index.<br>When you change the index type to `LOCAL`, Resource Explorer turns off the replication of resource information from all other Amazon Web Services Regions in the Amazon Web Services account to this Region. The aggregator index remains in the `UPDATING` state until all replication with other Regions successfully stops. You can check the status of the asynchronous task by using the GetIndex operation. When Resource Explorer successfully stops all replication with other Regions, the `Status` response of that operation changes from `UPDATING` to `ACTIVE`. Separately, the resource information from other Regions that was previously stored in the index is deleted within 30 days by another background task. Until that asynchronous task completes, some results from other Regions can continue to appear in search results.<br>Important:<br>After you demote an aggregator index to a local index, you must wait 24 hours before you can promote another index to be the new aggregator index for the account.
- HTTP: `POST /UpdateIndexType`
- CLI: `aws resource-explorer-2 update-index-type`
- boto3: `update_index_type` (client `resource-explorer-2`)
- IAM actions: `resource-explorer-2:UpdateIndexType`

Request (`UpdateIndexTypeInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Arn` | string | body | yes |  | The [Amazon resource name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the index that you want to update. |
| `Type` | string | body | yes |  | The type of the index. To understand the difference between `LOCAL` and `AGGREGATOR`, see [Turning on cross-Region search](https://docs.aws.amazon.com/resource-explorer/latest/userguide/manage-aggregator-region.html) in the Amazon Web Services Resource Explorer User Guide. |

Response (`UpdateIndexTypeOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The [Amazon resource name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the index that you updated. |
| `Type` | string | body |  | Specifies the type of the specified index after the operation completes. |
| `State` | string | body |  | Indicates the state of the request to update the index. This operation is asynchronous. Call the GetIndex operation to check for changes. |
| `LastUpdatedAt` | timestamp | body |  | The date and timestamp when the index was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateView`

- Modifies some of the details of a view. You can change the filter string and the list of included properties. You can't change the name of the view.
- HTTP: `POST /UpdateView`
- CLI: `aws resource-explorer-2 update-view`
- boto3: `update_view` (client `resource-explorer-2`)
- IAM actions: `resource-explorer-2:UpdateView`

Request (`UpdateViewInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ViewArn` | string | body | yes | length 1..1011 | The [Amazon resource name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the view that you want to modify. |
| `IncludedProperties` | list<[IncludedProperty](shapes-1.md#includedproperty)> | body | no |  | Specifies optional fields that you want included in search results from this view. It is a list of objects that each describe a field to include.<br>The default is an empty list, with no optional fields included in the results. |
| `Filters` | [SearchFilter](shapes-1.md#searchfilter) | body | no | sensitive | An array of strings that specify which resources are included in the results of queries made using this view. When you use this view in a Search operation, the filter string is combined with the search's `QueryString` parameter using a logical `AND` operator.<br>For information about the supported syntax, see [Search query reference for Resource Explorer](https://docs.aws.amazon.com/resource-explorer/latest/userguide/using-search-query-syntax.html) in the Amazon Web Services Resource Explorer User Guide.<br>Important:<br>This query string in the context of this operation supports only [filter prefixes](https://docs.aws.amazon.com/resource-explorer/latest/userguide/using-search-query-syntax.html#query-syntax-filters) with optional [operators](https://docs.aws.amazon.com/resource-explorer/latest/userguide/using-search-query-syntax.html#query-syntax-operators). It doesn't support free-form text. For example, the string `region:us* service:ec2 -tag:stage=prod` includes all Amazon EC2 resources in any Amazon Web Services Region that begins with the letters `us` and is not tagged with a key `Stage` that has the value `prod`. |

Response (`UpdateViewOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `View` | [View](shapes-1.md#view) | body |  | Details about the view that you changed with this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/resource-explorer-2/service/2022-07-28/resource-explorer-2-2022-07-28.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_resource-explorer-2.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation. "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/resource-explorer-2/2022-07-28/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/resource-explorer-2/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
