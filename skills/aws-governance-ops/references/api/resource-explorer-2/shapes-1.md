---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/resource-explorer-2/service/2022-07-28/resource-explorer-2-2022-07-28.json
---

# AWS Resource Explorer data types (resource-explorer-2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `resource-explorer-2`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/resource-explorer-2/service/2022-07-28/resource-explorer-2-2022-07-28.json#L19-L31 (shape `AccessDeniedException`, lines 19-31 of the model file, verbatim):

```json
    "com.amazonaws.resourceexplorer2#AccessDeniedException": {
      "type": "structure",
      "members": {
        "Message": {
          "target": "smithy.api#String"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>The credentials that you used to call this operation don't have the minimum required permissions.</p>",
        "smithy.api#error": "client",
        "smithy.api#httpError": 403
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- The credentials that you used to call this operation don't have the minimum required permissions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### BatchGetViewError

- Kind: structure
- A collection of error messages for any views that Amazon Web Services Resource Explorer couldn't retrieve details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ViewArn` | string | yes |  | The [Amazon resource name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the view for which Resource Explorer failed to retrieve details. |
| `ErrorMessage` | string | yes |  | The description of the error for the specified view. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- If you attempted to create a view, then the request failed because either you specified parameters that didn’t match the original request, or you attempted to create a view with a name that already exists in this Amazon Web Services Region.<br>If you attempted to create an index, then the request failed because either you specified parameters that didn't match the original request, or an index already exists in the current Amazon Web Services Region.<br>If you attempted to update an index type to `AGGREGATOR`, then the request failed because you already have an `AGGREGATOR` index in a different Amazon Web Services Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |

### ErrorDetails

- Kind: structure
- Contains information about an error that occurred during a Resource Explorer setup operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | string | no |  | The error code that identifies the type of error that occurred. |
| `Message` | string | no |  | A human-readable description of the error that occurred. |

### IncludedProperty

- Kind: structure
- Information about an additional property that describes a resource, that you can optionally include in the view. This lets you view that property in search results, and filter your search results based on the value of the property.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..1011 | The name of the property that is included in this view.<br>You can specify the following property names for this field:<br>- `tags` |

### Index

- Kind: structure
- An index is the data store used by Amazon Web Services Resource Explorer to hold information about your Amazon Web Services resources that the service discovers. Creating an index in an Amazon Web Services Region turns on Resource Explorer and lets it discover your resources.<br>By default, an index is local, meaning that it contains information about resources in only the same Region as the index. However, you can promote the index of one Region in the account by calling UpdateIndexType to convert it into an aggregator index. The aggregator index receives a replicated copy of the index information from all other Regions where Resource Explorer is turned on. This allows search operations in that Region to return results from all Regions in the account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Region` | string | no |  | The Amazon Web Services Region in which the index exists. |
| `Arn` | string | no |  | The [Amazon resource name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the index. |
| `Type` | string | no |  | The type of index. It can be one of the following values:<br>- `LOCAL` – The index contains information about resources from only the same Amazon Web Services Region.<br>- `AGGREGATOR` – Resource Explorer replicates copies of the indexed information about resources in all other Amazon Web Services Regions to the aggregator index. This lets search results in the Region with the aggregator index to include resources from all Regions in the account where Resource Explorer is turned on. |

### IndexStatus

- Kind: structure
- Contains information about the status of a Resource Explorer index operation in a specific Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | string | no |  | The current status of the index operation. Valid values are `SUCCEEDED`, `FAILED`, `IN_PROGRESS`, or `SKIPPED`. |
| `Index` | [Index](shapes-1.md#index) | no |  |  |
| `ErrorDetails` | [ErrorDetails](shapes-1.md#errordetails) | no |  | Details about any error that occurred during the index operation. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- The request failed because of internal service error. Try your request again later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ManagedView

- Kind: structure
- An Amazon Web Services-managed view is how other Amazon Web Services services can access resource information indexed by Resource Explorer for your Amazon Web Services account or organization with your consent. For more information, see [Managed views](https://docs.aws.amazon.com/resource-explorer/latest/userguide/aws-managed-views.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ManagedViewArn` | string | no |  | The [Amazon resource name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the managed view. |
| `ManagedViewName` | string | no |  | The name of the managed view. |
| `TrustedService` | string | no |  | The service principal of the Amazon Web Services service that created and manages the managed view. |
| `LastUpdatedAt` | timestamp | no |  | The date and time when this managed view was last modified. |
| `Owner` | string | no |  | The Amazon Web Services account that owns this managed view. |
| `Scope` | string | no |  | An [Amazon resource name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of an Amazon Web Services account or organization that specifies whether this managed view includes resources from only the specified Amazon Web Services account or all accounts in the specified organization. |
| `IncludedProperties` | list<[IncludedProperty](shapes-1.md#includedproperty)> | no |  | A structure that contains additional information about the managed view. |
| `Filters` | [SearchFilter](shapes-1.md#searchfilter) | no | sensitive |  |
| `ResourcePolicy` | string | no |  | The resource policy that defines access to the managed view. To learn more about this policy, review [Managed views](https://docs.aws.amazon.com/resource-explorer/latest/userguide/aws-managed-views.html). |
| `Version` | string | no |  | The version of the managed view. |

### MemberIndex

- Kind: structure
- An index is the data store used by Amazon Web Services Resource Explorer to hold information about your Amazon Web Services resources that the service discovers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | no |  | The account ID for the index. |
| `Region` | string | no |  | The Amazon Web Services Region in which the index exists. |
| `Arn` | string | no |  | The [Amazon resource name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the index. |
| `Type` | string | no |  | The type of index. It can be one of the following values:<br>- `LOCAL` – The index contains information about resources from only the same Amazon Web Services Region.<br>- `AGGREGATOR` – Resource Explorer replicates copies of the indexed information about resources in all other Amazon Web Services Regions to the aggregator index. This lets search results in the Region with the aggregator index to include resources from all Regions in the account where Resource Explorer is turned on. |

### OrgConfiguration

- Kind: structure
- This is a structure that contains the status of Amazon Web Services service access, and whether you have a valid service-linked role to enable multi-account search for your organization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AWSServiceAccessStatus` | string | yes |  | This value displays whether your Amazon Web Services service access is `ENABLED` or `DISABLED`. |
| `ServiceLinkedRole` | string | no |  | This value shows whether or not you have a valid a service-linked role required to start the multi-account search feature. |

### RegionStatus

- Kind: structure
- Contains information about the status of Resource Explorer configuration in a specific Amazon Web Services Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Region` | string | no | pattern `^[a-z-]+-[a-z]+-[0-9]$` | The Amazon Web Services Region for which this status information applies. |
| `Index` | [IndexStatus](shapes-1.md#indexstatus) | no |  | The status information for the Resource Explorer index in this Region. |
| `View` | [ViewStatus](shapes-1.md#viewstatus) | no |  | The status information for the Resource Explorer view in this Region. |

### Resource

- Kind: structure
- A resource in Amazon Web Services that Amazon Web Services Resource Explorer has discovered, and for which it has stored information in the index of the Amazon Web Services Region that contains the resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no |  | The [Amazon resource name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the resource. |
| `OwningAccountId` | string | no |  | The Amazon Web Services account that owns the resource. |
| `Region` | string | no |  | The Amazon Web Services Region in which the resource was created and exists. |
| `ResourceType` | string | no |  | The type of the resource. |
| `Service` | string | no |  | The Amazon Web Services service that owns the resource and is responsible for creating and updating it. |
| `CfnResourceType` | string | no |  | The CloudFormation resource type identifier for the resource, such as `AWS::EC2::Instance` or `AWS::S3::Bucket`. |
| `LastReportedAt` | timestamp | no |  | The date and time that Resource Explorer last queried this resource and updated the index with the latest information about the resource. |
| `Properties` | list<[ResourceProperty](shapes-1.md#resourceproperty)> | no |  | A structure with additional type-specific details about the resource. These properties can be added by turning on integration between Resource Explorer and other Amazon Web Services services. |

### ResourceCount

- Kind: structure
- Information about the number of results that match the query. At this time, Amazon Web Services Resource Explorer doesn't count more than 1,000 matches for any query. This structure provides information about whether the query exceeded this limit.<br>This field is included in every page when you paginate the results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TotalResources` | long | no |  | The number of resources that match the search query. This value can't exceed 1,000. If there are more than 1,000 resources that match the query, then only 1,000 are counted and the `Complete` field is set to false. We recommend that you refine your query to return a smaller number of results. |
| `Complete` | boolean | no |  | Indicates whether the `TotalResources` value represents an exhaustive count of search results.<br>- If `True`, it indicates that the search was exhaustive. Every resource that matches the query was counted.<br>- If `False`, then the search reached the limit of 1,000 matching results, and stopped counting. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- You specified a resource that doesn't exist. Check the ID or ARN that you used to identity the resource, and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ResourceProperty

- Kind: structure
- A structure that describes a property of a resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of this property of the resource. |
| `LastReportedAt` | timestamp | no |  | The date and time that the information about this resource property was last updated. |
| `Data` | document | no |  | Details about this property. The content of this field is a JSON object that varies based on the resource type. |

### SearchFilter

- Kind: structure
- A search filter defines which resources can be part of a search query result set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FilterString` | string | yes | length 0..2048 | The string that contains the search keywords, prefixes, and operators to control the results that can be returned by a Search operation. For more details, see [Search query syntax](https://docs.aws.amazon.com/resource-explorer/latest/APIReference/about-query-syntax.html). |

### ServiceLinkedRecorderInfo

- Kind: structure
- Contains information about the service-linked recorder paired with a service view.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServicePrincipal` | string | no |  | The service principal of the Amazon Web Services service that owns the service-linked recorder, such as `observabilityadmin.amazonaws.com`. |
| `RecorderName` | string | no |  | The name of the service-linked recorder, such as `AWSConfigurationRecorderForObservabilityAdmin`. |
| `RecorderType` | string | no |  | The type of the recorder. Valid values are `AWS` and `THIRD_PARTY`. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- The request failed because it exceeds a service quota.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |
| `Name` | string | yes |  | The name of the service quota that was exceeded by the request. |
| `Value` | string | yes |  | The current value for the quota that the request tried to exceed. |

### ServiceView

- Kind: structure
- Contains the configuration and properties of a Resource Explorer service view.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceViewArn` | string | yes |  | The Amazon Resource Name (ARN) of the service view. |
| `ServiceViewName` | string | no | pattern `^[a-zA-Z0-9\-]{1,64}$` | The name of the service view. |
| `Filters` | [SearchFilter](shapes-1.md#searchfilter) | no | sensitive |  |
| `IncludedProperties` | list<[IncludedProperty](shapes-1.md#includedproperty)> | no |  | A list of additional resource properties that are included in this view for search and filtering purposes. |
| `StreamingAccessForService` | string | no |  | The Amazon Web Services service that has streaming access to this view's data. |
| `ScopeType` | string | no |  | The scope type of the service view, which determines what resources are included. |
| `ServiceLinkedRecorder` | [ServiceLinkedRecorderInfo](shapes-1.md#servicelinkedrecorderinfo) | no |  | Information about the service-linked recorder associated with this service view. When a service view is paired with a service-linked recorder, Resource Explorer uses the recorder's resource type list to filter search results and streaming data. |

### StreamingAccessDetails

- Kind: structure
- Contains information about an Amazon Web Services service that has been granted streaming access to your Resource Explorer data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServicePrincipal` | string | yes |  | The service principal of the Amazon Web Services service that has streaming access to your Resource Explorer data. A service principal is a unique identifier for an Amazon Web Services service. |
| `CreatedAt` | timestamp | yes |  | The date and time when streaming access was granted to the Amazon Web Services service, in ISO 8601 format. |

### SupportedResourceType

- Kind: structure
- A structure that describes a resource type supported by Amazon Web Services Resource Explorer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Service` | string | no |  | The Amazon Web Services service that is associated with the resource type. This is the primary service that lets you create and interact with resources of this type. |
| `ResourceType` | string | no |  | The unique identifier of the resource type. |
| `CFNResourceTypes` | list<string> | no |  | The CloudFormation resource type identifiers for this resource type, such as `AWS::EC2::Instance`. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request failed because you exceeded a rate limit for this operation. For more information, see [Quotas for Resource Explorer](https://docs.aws.amazon.com/resource-explorer/latest/userguide/quotas.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### UnauthorizedException

- Kind: structure (error, client, HTTP 401)
- The principal making the request isn't permitted to perform the operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- You provided an invalid value for one of the operation's parameters. Check the syntax for the operation, and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |
| `FieldList` | list<[ValidationExceptionField](shapes-1.md#validationexceptionfield)> | no |  | An array of the request fields that had validation errors. |

### ValidationExceptionField

- Kind: structure
- A structure that describes a request field with a validation error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes |  | The name of the request field that had a validation error. |
| `ValidationIssue` | string | yes |  | The validation error caused by the request field. |

### View

- Kind: structure
- A view is a structure that defines a set of filters that provide a view into the information in the Amazon Web Services Resource Explorer index. The filters specify which information from the index is visible to the users of the view. For example, you can specify filters that include only resources that are tagged with the key "ENV" and the value "DEVELOPMENT" in the results returned by this view. You could also create a second view that includes only resources that are tagged with "ENV" and "PRODUCTION".

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ViewArn` | string | no |  | The [Amazon resource name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of the view. |
| `ViewName` | string | no | pattern `^[a-zA-Z0-9\-]{1,64}$` | The name of the view. |
| `Owner` | string | no |  | The Amazon Web Services account that owns this view. |
| `LastUpdatedAt` | timestamp | no |  | The date and time when this view was last modified. |
| `Scope` | string | no |  | An [Amazon resource name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of an Amazon Web Services account, an organization, or an organizational unit (OU) that specifies whether this view includes resources from only the specified Amazon Web Services account, all accounts in the specified organization, or all accounts in the specified OU.<br>If not specified, the value defaults to the Amazon Web Services account used to call this operation. |
| `IncludedProperties` | list<[IncludedProperty](shapes-1.md#includedproperty)> | no |  | A structure that contains additional information about the view. |
| `Filters` | [SearchFilter](shapes-1.md#searchfilter) | no | sensitive | An array of SearchFilter objects that specify which resources can be included in the results of queries made using this view. |

### ViewStatus

- Kind: structure
- Contains information about the status of a Resource Explorer view operation in a specific Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | string | no |  | The current status of the view operation. Valid values are `SUCCEEDED`, `FAILED`, `IN_PROGRESS`, or `SKIPPED`. |
| `View` | [View](shapes-1.md#view) | no |  |  |
| `ErrorDetails` | [ErrorDetails](shapes-1.md#errordetails) | no |  | Details about any error that occurred during the view operation. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/resource-explorer-2/service/2022-07-28/resource-explorer-2-2022-07-28.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
