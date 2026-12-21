---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ssm/service/2014-11-06/ssm-2014-11-06.json
---

# Amazon Simple Systems Manager (SSM) operations (ssm) (part 3/3)

## Signature / Usage

Operations of `ssm` (sdkId `SSM`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `ListNodesSummary`

- Generates a summary of managed instance/node metadata based on the filters and aggregators you specify. Results are grouped by the input aggregator you specify.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.ListNodesSummary`
- CLI: `aws ssm list-nodes-summary`
- boto3: `list_nodes_summary` (client `ssm`)
- IAM actions: `ssm:ListNodesSummary`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Summary`, pageSize `MaxResults`

Request (`ListNodesSummaryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SyncName` | string | no | length 1..64 | The name of the Amazon Web Services managed resource data sync to retrieve information about.<br>For cross-account/cross-Region configurations, this parameter is required, and the name of the supported resource data sync is `AWS-QuickSetup-ManagedNode`.<br>For single account/single-Region configurations, the parameter is not required. |
| `Filters` | list<[NodeFilter](shapes-2.md#nodefilter)> | no | length 1..5 | One or more filters. Use a filter to generate a summary that matches your specified filter criteria. |
| `Aggregators` | list<[NodeAggregator](shapes-2.md#nodeaggregator)> | yes | length 1..2 | Specify one or more aggregators to return a count of managed nodes that match that expression. For example, a count of managed nodes by operating system. |
| `NextToken` | string | no |  | The token for the next set of items to return. (You received this token from a previous call.) The call also returns a token that you can specify in a subsequent call to get the next set of results. |
| `MaxResults` | integer | no | range 1..50 | The maximum number of items to return for this call. The call also returns a token that you can specify in a subsequent call to get the next set of results. |

Response (`ListNodesSummaryResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Summary` | list<map<string, string>> | length 0..50 | A collection of objects reporting information about your managed nodes, such as the count of nodes by operating system. |
| `NextToken` | string |  | The token to use when requesting the next set of items. If there are no additional items to return, the string is empty. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidAggregatorException`](shapes-1.md#invalidaggregatorexception), [`InvalidFilter`](shapes-2.md#invalidfilter), [`InvalidNextToken`](shapes-2.md#invalidnexttoken), [`ResourceDataSyncNotFoundException`](shapes-3.md#resourcedatasyncnotfoundexception), [`UnsupportedOperationException`](shapes-4.md#unsupportedoperationexception)

Example from the model (`smithy.api#examples` of `ListNodesSummary`, lines 20386-20422 of the model file, verbatim): ListNodesSummary

```json
          {
            "title": "ListNodesSummary",
            "documentation": "This example illustrates one usage of ListNodesSummary",
            "input": {
              "SyncName": "AWS-QuickSetup-ManagedNode",
              "Aggregators": [
                {
                  "AggregatorType": "Count",
                  "TypeName": "Instance",
                  "AttributeName": "Region"
                }
              ],
              "Filters": [
                {
                  "Key": "InstanceStatus",
                  "Values": [
                    "Active"
                  ],
                  "Type": "Equal"
                }
              ],
              "MaxResults": 2,
              "NextToken": "A9lT8CAxj9aDFRi+MNAoFq08I---EXAMPLE"
            },
            "output": {
              "Summary": [
                {
                  "Count": "26",
                  "Region": "us-east-1"
                },
                {
                  "Count": "7",
                  "Region": "us-east-2"
                }
              ]
            }
          }
```

### `ListOpsItemEvents`

- Returns a list of all OpsItem events in the current Amazon Web Services Region and Amazon Web Services account. You can limit the results to events associated with specific OpsItems by specifying a filter.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.ListOpsItemEvents`
- CLI: `aws ssm list-ops-item-events`
- boto3: `list_ops_item_events` (client `ssm`)
- IAM actions: `ssm:ListOpsItemEvents`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Summaries`, pageSize `MaxResults`

Request (`ListOpsItemEventsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filters` | list<[OpsItemEventFilter](shapes-2.md#opsitemeventfilter)> | no |  | One or more OpsItem filters. Use a filter to return a more specific list of results. |
| `MaxResults` | integer | no | range 1..50 | The maximum number of items to return for this call. The call also returns a token that you can specify in a subsequent call to get the next set of results. |
| `NextToken` | string | no |  | A token to start the list. Use this token to get the next set of results. |

Response (`ListOpsItemEventsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | The token for the next set of items to return. Use this token to get the next set of results. |
| `Summaries` | list<[OpsItemEventSummary](shapes-2.md#opsitemeventsummary)> |  | A list of event information for the specified OpsItems. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`OpsItemInvalidParameterException`](shapes-2.md#opsiteminvalidparameterexception), [`OpsItemLimitExceededException`](shapes-2.md#opsitemlimitexceededexception), [`OpsItemNotFoundException`](shapes-2.md#opsitemnotfoundexception)

### `ListOpsItemRelatedItems`

- Lists all related-item resources associated with a Systems Manager OpsCenter OpsItem. OpsCenter is a tool in Amazon Web Services Systems Manager.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.ListOpsItemRelatedItems`
- CLI: `aws ssm list-ops-item-related-items`
- boto3: `list_ops_item_related_items` (client `ssm`)
- IAM actions: `ssm:ListOpsItemRelatedItems`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Summaries`, pageSize `MaxResults`

Request (`ListOpsItemRelatedItemsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OpsItemId` | string | no | pattern `^(oi)-[0-9a-f]{12}$` | The ID of the OpsItem for which you want to list all related-item resources. |
| `Filters` | list<[OpsItemRelatedItemsFilter](shapes-2.md#opsitemrelateditemsfilter)> | no |  | One or more OpsItem filters. Use a filter to return a more specific list of results. |
| `MaxResults` | integer | no | range 1..50 | The maximum number of items to return for this call. The call also returns a token that you can specify in a subsequent call to get the next set of results. |
| `NextToken` | string | no |  | The token for the next set of items to return. (You received this token from a previous call.) |

Response (`ListOpsItemRelatedItemsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | The token for the next set of items to return. Use this token to get the next set of results. |
| `Summaries` | list<[OpsItemRelatedItemSummary](shapes-2.md#opsitemrelateditemsummary)> |  | A list of related-item resources for the specified OpsItem. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`OpsItemInvalidParameterException`](shapes-2.md#opsiteminvalidparameterexception)

### `ListOpsMetadata`

- Amazon Web Services Systems Manager calls this API operation when displaying all Application Manager OpsMetadata objects or blobs.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.ListOpsMetadata`
- CLI: `aws ssm list-ops-metadata`
- boto3: `list_ops_metadata` (client `ssm`)
- IAM actions: `ssm:ListOpsMetadata`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `OpsMetadataList`, pageSize `MaxResults`

Request (`ListOpsMetadataRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filters` | list<[OpsMetadataFilter](shapes-2.md#opsmetadatafilter)> | no | length 0..10 | One or more filters to limit the number of OpsMetadata objects returned by the call. |
| `MaxResults` | integer | no | range 1..50 | The maximum number of items to return for this call. The call also returns a token that you can specify in a subsequent call to get the next set of results. |
| `NextToken` | string | no |  | A token to start the list. Use this token to get the next set of results. |

Response (`ListOpsMetadataResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OpsMetadataList` | list<[OpsMetadata](shapes-2.md#opsmetadata)> | length 1..50 | Returns a list of OpsMetadata objects. |
| `NextToken` | string |  | The token for the next set of items to return. Use this token to get the next set of results. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`OpsMetadataInvalidArgumentException`](shapes-2.md#opsmetadatainvalidargumentexception)

### `ListResourceComplianceSummaries`

- Returns a resource-level summary count. The summary includes information about compliant and non-compliant statuses and detailed compliance-item severity counts, according to the filter criteria you specify.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.ListResourceComplianceSummaries`
- CLI: `aws ssm list-resource-compliance-summaries`
- boto3: `list_resource_compliance_summaries` (client `ssm`)
- IAM actions: `ssm:ListResourceComplianceSummaries`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ResourceComplianceSummaryItems`, pageSize `MaxResults`

Request (`ListResourceComplianceSummariesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filters` | list<[ComplianceStringFilter](shapes-1.md#compliancestringfilter)> | no |  | One or more filters. Use a filter to return a more specific list of results. |
| `NextToken` | string | no |  | A token to start the list. Use this token to get the next set of results. |
| `MaxResults` | integer | no | range 1..50 | The maximum number of items to return for this call. The call also returns a token that you can specify in a subsequent call to get the next set of results. |

Response (`ListResourceComplianceSummariesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourceComplianceSummaryItems` | list<[ResourceComplianceSummaryItem](shapes-3.md#resourcecompliancesummaryitem)> |  | A summary count for specified or targeted managed nodes. Summary count includes information about compliant and non-compliant State Manager associations, patch status, or custom items according to the filter criteria that you specify. |
| `NextToken` | string |  | The token for the next set of items to return. Use this token to get the next set of results. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidFilter`](shapes-2.md#invalidfilter), [`InvalidNextToken`](shapes-2.md#invalidnexttoken)

### `ListResourceDataSync`

- Lists your resource data sync configurations. Includes information about the last time a sync attempted to start, the last sync status, and the last time a sync successfully completed.<br>The number of sync configurations might be too large to return using a single call to `ListResourceDataSync`. You can limit the number of sync configurations returned by using the `MaxResults` parameter. To determine whether there are more sync configurations to list, check the value of `NextToken` in the output. If there are more sync configurations to list, you can request them by specifying the `NextToken` returned in the call to the parameter of a subsequent call.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.ListResourceDataSync`
- CLI: `aws ssm list-resource-data-sync`
- boto3: `list_resource_data_sync` (client `ssm`)
- IAM actions: `ssm:ListResourceDataSync`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ResourceDataSyncItems`, pageSize `MaxResults`

Request (`ListResourceDataSyncRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SyncType` | string | no | length 1..64 | View a list of resource data syncs according to the sync type. Specify `SyncToDestination` to view resource data syncs that synchronize data to an Amazon S3 bucket. Specify `SyncFromSource` to view resource data syncs from Organizations or from multiple Amazon Web Services Regions. |
| `NextToken` | string | no |  | A token to start the list. Use this token to get the next set of results. |
| `MaxResults` | integer | no | range 1..50 | The maximum number of items to return for this call. The call also returns a token that you can specify in a subsequent call to get the next set of results. |

Response (`ListResourceDataSyncResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourceDataSyncItems` | list<[ResourceDataSyncItem](shapes-3.md#resourcedatasyncitem)> |  | A list of your current resource data sync configurations and their statuses. |
| `NextToken` | string |  | The token for the next set of items to return. Use this token to get the next set of results. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidNextToken`](shapes-2.md#invalidnexttoken), [`ResourceDataSyncInvalidConfigurationException`](shapes-3.md#resourcedatasyncinvalidconfigurationexception)

### `ListTagsForResource`

- Returns a list of the tags assigned to the specified resource.<br>For information about the ID format for each supported resource type, see AddTagsToResource.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.ListTagsForResource`
- CLI: `aws ssm list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `ssm`)
- IAM actions: `ssm:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceType` | [ResourceTypeForTagging](shapes-3.md#resourcetypefortagging) | yes |  | Returns a list of tags for a specific resource type. |
| `ResourceId` | string | yes |  | The resource ID for which you want to see a list of tags. |

Response (`ListTagsForResourceResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TagList` | list<[Tag](shapes-4.md#tag)> | length 0..1000 | A list of tags. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidResourceId`](shapes-2.md#invalidresourceid), [`InvalidResourceType`](shapes-2.md#invalidresourcetype)

### `ModifyDocumentPermission`

- Shares a Amazon Web Services Systems Manager document (SSM document)publicly or privately. If you share a document privately, you must specify the Amazon Web Services user IDs for those people who can use the document. If you share a document publicly, you must specify All as the account ID.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.ModifyDocumentPermission`
- CLI: `aws ssm modify-document-permission`
- boto3: `modify_document_permission` (client `ssm`)
- IAM actions: `ssm:ModifyDocumentPermission`

Request (`ModifyDocumentPermissionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^[a-zA-Z0-9_\-.]{3,128}$` | The name of the document that you want to share. |
| `PermissionType` | [DocumentPermissionType](shapes-1.md#documentpermissiontype) | yes |  | The permission type for the document. The permission type can be Share. |
| `AccountIdsToAdd` | list<string> | no | length 0..20 | The Amazon Web Services users that should have access to the document. The account IDs can either be a group of account IDs or All. You must specify a value for this parameter or the `AccountIdsToRemove` parameter. |
| `AccountIdsToRemove` | list<string> | no | length 0..20 | The Amazon Web Services users that should no longer have access to the document. The Amazon Web Services user can either be a group of account IDs or All. This action has a higher priority than `AccountIdsToAdd`. If you specify an ID to add and the same ID to remove, the system removes access to the document. You must specify a value for this parameter or the `AccountIdsToAdd` parameter. |
| `SharedDocumentVersion` | string | no | length 0..8; pattern `^([$]LATEST\|[$]DEFAULT\|[$]ALL)$` | (Optional) The version of the document to share. If it isn't specified, the system choose the `Default` version to share. |

Response (`ModifyDocumentPermissionResponse`):

(no members)

Errors: [`DocumentLimitExceeded`](shapes-1.md#documentlimitexceeded), [`DocumentPermissionLimit`](shapes-1.md#documentpermissionlimit), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidDocument`](shapes-2.md#invaliddocument), [`InvalidPermissionType`](shapes-2.md#invalidpermissiontype)

### `PutComplianceItems`

- Registers a compliance type and other compliance details on a designated resource. This operation lets you register custom compliance details with a resource. This call overwrites existing compliance information on the resource, so you must provide a full list of compliance items each time that you send the request.<br>ComplianceType can be one of the following:<br>- ExecutionId: The execution ID when the patch, association, or custom compliance item was applied.<br>- ExecutionType: Specify patch, association, or Custom:`string`.<br>- ExecutionTime. The time the patch, association, or custom compliance item was applied to the managed node.<br>Important:<br>For State Manager associations, this represents the time when compliance status was captured by the Systems Manager service during its internal compliance aggregation workflow, not necessarily when the association was executed on the managed node. State Manager updates compliance information for all associations on an instance whenever any association executes, which may result in multiple associations showing the same execution time.<br>- Id: The patch, association, or custom compliance ID.<br>- Title: A title.<br>- Status: The status of the compliance item. For example, `approved` for patches, or `Failed` for associations.<br>- Severity: A patch severity. For example, `Critical`.<br>- DocumentName: An SSM document name. For example, `AWS-RunPatchBaseline`.<br>- DocumentVersion: An SSM document version number. For example, 4.<br>- Classification: A patch classification. For example, `security updates`.<br>- PatchBaselineId: A patch baseline ID.<br>- PatchSeverity: A patch severity. For example, `Critical`.<br>- PatchState: A patch state. For example, `InstancesWithFailedPatches`.<br>- PatchGroup: The name of a patch group.<br>- InstalledTime: The time the association, patch, or custom compliance item was applied to the resource. Specify the time by using the following format: `yyyy-MM-dd'T'HH:mm:ss'Z'`
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.PutComplianceItems`
- CLI: `aws ssm put-compliance-items`
- boto3: `put_compliance_items` (client `ssm`)
- IAM actions: `ssm:PutComplianceItems`

Request (`PutComplianceItemsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceId` | string | yes | length 1..100 | Specify an ID for this resource. For a managed node, this is the node ID. |
| `ResourceType` | string | yes | length 1..50 | Specify the type of resource. `ManagedInstance` is currently the only supported resource type. |
| `ComplianceType` | string | yes | length 1..100; pattern `^([A-Za-z0-9_\-]\w+\|Custom:[a-zA-Z0-9_\-]\w+)$` | Specify the compliance type. For example, specify Association (for a State Manager association), Patch, or Custom:`string`. |
| `ExecutionSummary` | [ComplianceExecutionSummary](shapes-1.md#complianceexecutionsummary) | yes |  | A summary of the call execution that includes an execution ID, the type of execution (for example, `Command`), and the date/time of the execution using a datetime object that is saved in the following format: `yyyy-MM-dd'T'HH:mm:ss'Z'` |
| `Items` | list<[ComplianceItemEntry](shapes-1.md#complianceitementry)> | yes | length 0..10000 | Information about the compliance as defined by the resource type. For example, for a patch compliance type, `Items` includes information about the PatchSeverity, Classification, and so on. |
| `ItemContentHash` | string | no | length 0..256 | MD5 or SHA-256 content hash. The content hash is used to determine if existing information should be overwritten or ignored. If the content hashes match, the request to put compliance information is ignored. |
| `UploadType` | [ComplianceUploadType](shapes-1.md#complianceuploadtype) | no |  | The mode for uploading compliance items. You can specify `COMPLETE` or `PARTIAL`. In `COMPLETE` mode, the system overwrites all existing compliance information for the resource. You must provide a full list of compliance items each time you send the request.<br>In `PARTIAL` mode, the system overwrites compliance information for a specific association. The association must be configured with `SyncCompliance` set to `MANUAL`. By default, all requests use `COMPLETE` mode.<br>Note:<br>This attribute is only valid for association compliance. |

Response (`PutComplianceItemsResult`):

(no members)

Errors: [`ComplianceTypeCountLimitExceededException`](shapes-1.md#compliancetypecountlimitexceededexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidItemContentException`](shapes-2.md#invaliditemcontentexception), [`InvalidResourceId`](shapes-2.md#invalidresourceid), [`InvalidResourceType`](shapes-2.md#invalidresourcetype), [`ItemSizeLimitExceededException`](shapes-2.md#itemsizelimitexceededexception), [`TotalSizeLimitExceededException`](shapes-4.md#totalsizelimitexceededexception)

### `PutInventory`

- Bulk update custom inventory items on one or more managed nodes. The request adds an inventory item, if it doesn't already exist, or updates an inventory item, if it does exist.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.PutInventory`
- CLI: `aws ssm put-inventory`
- boto3: `put_inventory` (client `ssm`)
- IAM actions: `ssm:PutInventory`

Request (`PutInventoryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceId` | string | yes | pattern `^(^i-(\w{8}\|\w{17})$)\|(^mi-\w{17}$)$` | An managed node ID where you want to add or update inventory items. |
| `Items` | list<[InventoryItem](shapes-2.md#inventoryitem)> | yes | length 1..30 | The inventory items that you want to add or update on managed nodes. |

Response (`PutInventoryResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Message` | string |  | Information about the request. |

Errors: [`CustomSchemaCountLimitExceededException`](shapes-1.md#customschemacountlimitexceededexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidInstanceId`](shapes-2.md#invalidinstanceid), [`InvalidInventoryItemContextException`](shapes-2.md#invalidinventoryitemcontextexception), [`InvalidItemContentException`](shapes-2.md#invaliditemcontentexception), [`InvalidTypeNameException`](shapes-2.md#invalidtypenameexception), [`ItemContentMismatchException`](shapes-2.md#itemcontentmismatchexception), [`ItemSizeLimitExceededException`](shapes-2.md#itemsizelimitexceededexception), [`SubTypeCountLimitExceededException`](shapes-3.md#subtypecountlimitexceededexception), [`TotalSizeLimitExceededException`](shapes-4.md#totalsizelimitexceededexception), [`UnsupportedInventoryItemContextException`](shapes-4.md#unsupportedinventoryitemcontextexception), [`UnsupportedInventorySchemaVersionException`](shapes-4.md#unsupportedinventoryschemaversionexception)

### `PutParameter`

- Create or update a parameter in Parameter Store.<br>Note:<br>Parameter Store throughput defines the number of API transactions per second (TPS) that Systems Manager can process. This applies to `GetParameter`, `GetParameters`, and `PutParameter` API calls for your Amazon Web Services account and Amazon Web Services Region. By default, Parameter Store is configured with a standard throughput quota suitable for low- to moderate-volume workloads. Applications that retrieve configuration data infrequently or operate at smaller scale can use this default setting without additional cost.<br>For higher-volume workloads, you can enable higher throughput. This increases the maximum number of supported transactions per second for your account and Region. Increased throughput supports applications and workloads that need concurrent access to multiple parameters. If you experience `ThrottlingException: Rate exceeded` errors, enable higher throughput. For more information, see [Changing Parameter Store throughput](https://docs.aws.amazon.com/systems-manager/latest/userguide/parameter-store-throughput.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.PutParameter`
- CLI: `aws ssm put-parameter`
- boto3: `put_parameter` (client `ssm`)
- IAM actions: `ssm:AddTagsToResource`, `ssm:PutParameter`

Request (`PutParameterRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..2048 | The fully qualified name of the parameter that you want to create or update.<br>Note:<br>You can't enter the Amazon Resource Name (ARN) for a parameter, only the parameter name itself.<br>The fully qualified name includes the complete hierarchy of the parameter path and name. For parameters in a hierarchy, you must include a leading forward slash character (/) when you create or reference a parameter. For example: `/Dev/DBServer/MySQL/db-string13`<br>Naming Constraints:<br>- Parameter names are case sensitive.<br>- A parameter name must be unique within an Amazon Web Services Region<br>- A parameter name can't be prefixed with "`aws`" or "`ssm`" (case-insensitive).<br>- Parameter names can include only the following symbols and letters: `a-zA-Z0-9_.-`<br>In addition, the slash character ( / ) is used to delineate hierarchies in parameter names. For example: `/Dev/Production/East/Project-ABC/MyParameter`<br>- Parameter names can't contain spaces. The service removes any spaces specified for the beginning or end of a parameter name. If the specified name for a parameter contains spaces between characters, the request fails with a `ValidationException` error.<br>- Parameter hierarchies are limited to a maximum depth of fifteen levels.<br>For additional information about valid values for parameter names, see [Creating Systems Manager parameters](https://docs.aws.amazon.com/systems-manager/latest/userguide/sysman-paramstore-su-create.html) in the Amazon Web Services Systems Manager User Guide.<br>Note:<br>The reported maximum length of 2048 characters for a parameter name includes 1037 characters that are reserved for internal use by Systems Manager. The maximum length for a parameter name that you specify is 1011 characters.<br>This count of 1011 characters includes the characters in the ARN that precede the name you specify. This ARN length will vary depending on your partition and Region. For example, the following 45 characters count toward the 1011 character maximum for a parameter created in the US East (Ohio) Region: `arn:aws:ssm:us-east-2:111122223333:parameter/`. |
| `Description` | string | no | length 0..1024 | Information about the parameter that you want to add to the system. Optional but recommended.<br>Important:<br>Don't enter personally identifiable information in this field. |
| `Value` | string | yes | sensitive | The parameter value that you want to add to the system. Standard parameters have a value limit of 4 KB. Advanced parameters have a value limit of 8 KB.<br>Note:<br>Parameters can't be referenced or nested in the values of other parameters. You can't include values wrapped in double brackets `{{}}` or `{{ssm:parameter-name}}` in a parameter value. |
| `Type` | [ParameterType](shapes-3.md#parametertype) | no |  | The type of parameter that you want to create.<br>Note:<br>`SecureString` isn't currently supported for CloudFormation templates.<br>Items in a `StringList` must be separated by a comma (,). You can't use other punctuation or special character to escape items in the list. If you have a parameter value that requires a comma, then use the `String` data type.<br>Important:<br>Specifying a parameter type isn't required when updating a parameter. You must specify a parameter type when creating a parameter. |
| `KeyId` | string | no | length 1..256; pattern `^([a-zA-Z0-9:/_-]+)$` | The Key Management Service (KMS) ID that you want to use to encrypt a parameter. Use a custom key for better security. Required for parameters that use the `SecureString` data type.<br>If you don't specify a key ID, the system uses the default key associated with your Amazon Web Services account, which is not as secure as using a custom key.<br>- To use a custom KMS key, choose the `SecureString` data type with the `Key ID` parameter. |
| `Overwrite` | boolean | no |  | Overwrite an existing parameter. The default value is `false`. |
| `AllowedPattern` | string | no | length 0..1024 | A regular expression used to validate the parameter value. For example, for String types with values restricted to numbers, you can specify the following: AllowedPattern=^\d+$ |
| `Tags` | list<[Tag](shapes-4.md#tag)> | no | length 0..1000 | Optional metadata that you assign to a resource. Tags enable you to categorize a resource in different ways, such as by purpose, owner, or environment. For example, you might want to tag a Systems Manager parameter to identify the type of resource to which it applies, the environment, or the type of configuration data referenced by the parameter. In this case, you could specify the following key-value pairs:<br>- `Key=Resource,Value=S3bucket`<br>- `Key=OS,Value=Windows`<br>- `Key=ParameterType,Value=LicenseKey`<br>Note:<br>To add tags to an existing Systems Manager parameter, use the AddTagsToResource operation. |
| `Tier` | [ParameterTier](shapes-3.md#parametertier) | no |  | The parameter tier to assign to a parameter.<br>Parameter Store offers a standard tier and an advanced tier for parameters. Standard parameters have a content size limit of 4 KB and can't be configured to use parameter policies. You can create a maximum of 10,000 standard parameters for each Region in an Amazon Web Services account. Standard parameters are offered at no additional cost.<br>Advanced parameters have a content size limit of 8 KB and can be configured to use parameter policies. You can create a maximum of 100,000 advanced parameters for each Region in an Amazon Web Services account. Advanced parameters incur a charge. For more information, see [Managing parameter tiers](https://docs.aws.amazon.com/systems-manager/latest/userguide/parameter-store-advanced-parameters.html) in the Amazon Web Services Systems Manager User Guide.<br>You can change a standard parameter to an advanced parameter any time. But you can't revert an advanced parameter to a standard parameter. Reverting an advanced parameter to a standard parameter would result in data loss because the system would truncate the size of the parameter from 8 KB to 4 KB. Reverting would also remove any policies attached to the parameter. Lastly, advanced parameters use a different form of encryption than standard parameters.<br>If you no longer need an advanced parameter, or if you no longer want to incur charges for an advanced parameter, you must delete it and recreate it as a new standard parameter.<br>Using the Default Tier Configuration<br>In `PutParameter` requests, you can specify the tier to create the parameter in. Whenever you specify a tier in the request, Parameter Store creates or updates the parameter according to that request. However, if you don't specify a tier in a request, Parameter Store assigns the tier based on the current Parameter Store default tier configuration.<br>The default tier when you begin using Parameter Store is the standard-parameter tier. If you use the advanced-parameter tier, you can specify one of the following as the default:<br>- Advanced: With this option, Parameter Store evaluates all requests as advanced parameters.<br>- Intelligent-Tiering: With this option, Parameter Store evaluates each request to determine if the parameter is standard or advanced.<br>If the request doesn't include any options that require an advanced parameter, the parameter is created in the standard-parameter tier. If one or more options requiring an advanced parameter are included in the request, Parameter Store create a parameter in the advanced-parameter tier.<br>This approach helps control your parameter-related costs by always creating standard parameters unless an advanced parameter is necessary.<br>Options that require an advanced parameter include the following:<br>- The content size of the parameter is more than 4 KB.<br>- The parameter uses a parameter policy.<br>- The parameter uses the `url`, `json`, or `jsonc` data type.<br>- More than 10,000 parameters already exist in your Amazon Web Services account in the current Amazon Web Services Region.<br>For more information about configuring the default tier option, see [Specifying a default parameter tier](https://docs.aws.amazon.com/systems-manager/latest/userguide/parameter-store-advanced-parameters.html#ps-default-tier) in the Amazon Web Services Systems Manager User Guide. |
| `Policies` | string | no | length 1..4096 | One or more policies to apply to a parameter. This operation takes a JSON array. Parameter Store, a tool in Amazon Web Services Systems Manager supports the following policy types:<br>Expiration: This policy deletes the parameter after it expires. When you create the policy, you specify the expiration date. You can update the expiration date and time by updating the policy. Updating the parameter doesn't affect the expiration date and time. When the expiration time is reached, Parameter Store deletes the parameter.<br>ExpirationNotification: This policy initiates an event in Amazon CloudWatch Events that notifies you about the expiration. By using this policy, you can receive notification before or after the expiration time is reached, in units of days or hours.<br>NoChangeNotification: This policy initiates a CloudWatch Events event if a parameter hasn't been modified for a specified period of time. This policy type is useful when, for example, a secret needs to be changed within a period of time, but it hasn't been changed.<br>All existing policies are preserved until you send new policies or an empty policy. For more information about parameter policies, see [Assigning parameter policies](https://docs.aws.amazon.com/systems-manager/latest/userguide/parameter-store-policies.html). |
| `DataType` | string | no | length 0..128 | The data type of the parameter value. Parameter Store validates the value against the data type when you create or update the parameter. The default is `text`, which performs no validation.<br>The following data type values are supported.<br>- `text`<br>- `aws:ec2:image`<br>- `aws:ssm:integration`<br>- `aws:region`<br>- `aws:account:id`<br>- `boolean`<br>- `integer`<br>- `float`<br>- `binary`<br>- `hostname`<br>- `email`<br>- `ipv4-address`<br>- `ipv6-address`<br>- `url`<br>- `json`<br>- `jsonc`<br>For more information about the supported data types, see [Working with parameter data types in Parameter Store](https://docs.aws.amazon.com/systems-manager/latest/userguide/parameter-store-data-types.html).<br>Note:<br>Regardless of a parameter's data type, the Parameter Store API operations that retrieve parameters, such as `GetParameter`, `GetParameters`, and `GetParametersByPath`, return the parameter value as a string. For example, if a parameter has the data type `integer` and the value `443`, `GetParameter` returns the value as the string `"443"`. Convert the value to the type your application needs after you retrieve it.<br>When you create a `String` parameter and specify `aws:ec2:image`, Amazon Web Services Systems Manager validates the parameter value is in the required format, such as `ami-12345abcdeEXAMPLE`, and that the specified AMI is available in your Amazon Web Services account.<br>Note:<br>If the action is successful, the service sends back an HTTP 200 response which indicates a successful `PutParameter` call for all cases except for data type `aws:ec2:image`. If you call `PutParameter` with `aws:ec2:image` data type, a successful HTTP 200 response does not guarantee that your parameter was successfully created or updated. The `aws:ec2:image` value is validated asynchronously, and the `PutParameter` call returns before the validation is complete. If you submit an invalid AMI value, the PutParameter operation will return success, but the asynchronous validation will fail and the parameter will not be created or updated. To monitor whether your `aws:ec2:image` parameters are created successfully, see [Setting up notifications or trigger actions based on Parameter Store events](https://docs.aws.amazon.com/systems-manager/latest/userguide/sysman-paramstore-cwe.html). For more information about AMI format validation , see [Native parameter support for Amazon Machine Image IDs](https://docs.aws.amazon.com/systems-manager/latest/userguide/parameter-store-ec2-aliases.html). |

Response (`PutParameterResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Version` | long | model default `0` | The new version number of a parameter. If you edit a parameter value, Parameter Store automatically creates a new version and assigns this new version a unique ID. You can reference a parameter version ID in API operations or in Systems Manager documents (SSM documents). By default, if you don't specify a specific version, the system returns the latest parameter value when a parameter is called. |
| `Tier` | [ParameterTier](shapes-3.md#parametertier) |  | The tier assigned to the parameter. |

Errors: [`HierarchyLevelLimitExceededException`](shapes-1.md#hierarchylevellimitexceededexception), [`HierarchyTypeMismatchException`](shapes-1.md#hierarchytypemismatchexception), [`IncompatiblePolicyException`](shapes-1.md#incompatiblepolicyexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidAllowedPatternException`](shapes-1.md#invalidallowedpatternexception), [`InvalidKeyId`](shapes-2.md#invalidkeyid), [`InvalidPolicyAttributeException`](shapes-2.md#invalidpolicyattributeexception), [`InvalidPolicyTypeException`](shapes-2.md#invalidpolicytypeexception), [`ParameterAlreadyExists`](shapes-3.md#parameteralreadyexists), [`ParameterLimitExceeded`](shapes-3.md#parameterlimitexceeded), [`ParameterMaxVersionLimitExceeded`](shapes-3.md#parametermaxversionlimitexceeded), [`ParameterPatternMismatchException`](shapes-3.md#parameterpatternmismatchexception), [`PoliciesLimitExceededException`](shapes-3.md#policieslimitexceededexception), [`TooManyUpdates`](shapes-4.md#toomanyupdates), [`UnsupportedParameterType`](shapes-4.md#unsupportedparametertype)

### `PutResourcePolicy`

- Creates or updates a Systems Manager resource policy. A resource policy helps you to define the IAM entity (for example, an Amazon Web Services account) that can manage your Systems Manager resources. The following resources support Systems Manager resource policies.<br>- `OpsItemGroup` - The resource policy for `OpsItemGroup` enables Amazon Web Services accounts to view and interact with OpsCenter operational work items (OpsItems).<br>- `Parameter` - The resource policy is used to share a parameter with other accounts using Resource Access Manager (RAM).<br>To share a parameter, it must be in the advanced parameter tier. For information about parameter tiers, see [Managing parameter tiers](https://docs.aws.amazon.com/systems-manager/latest/userguide/parameter-store-advanced-parameters.html). For information about changing an existing standard parameter to an advanced parameter, see [Changing a standard parameter to an advanced parameter](https://docs.aws.amazon.com/systems-manager/latest/userguide/parameter-store-advanced-parameters.html#parameter-store-advanced-parameters-enabling).<br>To share a `SecureString` parameter, it must be encrypted with a customer managed key, and you must share the key separately through Key Management Service. Amazon Web Services managed keys cannot be shared. Parameters encrypted with the default Amazon Web Services managed key can be updated to use a customer managed key instead. For KMS key definitions, see [KMS concepts](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html) in the Key Management Service Developer Guide.<br>Important:<br>While you can share a parameter using the Systems Manager `PutResourcePolicy` operation, we recommend using Resource Access Manager (RAM) instead. This is because using `PutResourcePolicy` requires the extra step of promoting the parameter to a standard RAM Resource Share using the RAM [PromoteResourceShareCreatedFromPolicy](https://docs.aws.amazon.com/ram/latest/APIReference/API_PromoteResourceShareCreatedFromPolicy.html) API operation. Otherwise, the parameter won't be returned by the Systems Manager [DescribeParameters](https://docs.aws.amazon.com/systems-manager/latest/APIReference/API_DescribeParameters.html) API operation using the `--shared` option.<br>For more information, see [Sharing a parameter](https://docs.aws.amazon.com/systems-manager/latest/userguide/parameter-store-shared-parameters.html#share) in the Amazon Web Services Systems Manager User Guide<br>- `Document` – Shares the document using Resource Access Manager (RAM). For more information about sharing documents, see [Sharing Systems Manager documents](https://docs.aws.amazon.com/systems-manager/latest/userguide/documents-ssm-sharing.html) in the Amazon Web Services Systems Manager User Guide.<br>Important:<br>While you can share a document using the Systems Manager `PutResourcePolicy` operation, we recommend using Resource Access Manager (RAM) instead. Using `PutResourcePolicy` requires an extra step. You must promote the document to a standard RAM Resource Share using the RAM [PromoteResourceShareCreatedFromPolicy](https://docs.aws.amazon.com/ram/latest/APIReference/API_PromoteResourceShareCreatedFromPolicy.html) API operation. Otherwise, the Systems Manager [ListDocuments](https://docs.aws.amazon.com/systems-manager/latest/APIReference/API_ListDocuments.html) API operation won't return the document when filtering for shared documents. The Amazon Web Services Config [PutRemediationConfigurations](https://docs.aws.amazon.com/config/latest/APIReference/API_PutRemediationConfigurations.html) API operation also can't use the document.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.PutResourcePolicy`
- CLI: `aws ssm put-resource-policy`
- boto3: `put_resource_policy` (client `ssm`)
- IAM actions: `ssm:PutResourcePolicy`

Request (`PutResourcePolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 20..2048 | Amazon Resource Name (ARN) of the resource to which you want to attach a policy. |
| `Policy` | string | yes | pattern `^(?!\s*$).+$` | A policy you want to associate with a resource. |
| `PolicyId` | string | no |  | The policy ID. |
| `PolicyHash` | string | no |  | ID of the current policy version. The hash helps to prevent a situation where multiple users attempt to overwrite a policy. You must provide this hash when updating or deleting a policy. |

Response (`PutResourcePolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PolicyId` | string |  | The policy ID. To update a policy, you must specify `PolicyId` and `PolicyHash`. |
| `PolicyHash` | string |  | ID of the current policy version. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`MalformedResourcePolicyDocumentException`](shapes-2.md#malformedresourcepolicydocumentexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ResourcePolicyConflictException`](shapes-3.md#resourcepolicyconflictexception), [`ResourcePolicyInvalidParameterException`](shapes-3.md#resourcepolicyinvalidparameterexception), [`ResourcePolicyLimitExceededException`](shapes-3.md#resourcepolicylimitexceededexception), [`ResourcePolicyNotFoundException`](shapes-3.md#resourcepolicynotfoundexception)

### `RegisterDefaultHostManagementConfiguration`

- Enables Default Host Management Configuration (DHMC) for the current Amazon Web Services account and Amazon Web Services Region. With DHMC enabled, you don't need to configure additional resources, such as an instance profile, to use your Amazon EC2 instances as managed nodes in Amazon Web Services Systems Manager.<br>To use this operation, you must have the following permissions:<br>- You need the `ssm:GetServiceSetting` and `ssm:UpdateServiceSetting` permissions for the `/ssm/managed-instance/default-ec2-instance-management-role` service setting.<br>- You need the `iam:GetRole` and `iam:PassRole` permissions for the role used for Default Host Management Configuration.<br>If `PermissionModel` is `SERVICE_MANAGED`, you also need the `iam:CreateRole` and `iam:AttachRolePolicy` permissions so that Amazon Web Services Systems Manager can create and configure the role on your behalf.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.RegisterDefaultHostManagementConfiguration`
- CLI: `aws ssm register-default-host-management-configuration`
- boto3: `register_default_host_management_configuration` (client `ssm`)
- IAM actions: `ssm:RegisterDefaultHostManagementConfiguration`, `iam:PassRole`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `ssm:GetServiceSetting`, `ssm:UpdateServiceSetting`, `iam:GetRole`, `iam:CreateRole`, `iam:AttachRolePolicy`
- Idempotent

Request (`RegisterDefaultHostManagementConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PermissionModel` | [DHMCPermissionModel](shapes-1.md#dhmcpermissionmodel) | yes |  | The permission model that determines how the IAM role for Default Host Management Configuration is provided.<br>The permission model can be one of the following values:<br>SERVICE_MANAGED<br>Amazon Web Services Systems Manager creates and manages the role on your behalf.<br>SELF_MANAGED<br>You provide the role to register in `RoleArn`. |
| `RoleArn` | string | no | length 20..2048; pattern `^arn:aws[a-z0-9-]*:iam::\d{12}:role/[\w+=,.@/-]+$` | The Amazon Resource Name (ARN) of the self-managed IAM role that you register for Default Host Management Configuration. The requirement for this value depends on the permission model:<br>- If `PermissionModel` is `SELF_MANAGED`, this value is required.<br>- If `PermissionModel` is `SERVICE_MANAGED`, this value must not be set. |
| `Overwrite` | boolean | no | model default `false` | Specifies whether to override the role that is currently registered for Default Host Management Configuration. The default is `false`, which acts as a guardrail against accidentally replacing an existing configuration. Set this to `true` to replace the currently registered role. |

Response (`RegisterDefaultHostManagementConfigurationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RoleArn` | string | length 20..2048; pattern `^arn:aws[a-z0-9-]*:iam::\d{12}:role/[\w+=,.@/-]+$` | The Amazon Resource Name (ARN) of the IAM role registered for Default Host Management Configuration. The value depends on the permission model:<br>SERVICE_MANAGED<br>The ARN of the role that Amazon Web Services Systems Manager created in the IAM reserved path.<br>SELF_MANAGED<br>The `RoleArn` that you provided. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror)

### `RegisterDefaultPatchBaseline`

- Defines the default patch baseline for the relevant operating system.<br>To reset the Amazon Web Services-predefined patch baseline as the default, specify the full patch baseline Amazon Resource Name (ARN) as the baseline ID value. For example, for CentOS, specify `arn:aws:ssm:us-east-2:733109147000:patchbaseline/pb-0574b43a65ea646ed` instead of `pb-0574b43a65ea646ed`.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.RegisterDefaultPatchBaseline`
- CLI: `aws ssm register-default-patch-baseline`
- boto3: `register_default_patch_baseline` (client `ssm`)
- IAM actions: `ssm:RegisterDefaultPatchBaseline`

Request (`RegisterDefaultPatchBaselineRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BaselineId` | string | yes | length 20..128; pattern `^[a-zA-Z0-9_\-:/]{20,128}$` | The ID of the patch baseline that should be the default patch baseline. |

Response (`RegisterDefaultPatchBaselineResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `BaselineId` | string | length 20..128; pattern `^[a-zA-Z0-9_\-:/]{20,128}$` | The ID of the default patch baseline. |

Errors: [`DoesNotExistException`](shapes-1.md#doesnotexistexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidResourceId`](shapes-2.md#invalidresourceid)

### `RegisterPatchBaselineForPatchGroup`

- Registers a patch baseline for a patch group.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.RegisterPatchBaselineForPatchGroup`
- CLI: `aws ssm register-patch-baseline-for-patch-group`
- boto3: `register_patch_baseline_for_patch_group` (client `ssm`)
- IAM actions: `ssm:RegisterPatchBaselineForPatchGroup`

Request (`RegisterPatchBaselineForPatchGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BaselineId` | string | yes | length 20..128; pattern `^[a-zA-Z0-9_\-:/]{20,128}$` | The ID of the patch baseline to register with the patch group. |
| `PatchGroup` | string | yes | length 1..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The name of the patch group to be registered with the patch baseline. |

Response (`RegisterPatchBaselineForPatchGroupResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `BaselineId` | string | length 20..128; pattern `^[a-zA-Z0-9_\-:/]{20,128}$` | The ID of the patch baseline the patch group was registered with. |
| `PatchGroup` | string | length 1..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The name of the patch group registered with the patch baseline. |

Errors: [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`DoesNotExistException`](shapes-1.md#doesnotexistexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidResourceId`](shapes-2.md#invalidresourceid), [`ResourceLimitExceededException`](shapes-3.md#resourcelimitexceededexception)

### `RegisterTargetWithMaintenanceWindow`

- Registers a target with a maintenance window.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.RegisterTargetWithMaintenanceWindow`
- CLI: `aws ssm register-target-with-maintenance-window`
- boto3: `register_target_with_maintenance_window` (client `ssm`)
- IAM actions: `ssm:RegisterTargetWithMaintenanceWindow`

Request (`RegisterTargetWithMaintenanceWindowRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WindowId` | string | yes | length 20..20; pattern `^mw-[0-9a-f]{17}$` | The ID of the maintenance window the target should be registered with. |
| `ResourceType` | [MaintenanceWindowResourceType](shapes-2.md#maintenancewindowresourcetype) | yes |  | The type of target being registered with the maintenance window. |
| `Targets` | list<[Target](shapes-4.md#target)> | yes | length 0..5 | The targets to register with the maintenance window. In other words, the managed nodes to run commands on when the maintenance window runs.<br>Note:<br>If a single maintenance window task is registered with multiple targets, its task invocations occur sequentially and not in parallel. If your task must run on multiple targets at the same time, register a task for each target individually and assign each task the same priority level.<br>You can specify targets using managed node IDs, resource group names, or tags that have been applied to managed nodes.<br>Example 1: Specify managed node IDs<br>`Key=InstanceIds,Values=<instance-id-1>,<instance-id-2>,<instance-id-3>`<br>Example 2: Use tag key-pairs applied to managed nodes<br>`Key=tag:<my-tag-key>,Values=<my-tag-value-1>,<my-tag-value-2>`<br>Example 3: Use tag-keys applied to managed nodes<br>`Key=tag-key,Values=<my-tag-key-1>,<my-tag-key-2>`<br>Example 4: Use resource group names<br>`Key=resource-groups:Name,Values=<resource-group-name>`<br>Example 5: Use filters for resource group types<br>`Key=resource-groups:ResourceTypeFilters,Values=<resource-type-1>,<resource-type-2>`<br>Note:<br>For `Key=resource-groups:ResourceTypeFilters`, specify resource types in the following format<br>`Key=resource-groups:ResourceTypeFilters,Values=AWS::EC2::INSTANCE,AWS::EC2::VPC`<br>For more information about these examples formats, including the best use case for each one, see [Examples: Register targets with a maintenance window](https://docs.aws.amazon.com/systems-manager/latest/userguide/mw-cli-tutorial-targets-examples.html) in the Amazon Web Services Systems Manager User Guide. |
| `OwnerInformation` | string | no | length 1..128; sensitive | User-provided value that will be included in any Amazon CloudWatch Events events raised while running tasks for these targets in this maintenance window. |
| `Name` | string | no | length 3..128; pattern `^[a-zA-Z0-9_\-.]{3,128}$` | An optional name for the target. |
| `Description` | string | no | length 1..128; sensitive | An optional description for the target. |
| `ClientToken` | string | no | length 1..64 | User-provided idempotency token. |

Response (`RegisterTargetWithMaintenanceWindowResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `WindowTargetId` | string | length 36..36; pattern `^[0-9a-fA-F]{8}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{12}$` | The ID of the target definition in this maintenance window. |

Errors: [`DoesNotExistException`](shapes-1.md#doesnotexistexception), [`IdempotentParameterMismatch`](shapes-1.md#idempotentparametermismatch), [`InternalServerError`](shapes-1.md#internalservererror), [`ResourceLimitExceededException`](shapes-3.md#resourcelimitexceededexception)

### `RegisterTaskWithMaintenanceWindow`

- Adds a new task to a maintenance window.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.RegisterTaskWithMaintenanceWindow`
- CLI: `aws ssm register-task-with-maintenance-window`
- boto3: `register_task_with_maintenance_window` (client `ssm`)
- IAM actions: `ssm:RegisterTaskWithMaintenanceWindow`, `iam:PassRole`

Request (`RegisterTaskWithMaintenanceWindowRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WindowId` | string | yes | length 20..20; pattern `^mw-[0-9a-f]{17}$` | The ID of the maintenance window the task should be added to. |
| `Targets` | list<[Target](shapes-4.md#target)> | no | length 0..5 | The targets (either managed nodes or maintenance window targets).<br>Note:<br>One or more targets must be specified for maintenance window Run Command-type tasks. Depending on the task, targets are optional for other maintenance window task types (Automation, Lambda, and Step Functions). For more information about running tasks that don't specify targets, see [Registering maintenance window tasks without targets](https://docs.aws.amazon.com/systems-manager/latest/userguide/maintenance-windows-targetless-tasks.html) in the Amazon Web Services Systems Manager User Guide.<br>Specify managed nodes using the following format:<br>`Key=InstanceIds,Values=<instance-id-1>,<instance-id-2>`<br>Specify maintenance window targets using the following format:<br>`Key=WindowTargetIds,Values=<window-target-id-1>,<window-target-id-2>` |
| `TaskArn` | string | yes | length 1..1600 | The ARN of the task to run. |
| `ServiceRoleArn` | string | no |  | The Amazon Resource Name (ARN) of the IAM service role for Amazon Web Services Systems Manager to assume when running a maintenance window task. If you do not specify a service role ARN, Systems Manager uses a service-linked role in your account. If no appropriate service-linked role for Systems Manager exists in your account, it is created when you run `RegisterTaskWithMaintenanceWindow`.<br>However, for an improved security posture, we strongly recommend creating a custom policy and custom service role for running your maintenance window tasks. The policy can be crafted to provide only the permissions needed for your particular maintenance window tasks. For more information, see [Setting up Maintenance Windows](https://docs.aws.amazon.com/systems-manager/latest/userguide/sysman-maintenance-permissions.html) in the in the Amazon Web Services Systems Manager User Guide. |
| `TaskType` | [MaintenanceWindowTaskType](shapes-2.md#maintenancewindowtasktype) | yes |  | The type of task being registered. |
| `TaskParameters` | map<string, [MaintenanceWindowTaskParameterValueExpression](shapes-2.md#maintenancewindowtaskparametervalueexpression)> | no | sensitive | The parameters that should be passed to the task when it is run.<br>Note:<br>`TaskParameters` has been deprecated. To specify parameters to pass to a task when it runs, instead use the `Parameters` option in the `TaskInvocationParameters` structure. For information about how Systems Manager handles these options for the supported maintenance window task types, see MaintenanceWindowTaskInvocationParameters. |
| `TaskInvocationParameters` | [MaintenanceWindowTaskInvocationParameters](shapes-2.md#maintenancewindowtaskinvocationparameters) | no |  | The parameters that the task should use during execution. Populate only the fields that match the task type. All other fields should be empty. |
| `Priority` | integer | no | range 0.. | The priority of the task in the maintenance window, the lower the number the higher the priority. Tasks in a maintenance window are scheduled in priority order with tasks that have the same priority scheduled in parallel. |
| `MaxConcurrency` | string | no | length 1..7; pattern `^([1-9][0-9]*\|[1-9][0-9]%\|[1-9]%\|100%)$` | The maximum number of targets this task can be run for, in parallel.<br>Note:<br>Although this element is listed as "Required: No", a value can be omitted only when you are registering or updating a [targetless task](https://docs.aws.amazon.com/systems-manager/latest/userguide/maintenance-windows-targetless-tasks.html) You must provide a value in all other cases.<br>For maintenance window tasks without a target specified, you can't supply a value for this option. Instead, the system inserts a placeholder value of `1`. This value doesn't affect the running of your task. |
| `MaxErrors` | string | no | length 1..7; pattern `^([1-9][0-9]*\|[0]\|[1-9][0-9]%\|[0-9]%\|100%)$` | The maximum number of errors allowed before this task stops being scheduled.<br>Note:<br>Although this element is listed as "Required: No", a value can be omitted only when you are registering or updating a [targetless task](https://docs.aws.amazon.com/systems-manager/latest/userguide/maintenance-windows-targetless-tasks.html) You must provide a value in all other cases.<br>For maintenance window tasks without a target specified, you can't supply a value for this option. Instead, the system inserts a placeholder value of `1`. This value doesn't affect the running of your task. |
| `LoggingInfo` | [LoggingInfo](shapes-2.md#logginginfo) | no |  | A structure containing information about an Amazon Simple Storage Service (Amazon S3) bucket to write managed node-level logs to.<br>Note:<br>`LoggingInfo` has been deprecated. To specify an Amazon Simple Storage Service (Amazon S3) bucket to contain logs, instead use the `OutputS3BucketName` and `OutputS3KeyPrefix` options in the `TaskInvocationParameters` structure. For information about how Amazon Web Services Systems Manager handles these options for the supported maintenance window task types, see MaintenanceWindowTaskInvocationParameters. |
| `Name` | string | no | length 3..128; pattern `^[a-zA-Z0-9_\-.]{3,128}$` | An optional name for the task. |
| `Description` | string | no | length 1..128; sensitive | An optional description for the task. |
| `ClientToken` | string | no | length 1..64 | User-provided idempotency token. |
| `CutoffBehavior` | [MaintenanceWindowTaskCutoffBehavior](shapes-2.md#maintenancewindowtaskcutoffbehavior) | no |  | Indicates whether tasks should continue to run after the cutoff time specified in the maintenance windows is reached.<br>- `CONTINUE_TASK`: When the cutoff time is reached, any tasks that are running continue. The default value.<br>- `CANCEL_TASK`:<br>- For Automation, Lambda, Step Functions tasks: When the cutoff time is reached, any task invocations that are already running continue, but no new task invocations are started.<br>- For Run Command tasks: When the cutoff time is reached, the system sends a CancelCommand operation that attempts to cancel the command associated with the task. However, there is no guarantee that the command will be terminated and the underlying process stopped.<br>The status for tasks that are not completed is `TIMED_OUT`. |
| `AlarmConfiguration` | [AlarmConfiguration](shapes-1.md#alarmconfiguration) | no |  | The CloudWatch alarm you want to apply to your maintenance window task. |

Response (`RegisterTaskWithMaintenanceWindowResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `WindowTaskId` | string | length 36..36; pattern `^[0-9a-fA-F]{8}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{12}$` | The ID of the task in the maintenance window. |

Errors: [`DoesNotExistException`](shapes-1.md#doesnotexistexception), [`FeatureNotAvailableException`](shapes-1.md#featurenotavailableexception), [`IdempotentParameterMismatch`](shapes-1.md#idempotentparametermismatch), [`InternalServerError`](shapes-1.md#internalservererror), [`ResourceLimitExceededException`](shapes-3.md#resourcelimitexceededexception)

### `RemoveTagsFromResource`

- Removes tag keys from the specified resource.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.RemoveTagsFromResource`
- CLI: `aws ssm remove-tags-from-resource`
- boto3: `remove_tags_from_resource` (client `ssm`)
- IAM actions: `ssm:RemoveTagsFromResource`

Request (`RemoveTagsFromResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceType` | [ResourceTypeForTagging](shapes-3.md#resourcetypefortagging) | yes |  | The type of resource from which you want to remove a tag.<br>Note:<br>The `ManagedInstance` type for this API operation is only for on-premises managed nodes. Specify the name of the managed node in the following format: `mi-ID_number`. For example, `mi-1a2b3c4d5e6f`. |
| `ResourceId` | string | yes |  | The ID of the resource from which you want to remove tags. For example:<br>ManagedInstance: mi-012345abcde<br>MaintenanceWindow: mw-012345abcde<br>`Automation`: `example-c160-4567-8519-012345abcde`<br>PatchBaseline: pb-012345abcde<br>OpsMetadata object: `ResourceID` for tagging is created from the Amazon Resource Name (ARN) for the object. Specifically, `ResourceID` is created from the strings that come after the word `opsmetadata` in the ARN. For example, an OpsMetadata object with an ARN of `arn:aws:ssm:us-east-2:1234567890:opsmetadata/aws/ssm/MyGroup/appmanager` has a `ResourceID` of either `aws/ssm/MyGroup/appmanager` or `/aws/ssm/MyGroup/appmanager`.<br>For the Document and Parameter values, use the name of the resource.<br>Note:<br>The `ManagedInstance` type for this API operation is only for on-premises managed nodes. Specify the name of the managed node in the following format: mi-ID_number. For example, mi-1a2b3c4d5e6f. |
| `TagKeys` | list<string> | yes |  | Tag keys that you want to remove from the specified resource. |

Response (`RemoveTagsFromResourceResult`):

(no members)

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidResourceId`](shapes-2.md#invalidresourceid), [`InvalidResourceType`](shapes-2.md#invalidresourcetype), [`TooManyUpdates`](shapes-4.md#toomanyupdates)

### `ResetServiceSetting`

- `ServiceSetting` is an account-level setting for an Amazon Web Services service. This setting defines how a user interacts with or uses a service or a feature of a service. For example, if an Amazon Web Services service charges money to the account based on feature or service usage, then the Amazon Web Services service team might create a default setting of "false". This means the user can't use this feature unless they change the setting to "true" and intentionally opt in for a paid feature.<br>Services map a `SettingId` object to a setting value. Amazon Web Services services teams define the default value for a `SettingId`. You can't create a new `SettingId`, but you can overwrite the default value if you have the `ssm:UpdateServiceSetting` permission for the setting. Use the GetServiceSetting API operation to view the current value. Use the UpdateServiceSetting API operation to change the default setting.<br>Reset the service setting for the account to the default value as provisioned by the Amazon Web Services service team.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.ResetServiceSetting`
- CLI: `aws ssm reset-service-setting`
- boto3: `reset_service_setting` (client `ssm`)
- IAM actions: `ssm:ResetServiceSetting`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `ssm:UpdateServiceSetting`

Request (`ResetServiceSettingRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SettingId` | string | yes | length 1..1000 | The Amazon Resource Name (ARN) of the service setting to reset. The setting ID can be one of the following.<br>- `/ssm/appmanager/appmanager-enabled`<br>- `/ssm/automation/customer-script-log-destination`<br>- `/ssm/automation/customer-script-log-group-name`<br>- /ssm/automation/enable-adaptive-concurrency<br>- `/ssm/documents/console/public-sharing-permission`<br>- `/ssm/managed-instance/activation-tier`<br>- `/ssm/managed-instance/default-ec2-instance-management-role`<br>- `/ssm/opsinsights/opscenter`<br>- `/ssm/parameter-store/default-parameter-tier`<br>- `/ssm/parameter-store/high-throughput-enabled` |

Response (`ResetServiceSettingResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ServiceSetting` | [ServiceSetting](shapes-3.md#servicesetting) |  | The current, effective service setting after calling the ResetServiceSetting API operation. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`ServiceSettingNotFound`](shapes-3.md#servicesettingnotfound), [`TooManyUpdates`](shapes-4.md#toomanyupdates)

### `ResumeSession`

- Reconnects a session to a managed node after it has been disconnected. Connections can be resumed for disconnected sessions, but not terminated sessions.<br>Note:<br>This command is primarily for use by client machines to automatically reconnect during intermittent network issues. It isn't intended for any other use.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.ResumeSession`
- CLI: `aws ssm resume-session`
- boto3: `resume_session` (client `ssm`)
- IAM actions: `ssm:ResumeSession`

Request (`ResumeSessionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SessionId` | string | yes | length 1..96 | The ID of the disconnected session to resume. |

Response (`ResumeSessionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SessionId` | string | length 1..96 | The ID of the session. |
| `TokenValue` | string | length 0..300 | An encrypted token value containing session and caller information. Used to authenticate the connection to the managed node. |
| `StreamUrl` | string |  | A URL back to SSM Agent on the managed node that the Session Manager client uses to send commands and receive output from the managed node. Format: `wss://ssmmessages.region.amazonaws.com/v1/data-channel/session-id?stream=(input\|output)`.<br>region represents the Region identifier for an Amazon Web Services Region supported by Amazon Web Services Systems Manager, such as `us-east-2` for the US East (Ohio) Region. For a list of supported region values, see the Region column in [Systems Manager service endpoints](https://docs.aws.amazon.com/general/latest/gr/ssm.html#ssm_region) in the Amazon Web Services General Reference.<br>session-id represents the ID of a Session Manager session, such as `1a2b3c4dEXAMPLE`. |

Errors: [`DoesNotExistException`](shapes-1.md#doesnotexistexception), [`InternalServerError`](shapes-1.md#internalservererror)

### `SendAutomationSignal`

- Sends a signal to an Automation execution to change the current behavior or status of the execution.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.SendAutomationSignal`
- CLI: `aws ssm send-automation-signal`
- boto3: `send_automation_signal` (client `ssm`)
- IAM actions: `ssm:SendAutomationSignal`

Request (`SendAutomationSignalRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutomationExecutionId` | string | yes | length 36..36 | The unique identifier for an existing Automation execution that you want to send the signal to. |
| `SignalType` | [SignalType](shapes-3.md#signaltype) | yes |  | The type of signal to send to an Automation execution. |
| `Payload` | map<string, list<string>> | no | length 1..200 | The data sent with the signal. The data schema depends on the type of signal used in the request.<br>For `Approve` and `Reject` signal types, the payload is an optional comment that you can send with the signal type. For example:<br>`Comment="Looks good"`<br>For `StartStep` and `Resume` signal types, you must send the name of the Automation step to start or resume as the payload. For example:<br>`StepName="step1"`<br>For the `StopStep` signal type, you must send the step execution ID as the payload. For example:<br>`StepExecutionId="97fff367-fc5a-4299-aed8-0123456789ab"` |

Response (`SendAutomationSignalResult`):

(no members)

Errors: [`AutomationExecutionNotFoundException`](shapes-1.md#automationexecutionnotfoundexception), [`AutomationStepNotFoundException`](shapes-1.md#automationstepnotfoundexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidAutomationSignalException`](shapes-1.md#invalidautomationsignalexception)

### `SendCommand`

- Runs commands on one or more managed nodes.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.SendCommand`
- CLI: `aws ssm send-command`
- boto3: `send_command` (client `ssm`)
- IAM actions: `ssm:SendCommand`, `iam:PassRole`

Request (`SendCommandRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceIds` | list<string> | no | length 0..50 | The IDs of the managed nodes where the command should run. Specifying managed node IDs is most useful when you are targeting a limited number of managed nodes, though you can specify up to 50 IDs.<br>To target a larger number of managed nodes, or if you prefer not to list individual node IDs, we recommend using the `Targets` option instead. Using `Targets`, which accepts tag key-value pairs to identify the managed nodes to send commands to, you can a send command to tens, hundreds, or thousands of nodes at once.<br>For more information about how to use targets, see [Run commands at scale](https://docs.aws.amazon.com/systems-manager/latest/userguide/send-commands-multiple.html) in the Amazon Web Services Systems Manager User Guide. |
| `Targets` | list<[Target](shapes-4.md#target)> | no | length 0..5 | An array of search criteria that targets managed nodes using a `Key,Value` combination that you specify. Specifying targets is most useful when you want to send a command to a large number of managed nodes at once. Using `Targets`, which accepts tag key-value pairs to identify managed nodes, you can send a command to tens, hundreds, or thousands of nodes at once.<br>To send a command to a smaller number of managed nodes, you can use the `InstanceIds` option instead.<br>For more information about how to use targets, see [Run commands at scale](https://docs.aws.amazon.com/systems-manager/latest/userguide/send-commands-multiple.html) in the Amazon Web Services Systems Manager User Guide. |
| `DocumentName` | string | yes | pattern `^[a-zA-Z0-9_\-.:/]{3,128}$` | The name of the Amazon Web Services Systems Manager document (SSM document) to run. This can be a public document or a custom document. To run a shared document belonging to another account, specify the document Amazon Resource Name (ARN). For more information about how to use shared documents, see [Sharing SSM documents](https://docs.aws.amazon.com/systems-manager/latest/userguide/ssm-using-shared.html) in the Amazon Web Services Systems Manager User Guide.<br>Note:<br>If you specify a document name or ARN that hasn't been shared with your account, you receive an `InvalidDocument` error. |
| `DocumentVersion` | string | no | pattern `^([$]LATEST\|[$]DEFAULT\|^[1-9][0-9]*$)$` | The SSM document version to use in the request. You can specify $DEFAULT, $LATEST, or a specific version number. If you run commands by using the Command Line Interface (Amazon Web Services CLI), then you must escape the first two options by using a backslash. If you specify a version number, then you don't need to use the backslash. For example:<br>--document-version "\$DEFAULT"<br>--document-version "\$LATEST"<br>--document-version "3" |
| `DocumentHash` | string | no | length 0..256 | The Sha256 or Sha1 hash created by the system when the document was created.<br>Note:<br>Sha1 hashes have been deprecated. |
| `DocumentHashType` | [DocumentHashType](shapes-1.md#documenthashtype) | no |  | Sha256 or Sha1.<br>Note:<br>Sha1 hashes have been deprecated. |
| `TimeoutSeconds` | integer | no | range 30..2592000 | If this time is reached and the command hasn't already started running, it won't run. |
| `Comment` | string | no | length 0..100 | User-specified information about the command, such as a brief description of what the command should do. |
| `Parameters` | map<string, list<string>> | no | sensitive | The required and optional parameters specified in the document being run. |
| `OutputS3Region` | string | no | length 3..20 | (Deprecated) You can no longer specify this parameter. The system ignores it. Instead, Systems Manager automatically determines the Amazon Web Services Region of the S3 bucket. |
| `OutputS3BucketName` | string | no | length 3..63 | The name of the S3 bucket where command execution responses should be stored. |
| `OutputS3KeyPrefix` | string | no | length 0..500 | The directory structure within the S3 bucket where the responses should be stored. |
| `MaxConcurrency` | string | no | length 1..7; pattern `^([1-9][0-9]*\|[1-9][0-9]%\|[1-9]%\|100%)$` | (Optional) The maximum number of managed nodes that are allowed to run the command at the same time. You can specify a number such as 10 or a percentage such as 10%. The default value is `50`. For more information about how to use `MaxConcurrency`, see [Using concurrency controls](https://docs.aws.amazon.com/systems-manager/latest/userguide/send-commands-multiple.html#send-commands-velocity) in the Amazon Web Services Systems Manager User Guide. |
| `MaxErrors` | string | no | length 1..7; pattern `^([1-9][0-9]*\|[0]\|[1-9][0-9]%\|[0-9]%\|100%)$` | The maximum number of errors allowed without the command failing. When the command fails one more time beyond the value of `MaxErrors`, the systems stops sending the command to additional targets. You can specify a number like 10 or a percentage like 10%. The default value is `0`. For more information about how to use `MaxErrors`, see [Using error controls](https://docs.aws.amazon.com/systems-manager/latest/userguide/send-commands-multiple.html#send-commands-maxerrors) in the Amazon Web Services Systems Manager User Guide. |
| `ServiceRoleArn` | string | no |  | The ARN of the Identity and Access Management (IAM) service role to use to publish Amazon Simple Notification Service (Amazon SNS) notifications for Run Command commands.<br>This role must provide the `sns:Publish` permission for your notification topic. For information about creating and using this service role, see [Monitoring Systems Manager status changes using Amazon SNS notifications](https://docs.aws.amazon.com/systems-manager/latest/userguide/monitoring-sns-notifications.html) in the Amazon Web Services Systems Manager User Guide. |
| `NotificationConfig` | [NotificationConfig](shapes-2.md#notificationconfig) | no |  | Configurations for sending notifications. |
| `CloudWatchOutputConfig` | [CloudWatchOutputConfig](shapes-1.md#cloudwatchoutputconfig) | no |  | Enables Amazon Web Services Systems Manager to send Run Command output to Amazon CloudWatch Logs. Run Command is a tool in Amazon Web Services Systems Manager. |
| `AlarmConfiguration` | [AlarmConfiguration](shapes-1.md#alarmconfiguration) | no |  | The CloudWatch alarm you want to apply to your command. |

Response (`SendCommandResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Command` | [Command](shapes-4.md#command) |  | The request as it was received by Systems Manager. Also provides the command ID which can be used future references to this request. |

Errors: [`DuplicateInstanceId`](shapes-1.md#duplicateinstanceid), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidDocument`](shapes-2.md#invaliddocument), [`InvalidDocumentVersion`](shapes-2.md#invaliddocumentversion), [`InvalidInstanceId`](shapes-2.md#invalidinstanceid), [`InvalidNotificationConfig`](shapes-2.md#invalidnotificationconfig), [`InvalidOutputFolder`](shapes-2.md#invalidoutputfolder), [`InvalidParameters`](shapes-2.md#invalidparameters), [`InvalidRole`](shapes-2.md#invalidrole), [`MaxDocumentSizeExceeded`](shapes-2.md#maxdocumentsizeexceeded), [`UnsupportedPlatformType`](shapes-4.md#unsupportedplatformtype)

### `StartAccessRequest`

- Starts the workflow for just-in-time node access sessions.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.StartAccessRequest`
- CLI: `aws ssm start-access-request`
- boto3: `start_access_request` (client `ssm`)
- IAM actions: `ssm:AddTagsToResource`, `ssm:StartAccessRequest`

Request (`StartAccessRequestRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Reason` | string | yes | length 1..256 | A brief description explaining why you are requesting access to the node. |
| `Targets` | list<[Target](shapes-4.md#target)> | yes | length 0..5 | The node you are requesting access to. |
| `Tags` | list<[Tag](shapes-4.md#tag)> | no | length 0..1000 | Key-value pairs of metadata you want to assign to the access request. |

Response (`StartAccessRequestResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AccessRequestId` | string | pattern `^(oi)-[0-9a-f]{12}$` | The ID of the access request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-4.md#throttlingexception), [`ValidationException`](shapes-4.md#validationexception)

### `StartAssociationsOnce`

- Runs an association immediately and only one time. This operation can be helpful when troubleshooting associations.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.StartAssociationsOnce`
- CLI: `aws ssm start-associations-once`
- boto3: `start_associations_once` (client `ssm`)
- IAM actions: `ssm:StartAssociationsOnce`

Request (`StartAssociationsOnceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssociationIds` | list<string> | yes | length 1..10 | The association IDs that you want to run immediately and only one time. |

Response (`StartAssociationsOnceResult`):

(no members)

Errors: [`AssociationDoesNotExist`](shapes-1.md#associationdoesnotexist), [`InvalidAssociation`](shapes-1.md#invalidassociation)

### `StartAutomationExecution`

- Initiates execution of an Automation runbook.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.StartAutomationExecution`
- CLI: `aws ssm start-automation-execution`
- boto3: `start_automation_execution` (client `ssm`)
- IAM actions: `ssm:AddTagsToResource`, `ssm:StartAutomationExecution`, `iam:PassRole`

Request (`StartAutomationExecutionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DocumentName` | string | yes | pattern `^[a-zA-Z0-9_\-.:/]{3,128}$` | The name of the SSM document to run. This can be a public document or a custom document. To run a shared document belonging to another account, specify the document ARN. For more information about how to use shared documents, see [Sharing SSM documents](https://docs.aws.amazon.com/systems-manager/latest/userguide/documents-ssm-sharing.html) in the Amazon Web Services Systems Manager User Guide. |
| `DocumentVersion` | string | no | pattern `^([$]LATEST\|[$]DEFAULT\|^[1-9][0-9]*$)$` | The version of the Automation runbook to use for this execution. |
| `Parameters` | map<string, list<string>> | no | length 1..200 | A key-value map of execution parameters, which match the declared parameters in the Automation runbook. |
| `ClientToken` | string | no | length 36..36; pattern `^[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}$` | User-provided idempotency token. The token must be unique, is case insensitive, enforces the UUID format, and can't be reused. |
| `Mode` | [ExecutionMode](shapes-1.md#executionmode) | no |  | The execution mode of the automation. Valid modes include the following: Auto and Interactive. The default mode is Auto. |
| `TargetParameterName` | string | no | length 1..50 | The name of the parameter used as the target resource for the rate-controlled execution. Required if you specify targets. |
| `Targets` | list<[Target](shapes-4.md#target)> | no | length 0..1 | A key-value mapping to target resources. Required if you specify TargetParameterName.<br>If both this parameter and the `TargetLocation:Targets` parameter are supplied, `TargetLocation:Targets` takes precedence. |
| `TargetMaps` | list<map<string, list<string>>> | no | length 0..300 | A key-value mapping of document parameters to target resources. Both Targets and TargetMaps can't be specified together. |
| `MaxConcurrency` | string | no | length 1..7; pattern `^([1-9][0-9]*\|[1-9][0-9]%\|[1-9]%\|100%)$` | The maximum number of targets allowed to run this task in parallel. You can specify a number, such as 10, or a percentage, such as 10%. The default value is `10`.<br>If both this parameter and the `TargetLocation:TargetsMaxConcurrency` are supplied, `TargetLocation:TargetsMaxConcurrency` takes precedence. |
| `MaxErrors` | string | no | length 1..7; pattern `^([1-9][0-9]*\|[0]\|[1-9][0-9]%\|[0-9]%\|100%)$` | The number of errors that are allowed before the system stops running the automation on additional targets. You can specify either an absolute number of errors, for example 10, or a percentage of the target set, for example 10%. If you specify 3, for example, the system stops running the automation when the fourth error is received. If you specify 0, then the system stops running the automation on additional targets after the first error result is returned. If you run an automation on 50 resources and set max-errors to 10%, then the system stops running the automation on additional targets when the sixth error is received.<br>Executions that are already running an automation when max-errors is reached are allowed to complete, but some of these executions may fail as well. If you need to ensure that there won't be more than max-errors failed executions, set max-concurrency to 1 so the executions proceed one at a time.<br>If this parameter and the `TargetLocation:TargetsMaxErrors` parameter are both supplied, `TargetLocation:TargetsMaxErrors` takes precedence. |
| `TargetLocations` | list<[TargetLocation](shapes-4.md#targetlocation)> | no | length 1..100 | A location is a combination of Amazon Web Services Regions and/or Amazon Web Services accounts where you want to run the automation. Use this operation to start an automation in multiple Amazon Web Services Regions and multiple Amazon Web Services accounts. For more information, see [Running automations in multiple Amazon Web Services Regions and accounts](https://docs.aws.amazon.com/systems-manager/latest/userguide/systems-manager-automation-multiple-accounts-and-regions.html) in the Amazon Web Services Systems Manager User Guide. |
| `Tags` | list<[Tag](shapes-4.md#tag)> | no | length 0..1000 | Optional metadata that you assign to a resource. You can specify a maximum of five tags for an automation. Tags enable you to categorize a resource in different ways, such as by purpose, owner, or environment. For example, you might want to tag an automation to identify an environment or operating system. In this case, you could specify the following key-value pairs:<br>- `Key=environment,Value=test`<br>- `Key=OS,Value=Windows`<br>Note:<br>The `Array Members` maximum value is reported as 1000. This number includes capacity reserved for internal operations. When calling the `StartAutomationExecution` action, you can specify a maximum of 5 tags. You can, however, use the AddTagsToResource action to add up to a total of 50 tags to an existing automation configuration. |
| `AlarmConfiguration` | [AlarmConfiguration](shapes-1.md#alarmconfiguration) | no |  | The CloudWatch alarm you want to apply to your automation. |
| `TargetLocationsURL` | string | no | pattern `^https:\/\/[-a-zA-Z0-9@:%._\+~#=]{1,253}\.s3(\.[a-z\d-]{9,16})?\.amazonaws\.com\/.{1,2000}$` | Specify a publicly accessible URL for a file that contains the `TargetLocations` body. Currently, only files in presigned Amazon S3 buckets are supported. |

Response (`StartAutomationExecutionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AutomationExecutionId` | string | length 36..36 | The unique ID of a newly scheduled automation execution. |

Errors: [`AutomationDefinitionNotFoundException`](shapes-1.md#automationdefinitionnotfoundexception), [`AutomationDefinitionVersionNotFoundException`](shapes-1.md#automationdefinitionversionnotfoundexception), [`AutomationExecutionLimitExceededException`](shapes-1.md#automationexecutionlimitexceededexception), [`IdempotentParameterMismatch`](shapes-1.md#idempotentparametermismatch), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidAutomationExecutionParametersException`](shapes-1.md#invalidautomationexecutionparametersexception), [`InvalidTarget`](shapes-2.md#invalidtarget)

### `StartChangeRequestExecution`

- Important:<br>Amazon Web Services Systems Manager Change Manager is no longer open to new customers. Existing customers can continue to use the service as normal. For more information, see [Amazon Web Services Systems Manager Change Manager availability change](https://docs.aws.amazon.com/systems-manager/latest/userguide/change-manager-availability-change.html).<br>Creates a change request for Change Manager. The Automation runbooks specified in the change request run only after all required approvals for the change request have been received.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.StartChangeRequestExecution`
- CLI: `aws ssm start-change-request-execution`
- boto3: `start_change_request_execution` (client `ssm`)
- IAM actions: `ssm:StartChangeRequestExecution`, `iam:PassRole`

Request (`StartChangeRequestExecutionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ScheduledTime` | timestamp | no |  | The date and time specified in the change request to run the Automation runbooks.<br>Note:<br>The Automation runbooks specified for the runbook workflow can't run until all required approvals for the change request have been received. |
| `DocumentName` | string | yes | pattern `^[a-zA-Z0-9_\-.:/]{3,128}$` | The name of the change template document to run during the runbook workflow. |
| `DocumentVersion` | string | no | pattern `^([$]LATEST\|[$]DEFAULT\|^[1-9][0-9]*$)$` | The version of the change template document to run during the runbook workflow. |
| `Parameters` | map<string, list<string>> | no | length 1..200 | A key-value map of parameters that match the declared parameters in the change template document. |
| `ChangeRequestName` | string | no | length 1..1024 | The name of the change request associated with the runbook workflow to be run. |
| `ClientToken` | string | no | length 36..36; pattern `^[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}$` | The user-provided idempotency token. The token must be unique, is case insensitive, enforces the UUID format, and can't be reused. |
| `AutoApprove` | boolean | no | model default `false` | Indicates whether the change request can be approved automatically without the need for manual approvals.<br>If `AutoApprovable` is enabled in a change template, then setting `AutoApprove` to `true` in `StartChangeRequestExecution` creates a change request that bypasses approver review.<br>Note:<br>Change Calendar restrictions are not bypassed in this scenario. If the state of an associated calendar is `CLOSED`, change freeze approvers must still grant permission for this change request to run. If they don't, the change won't be processed until the calendar state is again `OPEN`. |
| `Runbooks` | list<[Runbook](shapes-4.md#runbook)> | yes | length 1..1 | Information about the Automation runbooks that are run during the runbook workflow.<br>Note:<br>The Automation runbooks specified for the runbook workflow can't run until all required approvals for the change request have been received. |
| `Tags` | list<[Tag](shapes-4.md#tag)> | no | length 0..1000 | Optional metadata that you assign to a resource. You can specify a maximum of five tags for a change request. Tags enable you to categorize a resource in different ways, such as by purpose, owner, or environment. For example, you might want to tag a change request to identify an environment or target Amazon Web Services Region. In this case, you could specify the following key-value pairs:<br>- `Key=Environment,Value=Production`<br>- `Key=Region,Value=us-east-2`<br>Note:<br>The `Array Members` maximum value is reported as 1000. This number includes capacity reserved for internal operations. When calling the `StartChangeRequestExecution` action, you can specify a maximum of 5 tags. You can, however, use the AddTagsToResource action to add up to a total of 50 tags to an existing change request configuration. |
| `ScheduledEndTime` | timestamp | no |  | The time that the requester expects the runbook workflow related to the change request to complete. The time is an estimate only that the requester provides for reviewers. |
| `ChangeDetails` | string | no | length 1..32768 | User-provided details about the change. If no details are provided, content specified in the Template information section of the associated change template is added. |

Response (`StartChangeRequestExecutionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AutomationExecutionId` | string | length 36..36 | The unique ID of a runbook workflow operation. (A runbook workflow is a type of Automation operation.) |

Errors: [`AutomationDefinitionNotApprovedException`](shapes-1.md#automationdefinitionnotapprovedexception), [`AutomationDefinitionNotFoundException`](shapes-1.md#automationdefinitionnotfoundexception), [`AutomationDefinitionVersionNotFoundException`](shapes-1.md#automationdefinitionversionnotfoundexception), [`AutomationExecutionLimitExceededException`](shapes-1.md#automationexecutionlimitexceededexception), [`IdempotentParameterMismatch`](shapes-1.md#idempotentparametermismatch), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidAutomationExecutionParametersException`](shapes-1.md#invalidautomationexecutionparametersexception), [`NoLongerSupportedException`](shapes-2.md#nolongersupportedexception)

### `StartExecutionPreview`

- Initiates the process of creating a preview showing the effects that running a specified Automation runbook would have on the targeted resources.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.StartExecutionPreview`
- CLI: `aws ssm start-execution-preview`
- boto3: `start_execution_preview` (client `ssm`)
- IAM actions: `ssm:AddTagsToResource`, `ssm:StartExecutionPreview`

Request (`StartExecutionPreviewRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DocumentName` | string | yes | pattern `^[a-zA-Z0-9_\-.]{3,128}$` | The name of the Automation runbook to run. The result of the execution preview indicates what the impact would be of running this runbook. |
| `DocumentVersion` | string | no | pattern `^([$]LATEST\|[$]DEFAULT\|^[1-9][0-9]*$)$` | The version of the Automation runbook to run. The default value is `$DEFAULT`. |
| `ExecutionInputs` | [ExecutionInputs](shapes-4.md#executioninputs) | no |  | Information about the inputs that can be specified for the preview operation. |

Response (`StartExecutionPreviewResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ExecutionPreviewId` | string | length 36..36; pattern `^[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}$` | The ID of the execution preview generated by the system. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`ValidationException`](shapes-4.md#validationexception)

Example from the model (`smithy.api#examples` of `StartExecutionPreview`, lines 30807-30816 of the model file, verbatim): StartExecutionPreview

```json
          {
            "title": "StartExecutionPreview",
            "documentation": "This example illustrates one usage of StartExecutionPreview",
            "input": {
              "DocumentName": "AWS-StartEC2Instance"
            },
            "output": {
              "ExecutionPreviewId": "2f27d6e5-9676-4708-b8bd-aef0ab47bb26"
            }
          }
```

### `StartSession`

- Initiates a connection to a target (for example, a managed node) for a Session Manager session. Returns a URL and token that can be used to open a WebSocket connection for sending input and receiving outputs.<br>Note:<br>Amazon Web Services CLI usage: `start-session` is an interactive command that requires the Session Manager plugin to be installed on the client machine making the call. For information, see [Install the Session Manager plugin for the Amazon Web Services CLI](https://docs.aws.amazon.com/systems-manager/latest/userguide/session-manager-working-with-install-plugin.html) in the Amazon Web Services Systems Manager User Guide.<br>Amazon Web Services Tools for PowerShell usage: Start-SSMSession isn't currently supported by Amazon Web Services Tools for PowerShell on Windows local machines.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.StartSession`
- CLI: `aws ssm start-session`
- boto3: `start_session` (client `ssm`)
- IAM actions: `ssm:StartSession`

Request (`StartSessionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Target` | string | yes | length 1..400 | The managed node to connect to for the session. |
| `DocumentName` | string | no | pattern `^[a-zA-Z0-9_\-.:/]{3,128}$` | The name of the SSM document you want to use to define the type of session, input parameters, or preferences for the session. For example, `SSM-SessionManagerRunShell`. You can call the GetDocument API to verify the document exists before attempting to start a session. If no document name is provided, a shell to the managed node is launched by default. For more information, see [Start a session](https://docs.aws.amazon.com/systems-manager/latest/userguide/session-manager-working-with-sessions-start.html) in the Amazon Web Services Systems Manager User Guide. |
| `Reason` | string | no | length 1..256; pattern `^.{1,256}$` | The reason for connecting to the instance. This value is included in the details for the Amazon CloudWatch Events event created when you start the session. |
| `Parameters` | map<string, list<string>> | no |  | The values you want to specify for the parameters defined in the Session document. For more information about these parameters, see [Create a Session Manager preferences document](https://docs.aws.amazon.com/systems-manager/latest/userguide/getting-started-create-preferences-cli.html) in the Amazon Web Services Systems Manager User Guide. |

Response (`StartSessionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SessionId` | string | length 1..96 | The ID of the session. |
| `TokenValue` | string | length 0..300 | An encrypted token value containing session and caller information. This token is used to authenticate the connection to the managed node, and is valid only long enough to ensure the connection is successful. Never share your session's token. |
| `StreamUrl` | string |  | A URL back to SSM Agent on the managed node that the Session Manager client uses to send commands and receive output from the node. Format: `wss://ssmmessages.region.amazonaws.com/v1/data-channel/session-id?stream=(input\|output)`<br>region represents the Region identifier for an Amazon Web Services Region supported by Amazon Web Services Systems Manager, such as `us-east-2` for the US East (Ohio) Region. For a list of supported region values, see the Region column in [Systems Manager service endpoints](https://docs.aws.amazon.com/general/latest/gr/ssm.html#ssm_region) in the Amazon Web Services General Reference.<br>session-id represents the ID of a Session Manager session, such as `1a2b3c4dEXAMPLE`. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidDocument`](shapes-2.md#invaliddocument), [`TargetNotConnected`](shapes-4.md#targetnotconnected)

### `StopAutomationExecution`

- Stop an Automation that is currently running.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.StopAutomationExecution`
- CLI: `aws ssm stop-automation-execution`
- boto3: `stop_automation_execution` (client `ssm`)
- IAM actions: `ssm:StopAutomationExecution`

Request (`StopAutomationExecutionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutomationExecutionId` | string | yes | length 36..36 | The execution ID of the Automation to stop. |
| `Type` | [StopType](shapes-3.md#stoptype) | no |  | The stop request type. Valid types include the following: Cancel and Complete. The default type is Cancel. |

Response (`StopAutomationExecutionResult`):

(no members)

Errors: [`AutomationExecutionNotFoundException`](shapes-1.md#automationexecutionnotfoundexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidAutomationStatusUpdateException`](shapes-1.md#invalidautomationstatusupdateexception)

### `TerminateSession`

- Permanently ends a session and closes the data connection between the Session Manager client and SSM Agent on the managed node. A terminated session can't be resumed.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.TerminateSession`
- CLI: `aws ssm terminate-session`
- boto3: `terminate_session` (client `ssm`)
- IAM actions: `ssm:TerminateSession`

Request (`TerminateSessionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SessionId` | string | yes | length 1..96 | The ID of the session to terminate. |

Response (`TerminateSessionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SessionId` | string | length 1..96 | The ID of the session that has been terminated. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror)

### `UnlabelParameterVersion`

- Remove a label or labels from a parameter.<br>Parameter names can't contain spaces. The service removes any spaces specified for the beginning or end of a parameter name. If the specified name for a parameter contains spaces between characters, the request fails with a `ValidationException` error.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.UnlabelParameterVersion`
- CLI: `aws ssm unlabel-parameter-version`
- boto3: `unlabel_parameter_version` (client `ssm`)
- IAM actions: `ssm:UnlabelParameterVersion`

Request (`UnlabelParameterVersionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..2048 | The name of the parameter from which you want to delete one or more labels.<br>Note:<br>You can't enter the Amazon Resource Name (ARN) for a parameter, only the parameter name itself. |
| `ParameterVersion` | long | yes |  | The specific version of the parameter which you want to delete one or more labels from. If it isn't present, the call will fail. |
| `Labels` | list<string> | yes | length 1..10 | One or more labels to delete from the specified parameter version. |

Response (`UnlabelParameterVersionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RemovedLabels` | list<string> | length 1..10 | A list of all labels deleted from the parameter. |
| `InvalidLabels` | list<string> | length 1..10 | The labels that aren't attached to the given parameter version. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`ParameterNotFound`](shapes-3.md#parameternotfound), [`ParameterVersionNotFound`](shapes-3.md#parameterversionnotfound), [`TooManyUpdates`](shapes-4.md#toomanyupdates)

### `UpdateAssociation`

- Updates an association. You can update the association name and version, the document version, schedule, parameters, and Amazon Simple Storage Service (Amazon S3) output. When you call `UpdateAssociation`, the system removes all optional parameters from the request and overwrites the association with null values for those parameters. This is by design. You must specify all optional parameters in the call, even if you are not changing the parameters. This includes the `Name` parameter. Before calling this API action, we recommend that you call the DescribeAssociation API operation and make a note of all optional parameters required for your `UpdateAssociation` call.<br>In order to call this API operation, a user, group, or role must be granted permission to call the DescribeAssociation API operation. If you don't have permission to call `DescribeAssociation`, then you receive the following error: `An error occurred (AccessDeniedException) when calling the UpdateAssociation operation: User: <user_arn> isn't authorized to perform: ssm:DescribeAssociation on resource: <resource_arn>`<br>Important:<br>When you update an association, the association immediately runs against the specified targets. You can add the `ApplyOnlyAtCronInterval` parameter to run the association during the next schedule run.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.UpdateAssociation`
- CLI: `aws ssm update-association`
- boto3: `update_association` (client `ssm`)
- IAM actions: `ssm:UpdateAssociation`, `iam:PassRole`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `ssm:DescribeAssociation`

Request (`UpdateAssociationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssociationId` | string | yes | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The ID of the association you want to update. |
| `Parameters` | map<string, list<string>> | no | sensitive | The parameters you want to update for the association. If you create a parameter using Parameter Store, a tool in Amazon Web Services Systems Manager, you can reference the parameter using `{{ssm:parameter-name}}`. |
| `DocumentVersion` | string | no | pattern `^([$]LATEST\|[$]DEFAULT\|^[1-9][0-9]*$)$` | The document version you want update for the association.<br>Important:<br>State Manager doesn't support running associations that use a new version of a document if that document is shared from another account. State Manager always runs the `default` version of a document if shared from another account, even though the Systems Manager console shows that a new version was processed. If you want to run an association using a new version of a document shared form another account, you must set the document version to `default`. |
| `ScheduleExpression` | string | no | length 1..256 | The cron expression used to schedule the association that you want to update. |
| `OutputLocation` | [InstanceAssociationOutputLocation](shapes-3.md#instanceassociationoutputlocation) | no |  | An S3 bucket where you want to store the results of this request. |
| `Name` | string | no | pattern `^[a-zA-Z0-9_\-.:/]{3,128}$` | The name of the SSM Command document or Automation runbook that contains the configuration information for the managed node.<br>You can specify Amazon Web Services-predefined documents, documents you created, or a document that is shared with you from another account.<br>For Systems Manager document (SSM document) that are shared with you from other Amazon Web Services accounts, you must specify the complete SSM document ARN, in the following format:<br>`arn:aws:ssm:region:account-id:document/document-name`<br>For example:<br>`arn:aws:ssm:us-east-2:12345678912:document/My-Shared-Document`<br>For Amazon Web Services-predefined documents and SSM documents you created in your account, you only need to specify the document name. For example, `AWS-ApplyPatchBaseline` or `My-Document`. |
| `Targets` | list<[Target](shapes-4.md#target)> | no | length 0..5 | The targets of the association. |
| `AssociationName` | string | no | pattern `^[a-zA-Z0-9_\-.]{3,128}$` | The name of the association that you want to update. |
| `AssociationVersion` | string | no | pattern `^(([$]LATEST)\|([1-9][0-9]*))$` | This parameter is provided for concurrency control purposes. You must specify the latest association version in the service. If you want to ensure that this request succeeds, either specify `$LATEST`, or omit this parameter. |
| `AutomationTargetParameterName` | string | no | length 1..50 | Choose the parameter that will define how your automation will branch out. This target is required for associations that use an Automation runbook and target resources by using rate controls. Automation is a tool in Amazon Web Services Systems Manager. |
| `MaxErrors` | string | no | length 1..7; pattern `^([1-9][0-9]*\|[0]\|[1-9][0-9]%\|[0-9]%\|100%)$` | The number of errors that are allowed before the system stops sending requests to run the association on additional targets. You can specify either an absolute number of errors, for example 10, or a percentage of the target set, for example 10%. If you specify 3, for example, the system stops sending requests when the fourth error is received. If you specify 0, then the system stops sending requests after the first error is returned. If you run an association on 50 managed nodes and set `MaxError` to 10%, then the system stops sending the request when the sixth error is received.<br>Executions that are already running an association when `MaxErrors` is reached are allowed to complete, but some of these executions may fail as well. If you need to ensure that there won't be more than max-errors failed executions, set `MaxConcurrency` to 1 so that executions proceed one at a time. |
| `MaxConcurrency` | string | no | length 1..7; pattern `^([1-9][0-9]*\|[1-9][0-9]%\|[1-9]%\|100%)$` | The maximum number of targets allowed to run the association at the same time. You can specify a number, for example 10, or a percentage of the target set, for example 10%. The default value is 100%, which means all targets run the association at the same time.<br>If a new managed node starts and attempts to run an association while Systems Manager is running `MaxConcurrency` associations, the association is allowed to run. During the next association interval, the new managed node will process its association within the limit specified for `MaxConcurrency`. |
| `ComplianceSeverity` | [AssociationComplianceSeverity](shapes-1.md#associationcomplianceseverity) | no |  | The severity level to assign to the association. |
| `SyncCompliance` | [AssociationSyncCompliance](shapes-1.md#associationsynccompliance) | no |  | The mode for generating association compliance. You can specify `AUTO` or `MANUAL`. In `AUTO` mode, the system uses the status of the association execution to determine the compliance status. If the association execution runs successfully, then the association is `COMPLIANT`. If the association execution doesn't run successfully, the association is `NON-COMPLIANT`.<br>In `MANUAL` mode, you must specify the `AssociationId` as a parameter for the PutComplianceItems API operation. In this case, compliance data isn't managed by State Manager, a tool in Amazon Web Services Systems Manager. It is managed by your direct call to the PutComplianceItems API operation.<br>By default, all associations use `AUTO` mode. |
| `ApplyOnlyAtCronInterval` | boolean | no | model default `false` | By default, when you update an association, the system runs it immediately after it is updated and then according to the schedule you specified. Specify `true` for `ApplyOnlyAtCronInterval` if you want the association to run only according to the schedule you specified.<br>If you chose this option when you created an association and later you edit that association or you make changes to the Automation runbook or SSM document on which that association is based, State Manager applies the association at the next specified cron interval. For example, if you chose the `Latest` version of an SSM document when you created an association and you edit the association by choosing a different document version on the Documents page, State Manager applies the association at the next specified cron interval if you previously set `ApplyOnlyAtCronInterval` to `true`. If this option wasn't selected, State Manager immediately runs the association.<br>For more information, see [Understanding when associations are applied to resources](https://docs.aws.amazon.com/systems-manager/latest/userguide/state-manager-about.html#state-manager-about-scheduling) and [About target updates with Automation runbooks](https://docs.aws.amazon.com/systems-manager/latest/userguide/state-manager-about.html#runbook-target-updates) in the Amazon Web Services Systems Manager User Guide.<br>This parameter isn't supported for rate expressions.<br>You can reset this parameter. To do so, specify the `no-apply-only-at-cron-interval` parameter when you update the association from the command line. This parameter forces the association to run immediately after updating it and according to the interval specified. |
| `CalendarNames` | list<string> | no |  | The names or Amazon Resource Names (ARNs) of the Change Calendar type documents you want to gate your associations under. The associations only run when that change calendar is open. For more information, see [Amazon Web Services Systems Manager Change Calendar](https://docs.aws.amazon.com/systems-manager/latest/userguide/systems-manager-change-calendar) in the Amazon Web Services Systems Manager User Guide. |
| `TargetLocations` | list<[TargetLocation](shapes-4.md#targetlocation)> | no | length 1..100 | A location is a combination of Amazon Web Services Regions and Amazon Web Services accounts where you want to run the association. Use this action to update an association in multiple Regions and multiple accounts.<br>Note:<br>The `TargetLocationAlarmConfiguration` parameter is not supported by State Manager. |
| `ScheduleOffset` | integer | no | range 1..6 | Number of days to wait after the scheduled day to run an association. For example, if you specified a cron schedule of `cron(0 0 ? * THU#2 *)`, you could specify an offset of 3 to run the association each Sunday after the second Thursday of the month. For more information about cron schedules for associations, see [Reference: Cron and rate expressions for Systems Manager](https://docs.aws.amazon.com/systems-manager/latest/userguide/reference-cron-and-rate-expressions.html) in the Amazon Web Services Systems Manager User Guide.<br>Note:<br>To use offsets, you must specify the `ApplyOnlyAtCronInterval` parameter. This option tells the system not to run an association immediately after you create it. |
| `Duration` | integer | no | range 1..24 | The number of hours the association can run before it is canceled. Duration applies to associations that are currently running, and any pending and in progress commands on all targets. If a target was taken offline for the association to run, it is made available again immediately, without a reboot.<br>The `Duration` parameter applies only when both these conditions are true:<br>- The association for which you specify a duration is cancelable according to the parameters of the SSM command document or Automation runbook associated with this execution.<br>- The command specifies the `[ApplyOnlyAtCronInterval](https://docs.aws.amazon.com/systems-manager/latest/APIReference/API_UpdateAssociation.html#systemsmanager-UpdateAssociation-request-ApplyOnlyAtCronInterval)` parameter, which means that the association doesn't run immediately after it is updated, but only according to the specified schedule. |
| `TargetMaps` | list<map<string, list<string>>> | no | length 0..300 | A key-value mapping of document parameters to target resources. Both Targets and TargetMaps can't be specified together. |
| `AlarmConfiguration` | [AlarmConfiguration](shapes-1.md#alarmconfiguration) | no |  |  |
| `AssociationDispatchAssumeRole` | string | no | length 1..512; pattern `^arn:aws(-[^:]+)?:iam::[0-9]{12}:role/.+$` | A role used by association to take actions on your behalf. State Manager will assume this role and call required APIs when dispatching configurations to nodes. If not specified, [service-linked role for Systems Manager](https://docs.aws.amazon.com/systems-manager/latest/userguide/using-service-linked-roles.html) will be used by default.<br>Note:<br>It is recommended that you define a custom IAM role so that you have full control of the permissions that State Manager has when taking actions on your behalf.<br>Service-linked role support in State Manager is being phased out. Associations relying on service-linked role may require updates in the future to continue functioning properly. |

Response (`UpdateAssociationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AssociationDescription` | [AssociationDescription](shapes-4.md#associationdescription) |  | The description of the association that was updated. |

Errors: [`AssociationDoesNotExist`](shapes-1.md#associationdoesnotexist), [`AssociationVersionLimitExceeded`](shapes-1.md#associationversionlimitexceeded), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidAssociationVersion`](shapes-1.md#invalidassociationversion), [`InvalidDocument`](shapes-2.md#invaliddocument), [`InvalidDocumentVersion`](shapes-2.md#invaliddocumentversion), [`InvalidOutputLocation`](shapes-2.md#invalidoutputlocation), [`InvalidParameters`](shapes-2.md#invalidparameters), [`InvalidSchedule`](shapes-2.md#invalidschedule), [`InvalidTarget`](shapes-2.md#invalidtarget), [`InvalidTargetMaps`](shapes-2.md#invalidtargetmaps), [`InvalidUpdate`](shapes-2.md#invalidupdate), [`TooManyUpdates`](shapes-4.md#toomanyupdates)

### `UpdateAssociationStatus`

- Updates the status of the Amazon Web Services Systems Manager document (SSM document) associated with the specified managed node.<br>`UpdateAssociationStatus` is primarily used by the Amazon Web Services Systems Manager Agent (SSM Agent) to report status updates about your associations and is only used for associations created with the `InstanceId` legacy parameter.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.UpdateAssociationStatus`
- CLI: `aws ssm update-association-status`
- boto3: `update_association_status` (client `ssm`)
- IAM actions: `ssm:UpdateAssociationStatus`

Request (`UpdateAssociationStatusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^[a-zA-Z0-9_\-.:/]{3,128}$` | The name of the SSM document. |
| `InstanceId` | string | yes | pattern `^(^i-(\w{8}\|\w{17})$)\|(^mi-\w{17}$)$` | The managed node ID. |
| `AssociationStatus` | [AssociationStatus](shapes-1.md#associationstatus) | yes |  | The association status. |

Response (`UpdateAssociationStatusResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AssociationDescription` | [AssociationDescription](shapes-4.md#associationdescription) |  | Information about the association. |

Errors: [`AssociationDoesNotExist`](shapes-1.md#associationdoesnotexist), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidDocument`](shapes-2.md#invaliddocument), [`InvalidInstanceId`](shapes-2.md#invalidinstanceid), [`StatusUnchanged`](shapes-3.md#statusunchanged), [`TooManyUpdates`](shapes-4.md#toomanyupdates)

### `UpdateCloudConnector`

- Updates an existing cloud connector with new configuration details.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.UpdateCloudConnector`
- CLI: `aws ssm update-cloud-connector`
- boto3: `update_cloud_connector` (client `ssm`)
- IAM actions: `ssm:UpdateCloudConnector`

Request (`UpdateCloudConnectorRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CloudConnectorId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the cloud connector to update. |
| `DisplayName` | string | no | length 1..256; pattern `^([\p{L}\p{Z}\p{N}\p{P}\p{M}]*)$` | A new friendly name for the cloud connector. |
| `Configuration` | [CloudConnectorConfiguration](shapes-1.md#cloudconnectorconfiguration) | no |  | The updated configuration details for connecting to the third-party cloud environment. |
| `Description` | string | no | length 0..1024; pattern `^([\p{L}\p{Z}\p{N}\p{P}\p{M}]*)$` | A new description for the cloud connector. |

Response (`UpdateCloudConnectorResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CloudConnectorId` | string | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the cloud connector that was updated. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerError`](shapes-1.md#internalservererror), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception)

### `UpdateDocument`

- Updates one or more values for an SSM document.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.UpdateDocument`
- CLI: `aws ssm update-document`
- boto3: `update_document` (client `ssm`)
- IAM actions: `ssm:GetDocument`, `ssm:UpdateDocument`, `iam:PassRole`

Request (`UpdateDocumentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Content` | string | yes | length 1.. | A valid JSON or YAML string. |
| `Attachments` | list<[AttachmentsSource](shapes-1.md#attachmentssource)> | no | length 0..20 | A list of key-value pairs that describe attachments to a version of a document. |
| `Name` | string | yes | pattern `^[a-zA-Z0-9_\-.]{3,128}$` | The name of the SSM document that you want to update. |
| `DisplayName` | string | no | length 0..1024; pattern `^[\w\.\-\:\/ ]*$` | The friendly name of the SSM document that you want to update. This value can differ for each version of the document. If you don't specify a value for this parameter in your request, the existing value is applied to the new document version. |
| `VersionName` | string | no | pattern `^[a-zA-Z0-9_\-.]{1,128}$` | An optional field specifying the version of the artifact you are updating with the document. For example, 12.6. This value is unique across all versions of a document, and can't be changed. |
| `DocumentVersion` | string | no | pattern `^([$]LATEST\|[$]DEFAULT\|^[1-9][0-9]*$)$` | The version of the document that you want to update. Currently, Systems Manager supports updating only the latest version of the document. You can specify the version number of the latest version or use the `$LATEST` variable.<br>Note:<br>If you change a document version for a State Manager association, Systems Manager immediately runs the association unless you previously specifed the `apply-only-at-cron-interval` parameter. |
| `DocumentFormat` | [DocumentFormat](shapes-1.md#documentformat) | no |  | Specify the document format for the new document version. The document format can be JSON, YAML, or TEXT. JSON is the default format. |
| `TargetType` | string | no | length 0..200; pattern `^\/[\w\.\-\:\/]*$` | Specify a new target type for the document. |
| `CloudProviders` | list<[CloudProvider](shapes-1.md#cloudprovider)> | no | length 1..10 | The cloud providers that the new document version can run against. Valid values include the following:<br>- `AWS` - The document runs against Amazon Web Services resources.<br>- `Azure` - The document runs against Microsoft Azure resources.<br>- `GCP` - The document runs against Google Cloud resources.<br>If you don't specify a value, the new version uses the cloud providers of the latest version. |

Response (`UpdateDocumentResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DocumentDescription` | [DocumentDescription](shapes-4.md#documentdescription) |  | A description of the document that was updated. |

Errors: [`DocumentVersionLimitExceeded`](shapes-1.md#documentversionlimitexceeded), [`DuplicateDocumentContent`](shapes-1.md#duplicatedocumentcontent), [`DuplicateDocumentVersionName`](shapes-1.md#duplicatedocumentversionname), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidDocument`](shapes-2.md#invaliddocument), [`InvalidDocumentContent`](shapes-2.md#invaliddocumentcontent), [`InvalidDocumentOperation`](shapes-2.md#invaliddocumentoperation), [`InvalidDocumentSchemaVersion`](shapes-2.md#invaliddocumentschemaversion), [`InvalidDocumentVersion`](shapes-2.md#invaliddocumentversion), [`MaxDocumentSizeExceeded`](shapes-2.md#maxdocumentsizeexceeded)

### `UpdateDocumentDefaultVersion`

- Set the default version of a document.<br>Note:<br>If you change a document version for a State Manager association, Systems Manager immediately runs the association unless you previously specifed the `apply-only-at-cron-interval` parameter.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.UpdateDocumentDefaultVersion`
- CLI: `aws ssm update-document-default-version`
- boto3: `update_document_default_version` (client `ssm`)
- IAM actions: `ssm:UpdateDocumentDefaultVersion`

Request (`UpdateDocumentDefaultVersionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^[a-zA-Z0-9_\-.]{3,128}$` | The name of a custom document that you want to set as the default version. |
| `DocumentVersion` | string | yes | pattern `^(^[1-9][0-9]*$)$` | The version of a custom document that you want to set as the default version. |

Response (`UpdateDocumentDefaultVersionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Description` | [DocumentDefaultVersionDescription](shapes-1.md#documentdefaultversiondescription) |  | The description of a custom document that you want to set as the default version. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidDocument`](shapes-2.md#invaliddocument), [`InvalidDocumentSchemaVersion`](shapes-2.md#invaliddocumentschemaversion), [`InvalidDocumentVersion`](shapes-2.md#invaliddocumentversion)

### `UpdateDocumentMetadata`

- Important:<br>Amazon Web Services Systems Manager Change Manager is no longer open to new customers. Existing customers can continue to use the service as normal. For more information, see [Amazon Web Services Systems Manager Change Manager availability change](https://docs.aws.amazon.com/systems-manager/latest/userguide/change-manager-availability-change.html).<br>Updates information related to approval reviews for a specific version of a change template in Change Manager.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.UpdateDocumentMetadata`
- CLI: `aws ssm update-document-metadata`
- boto3: `update_document_metadata` (client `ssm`)
- IAM actions: `ssm:UpdateDocumentMetadata`

Request (`UpdateDocumentMetadataRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^[a-zA-Z0-9_\-.]{3,128}$` | The name of the change template for which a version's metadata is to be updated. |
| `DocumentVersion` | string | no | pattern `^([$]LATEST\|[$]DEFAULT\|^[1-9][0-9]*$)$` | The version of a change template in which to update approval metadata. |
| `DocumentReviews` | [DocumentReviews](shapes-1.md#documentreviews) | yes |  | The change template review details to update. |

Response (`UpdateDocumentMetadataResponse`):

(no members)

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidDocument`](shapes-2.md#invaliddocument), [`InvalidDocumentOperation`](shapes-2.md#invaliddocumentoperation), [`InvalidDocumentVersion`](shapes-2.md#invaliddocumentversion), [`TooManyUpdates`](shapes-4.md#toomanyupdates)

### `UpdateMaintenanceWindow`

- Updates an existing maintenance window. Only specified parameters are modified.<br>Note:<br>The value you specify for `Duration` determines the specific end time for the maintenance window based on the time it begins. No maintenance window tasks are permitted to start after the resulting endtime minus the number of hours you specify for `Cutoff`. For example, if the maintenance window starts at 3 PM, the duration is three hours, and the value you specify for `Cutoff` is one hour, no maintenance window tasks can start after 5 PM.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.UpdateMaintenanceWindow`
- CLI: `aws ssm update-maintenance-window`
- boto3: `update_maintenance_window` (client `ssm`)
- IAM actions: `ssm:UpdateMaintenanceWindow`

Request (`UpdateMaintenanceWindowRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WindowId` | string | yes | length 20..20; pattern `^mw-[0-9a-f]{17}$` | The ID of the maintenance window to update. |
| `Name` | string | no | length 3..128; pattern `^[a-zA-Z0-9_\-.]{3,128}$` | The name of the maintenance window. |
| `Description` | string | no | length 1..128; sensitive | An optional description for the update request. |
| `StartDate` | string | no |  | The date and time, in ISO-8601 Extended format, for when you want the maintenance window to become active. `StartDate` allows you to delay activation of the maintenance window until the specified future date.<br>Note:<br>When using a rate schedule, if you provide a start date that occurs in the past, the current date and time are used as the start date. |
| `EndDate` | string | no |  | The date and time, in ISO-8601 Extended format, for when you want the maintenance window to become inactive. `EndDate` allows you to set a date and time in the future when the maintenance window will no longer run. |
| `Schedule` | string | no | length 1..256 | The schedule of the maintenance window in the form of a cron or rate expression. |
| `ScheduleTimezone` | string | no |  | The time zone that the scheduled maintenance window executions are based on, in Internet Assigned Numbers Authority (IANA) format. For example: "America/Los_Angeles", "UTC", or "Asia/Seoul". For more information, see the [Time Zone Database](https://www.iana.org/time-zones) on the IANA website. |
| `ScheduleOffset` | integer | no | range 1..6 | The number of days to wait after the date and time specified by a cron expression before running the maintenance window.<br>For example, the following cron expression schedules a maintenance window to run the third Tuesday of every month at 11:30 PM.<br>`cron(30 23 ? * TUE#3 *)`<br>If the schedule offset is `2`, the maintenance window won't run until two days later. |
| `Duration` | integer | no | range 1..24 | The duration of the maintenance window in hours. |
| `Cutoff` | integer | no | range 0..23 | The number of hours before the end of the maintenance window that Amazon Web Services Systems Manager stops scheduling new tasks for execution. |
| `AllowUnassociatedTargets` | boolean | no |  | Whether targets must be registered with the maintenance window before tasks can be defined for those targets. |
| `Enabled` | boolean | no |  | Whether the maintenance window is enabled. |
| `Replace` | boolean | no |  | If `True`, then all fields that are required by the CreateMaintenanceWindow operation are also required for this API request. Optional fields that aren't specified are set to null. |

Response (`UpdateMaintenanceWindowResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `WindowId` | string | length 20..20; pattern `^mw-[0-9a-f]{17}$` | The ID of the created maintenance window. |
| `Name` | string | length 3..128; pattern `^[a-zA-Z0-9_\-.]{3,128}$` | The name of the maintenance window. |
| `Description` | string | length 1..128; sensitive | An optional description of the update. |
| `StartDate` | string |  | The date and time, in ISO-8601 Extended format, for when the maintenance window is scheduled to become active. The maintenance window won't run before this specified time. |
| `EndDate` | string |  | The date and time, in ISO-8601 Extended format, for when the maintenance window is scheduled to become inactive. The maintenance window won't run after this specified time. |
| `Schedule` | string | length 1..256 | The schedule of the maintenance window in the form of a cron or rate expression. |
| `ScheduleTimezone` | string |  | The time zone that the scheduled maintenance window executions are based on, in Internet Assigned Numbers Authority (IANA) format. For example: "America/Los_Angeles", "UTC", or "Asia/Seoul". For more information, see the [Time Zone Database](https://www.iana.org/time-zones) on the IANA website. |
| `ScheduleOffset` | integer | range 1..6 | The number of days to wait to run a maintenance window after the scheduled cron expression date and time. |
| `Duration` | integer | range 1..24 | The duration of the maintenance window in hours. |
| `Cutoff` | integer | range 0..23; model default `0` | The number of hours before the end of the maintenance window that Amazon Web Services Systems Manager stops scheduling new tasks for execution. |
| `AllowUnassociatedTargets` | boolean | model default `false` | Whether targets must be registered with the maintenance window before tasks can be defined for those targets. |
| `Enabled` | boolean | model default `false` | Whether the maintenance window is enabled. |

Errors: [`DoesNotExistException`](shapes-1.md#doesnotexistexception), [`InternalServerError`](shapes-1.md#internalservererror)

### `UpdateMaintenanceWindowTarget`

- Modifies the target of an existing maintenance window. You can change the following:<br>- Name<br>- Description<br>- Owner<br>- IDs for an ID target<br>- Tags for a Tag target<br>- From any supported tag type to another. The three supported tag types are ID target, Tag target, and resource group. For more information, see Target.<br>Note:<br>If a parameter is null, then the corresponding field isn't modified.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.UpdateMaintenanceWindowTarget`
- CLI: `aws ssm update-maintenance-window-target`
- boto3: `update_maintenance_window_target` (client `ssm`)
- IAM actions: `ssm:UpdateMaintenanceWindowTarget`

Request (`UpdateMaintenanceWindowTargetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WindowId` | string | yes | length 20..20; pattern `^mw-[0-9a-f]{17}$` | The maintenance window ID with which to modify the target. |
| `WindowTargetId` | string | yes | length 36..36; pattern `^[0-9a-fA-F]{8}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{12}$` | The target ID to modify. |
| `Targets` | list<[Target](shapes-4.md#target)> | no | length 0..5 | The targets to add or replace. |
| `OwnerInformation` | string | no | length 1..128; sensitive | User-provided value that will be included in any Amazon CloudWatch Events events raised while running tasks for these targets in this maintenance window. |
| `Name` | string | no | length 3..128; pattern `^[a-zA-Z0-9_\-.]{3,128}$` | A name for the update. |
| `Description` | string | no | length 1..128; sensitive | An optional description for the update. |
| `Replace` | boolean | no |  | If `True`, then all fields that are required by the RegisterTargetWithMaintenanceWindow operation are also required for this API request. Optional fields that aren't specified are set to null. |

Response (`UpdateMaintenanceWindowTargetResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `WindowId` | string | length 20..20; pattern `^mw-[0-9a-f]{17}$` | The maintenance window ID specified in the update request. |
| `WindowTargetId` | string | length 36..36; pattern `^[0-9a-fA-F]{8}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{12}$` | The target ID specified in the update request. |
| `Targets` | list<[Target](shapes-4.md#target)> | length 0..5 | The updated targets. |
| `OwnerInformation` | string | length 1..128; sensitive | The updated owner. |
| `Name` | string | length 3..128; pattern `^[a-zA-Z0-9_\-.]{3,128}$` | The updated name. |
| `Description` | string | length 1..128; sensitive | The updated description. |

Errors: [`DoesNotExistException`](shapes-1.md#doesnotexistexception), [`InternalServerError`](shapes-1.md#internalservererror)

### `UpdateMaintenanceWindowTask`

- Modifies a task assigned to a maintenance window. You can't change the task type, but you can change the following values:<br>- `TaskARN`. For example, you can change a `RUN_COMMAND` task from `AWS-RunPowerShellScript` to `AWS-RunShellScript`.<br>- `ServiceRoleArn`<br>- `TaskInvocationParameters`<br>- `Priority`<br>- `MaxConcurrency`<br>- `MaxErrors`<br>Note:<br>One or more targets must be specified for maintenance window Run Command-type tasks. Depending on the task, targets are optional for other maintenance window task types (Automation, Lambda, and Step Functions). For more information about running tasks that don't specify targets, see [Registering maintenance window tasks without targets](https://docs.aws.amazon.com/systems-manager/latest/userguide/maintenance-windows-targetless-tasks.html) in the Amazon Web Services Systems Manager User Guide.<br>If the value for a parameter in `UpdateMaintenanceWindowTask` is null, then the corresponding field isn't modified. If you set `Replace` to true, then all fields required by the RegisterTaskWithMaintenanceWindow operation are required for this request. Optional fields that aren't specified are set to null.<br>Important:<br>When you update a maintenance window task that has options specified in `TaskInvocationParameters`, you must provide again all the `TaskInvocationParameters` values that you want to retain. The values you don't specify again are removed. For example, suppose that when you registered a Run Command task, you specified `TaskInvocationParameters` values for `Comment`, `NotificationConfig`, and `OutputS3BucketName`. If you update the maintenance window task and specify only a different `OutputS3BucketName` value, the values for `Comment` and `NotificationConfig` are removed.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.UpdateMaintenanceWindowTask`
- CLI: `aws ssm update-maintenance-window-task`
- boto3: `update_maintenance_window_task` (client `ssm`)
- IAM actions: `ssm:UpdateMaintenanceWindowTask`, `iam:PassRole`

Request (`UpdateMaintenanceWindowTaskRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WindowId` | string | yes | length 20..20; pattern `^mw-[0-9a-f]{17}$` | The maintenance window ID that contains the task to modify. |
| `WindowTaskId` | string | yes | length 36..36; pattern `^[0-9a-fA-F]{8}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{12}$` | The task ID to modify. |
| `Targets` | list<[Target](shapes-4.md#target)> | no | length 0..5 | The targets (either managed nodes or tags) to modify. Managed nodes are specified using the format `Key=instanceids,Values=instanceID_1,instanceID_2`. Tags are specified using the format `Key=tag_name,Values=tag_value`.<br>Note:<br>One or more targets must be specified for maintenance window Run Command-type tasks. Depending on the task, targets are optional for other maintenance window task types (Automation, Lambda, and Step Functions). For more information about running tasks that don't specify targets, see [Registering maintenance window tasks without targets](https://docs.aws.amazon.com/systems-manager/latest/userguide/maintenance-windows-targetless-tasks.html) in the Amazon Web Services Systems Manager User Guide. |
| `TaskArn` | string | no | length 1..1600 | The task ARN to modify. |
| `ServiceRoleArn` | string | no |  | The Amazon Resource Name (ARN) of the IAM service role for Amazon Web Services Systems Manager to assume when running a maintenance window task. If you do not specify a service role ARN, Systems Manager uses a service-linked role in your account. If no appropriate service-linked role for Systems Manager exists in your account, it is created when you run `RegisterTaskWithMaintenanceWindow`.<br>However, for an improved security posture, we strongly recommend creating a custom policy and custom service role for running your maintenance window tasks. The policy can be crafted to provide only the permissions needed for your particular maintenance window tasks. For more information, see [Setting up Maintenance Windows](https://docs.aws.amazon.com/systems-manager/latest/userguide/sysman-maintenance-permissions.html) in the in the Amazon Web Services Systems Manager User Guide. |
| `TaskParameters` | map<string, [MaintenanceWindowTaskParameterValueExpression](shapes-2.md#maintenancewindowtaskparametervalueexpression)> | no | sensitive | The parameters to modify.<br>Note:<br>`TaskParameters` has been deprecated. To specify parameters to pass to a task when it runs, instead use the `Parameters` option in the `TaskInvocationParameters` structure. For information about how Systems Manager handles these options for the supported maintenance window task types, see MaintenanceWindowTaskInvocationParameters.<br>The map has the following format:<br>Key: string, between 1 and 255 characters<br>Value: an array of strings, each string is between 1 and 255 characters |
| `TaskInvocationParameters` | [MaintenanceWindowTaskInvocationParameters](shapes-2.md#maintenancewindowtaskinvocationparameters) | no |  | The parameters that the task should use during execution. Populate only the fields that match the task type. All other fields should be empty.<br>Important:<br>When you update a maintenance window task that has options specified in `TaskInvocationParameters`, you must provide again all the `TaskInvocationParameters` values that you want to retain. The values you don't specify again are removed. For example, suppose that when you registered a Run Command task, you specified `TaskInvocationParameters` values for `Comment`, `NotificationConfig`, and `OutputS3BucketName`. If you update the maintenance window task and specify only a different `OutputS3BucketName` value, the values for `Comment` and `NotificationConfig` are removed. |
| `Priority` | integer | no | range 0.. | The new task priority to specify. The lower the number, the higher the priority. Tasks that have the same priority are scheduled in parallel. |
| `MaxConcurrency` | string | no | length 1..7; pattern `^([1-9][0-9]*\|[1-9][0-9]%\|[1-9]%\|100%)$` | The new `MaxConcurrency` value you want to specify. `MaxConcurrency` is the number of targets that are allowed to run this task, in parallel.<br>Note:<br>Although this element is listed as "Required: No", a value can be omitted only when you are registering or updating a [targetless task](https://docs.aws.amazon.com/systems-manager/latest/userguide/maintenance-windows-targetless-tasks.html) You must provide a value in all other cases.<br>For maintenance window tasks without a target specified, you can't supply a value for this option. Instead, the system inserts a placeholder value of `1`. This value doesn't affect the running of your task. |
| `MaxErrors` | string | no | length 1..7; pattern `^([1-9][0-9]*\|[0]\|[1-9][0-9]%\|[0-9]%\|100%)$` | The new `MaxErrors` value to specify. `MaxErrors` is the maximum number of errors that are allowed before the task stops being scheduled.<br>Note:<br>Although this element is listed as "Required: No", a value can be omitted only when you are registering or updating a [targetless task](https://docs.aws.amazon.com/systems-manager/latest/userguide/maintenance-windows-targetless-tasks.html) You must provide a value in all other cases.<br>For maintenance window tasks without a target specified, you can't supply a value for this option. Instead, the system inserts a placeholder value of `1`. This value doesn't affect the running of your task. |
| `LoggingInfo` | [LoggingInfo](shapes-2.md#logginginfo) | no |  | The new logging location in Amazon S3 to specify.<br>Note:<br>`LoggingInfo` has been deprecated. To specify an Amazon Simple Storage Service (Amazon S3) bucket to contain logs, instead use the `OutputS3BucketName` and `OutputS3KeyPrefix` options in the `TaskInvocationParameters` structure. For information about how Amazon Web Services Systems Manager handles these options for the supported maintenance window task types, see MaintenanceWindowTaskInvocationParameters. |
| `Name` | string | no | length 3..128; pattern `^[a-zA-Z0-9_\-.]{3,128}$` | The new task name to specify. |
| `Description` | string | no | length 1..128; sensitive | The new task description to specify. |
| `Replace` | boolean | no |  | If True, then all fields that are required by the RegisterTaskWithMaintenanceWindow operation are also required for this API request. Optional fields that aren't specified are set to null. |
| `CutoffBehavior` | [MaintenanceWindowTaskCutoffBehavior](shapes-2.md#maintenancewindowtaskcutoffbehavior) | no |  | Indicates whether tasks should continue to run after the cutoff time specified in the maintenance windows is reached.<br>- `CONTINUE_TASK`: When the cutoff time is reached, any tasks that are running continue. The default value.<br>- `CANCEL_TASK`:<br>- For Automation, Lambda, Step Functions tasks: When the cutoff time is reached, any task invocations that are already running continue, but no new task invocations are started.<br>- For Run Command tasks: When the cutoff time is reached, the system sends a CancelCommand operation that attempts to cancel the command associated with the task. However, there is no guarantee that the command will be terminated and the underlying process stopped.<br>The status for tasks that are not completed is `TIMED_OUT`. |
| `AlarmConfiguration` | [AlarmConfiguration](shapes-1.md#alarmconfiguration) | no |  | The CloudWatch alarm you want to apply to your maintenance window task. |

Response (`UpdateMaintenanceWindowTaskResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `WindowId` | string | length 20..20; pattern `^mw-[0-9a-f]{17}$` | The ID of the maintenance window that was updated. |
| `WindowTaskId` | string | length 36..36; pattern `^[0-9a-fA-F]{8}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{4}\-[0-9a-fA-F]{12}$` | The task ID of the maintenance window that was updated. |
| `Targets` | list<[Target](shapes-4.md#target)> | length 0..5 | The updated target values. |
| `TaskArn` | string | length 1..1600 | The updated task ARN value. |
| `ServiceRoleArn` | string |  | The Amazon Resource Name (ARN) of the IAM service role for Amazon Web Services Systems Manager to assume when running a maintenance window task. If you do not specify a service role ARN, Systems Manager uses a service-linked role in your account. If no appropriate service-linked role for Systems Manager exists in your account, it is created when you run `RegisterTaskWithMaintenanceWindow`.<br>However, for an improved security posture, we strongly recommend creating a custom policy and custom service role for running your maintenance window tasks. The policy can be crafted to provide only the permissions needed for your particular maintenance window tasks. For more information, see [Setting up Maintenance Windows](https://docs.aws.amazon.com/systems-manager/latest/userguide/sysman-maintenance-permissions.html) in the in the Amazon Web Services Systems Manager User Guide. |
| `TaskParameters` | map<string, [MaintenanceWindowTaskParameterValueExpression](shapes-2.md#maintenancewindowtaskparametervalueexpression)> | sensitive | The updated parameter values.<br>Note:<br>`TaskParameters` has been deprecated. To specify parameters to pass to a task when it runs, instead use the `Parameters` option in the `TaskInvocationParameters` structure. For information about how Systems Manager handles these options for the supported maintenance window task types, see MaintenanceWindowTaskInvocationParameters. |
| `TaskInvocationParameters` | [MaintenanceWindowTaskInvocationParameters](shapes-2.md#maintenancewindowtaskinvocationparameters) |  | The updated parameter values. |
| `Priority` | integer | range 0..; model default `0` | The updated priority value. |
| `MaxConcurrency` | string | length 1..7; pattern `^([1-9][0-9]*\|[1-9][0-9]%\|[1-9]%\|100%)$` | The updated `MaxConcurrency` value. |
| `MaxErrors` | string | length 1..7; pattern `^([1-9][0-9]*\|[0]\|[1-9][0-9]%\|[0-9]%\|100%)$` | The updated `MaxErrors` value. |
| `LoggingInfo` | [LoggingInfo](shapes-2.md#logginginfo) |  | The updated logging information in Amazon S3.<br>Note:<br>`LoggingInfo` has been deprecated. To specify an Amazon Simple Storage Service (Amazon S3) bucket to contain logs, instead use the `OutputS3BucketName` and `OutputS3KeyPrefix` options in the `TaskInvocationParameters` structure. For information about how Amazon Web Services Systems Manager handles these options for the supported maintenance window task types, see MaintenanceWindowTaskInvocationParameters. |
| `Name` | string | length 3..128; pattern `^[a-zA-Z0-9_\-.]{3,128}$` | The updated task name. |
| `Description` | string | length 1..128; sensitive | The updated task description. |
| `CutoffBehavior` | [MaintenanceWindowTaskCutoffBehavior](shapes-2.md#maintenancewindowtaskcutoffbehavior) |  | The specification for whether tasks should continue to run after the cutoff time specified in the maintenance windows is reached. |
| `AlarmConfiguration` | [AlarmConfiguration](shapes-1.md#alarmconfiguration) |  | The details for the CloudWatch alarm you applied to your maintenance window task. |

Errors: [`DoesNotExistException`](shapes-1.md#doesnotexistexception), [`InternalServerError`](shapes-1.md#internalservererror)

### `UpdateManagedInstanceRole`

- Changes the Identity and Access Management (IAM) role that is assigned to the on-premises server, edge device, or virtual machines (VM). IAM roles are first assigned to these hybrid nodes during the activation process. For more information, see CreateActivation.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.UpdateManagedInstanceRole`
- CLI: `aws ssm update-managed-instance-role`
- boto3: `update_managed_instance_role` (client `ssm`)
- IAM actions: `ssm:UpdateManagedInstanceRole`, `iam:PassRole`

Request (`UpdateManagedInstanceRoleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceId` | string | yes | length 20..124; pattern `^(^mi-[0-9a-f]{17}$)\|(^eks_c:[0-9A-Za-z][A-Za-z0-9\-_]{0,99}_\w{17}$)$` | The ID of the managed node where you want to update the role. |
| `IamRole` | string | yes | length 0..64 | The name of the Identity and Access Management (IAM) role that you want to assign to the managed node. This IAM role must provide AssumeRole permissions for the Amazon Web Services Systems Manager service principal `ssm.amazonaws.com`. For more information, see [Create the IAM service role required for Systems Manager in hybrid and multicloud environments](https://docs.aws.amazon.com/systems-manager/latest/userguide/hybrid-multicloud-service-role.html) in the Amazon Web Services Systems Manager User Guide.<br>Note:<br>You can't specify an IAM service-linked role for this parameter. You must create a unique role. |

Response (`UpdateManagedInstanceRoleResult`):

(no members)

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidInstanceId`](shapes-2.md#invalidinstanceid)

### `UpdateOpsItem`

- Edit or change an OpsItem. You must have permission in Identity and Access Management (IAM) to update an OpsItem. For more information, see [Set up OpsCenter](https://docs.aws.amazon.com/systems-manager/latest/userguide/OpsCenter-setup.html) in the Amazon Web Services Systems Manager User Guide.<br>Operations engineers and IT professionals use Amazon Web Services Systems Manager OpsCenter to view, investigate, and remediate operational issues impacting the performance and health of their Amazon Web Services resources. For more information, see [Amazon Web Services Systems Manager OpsCenter](https://docs.aws.amazon.com/systems-manager/latest/userguide/OpsCenter.html) in the Amazon Web Services Systems Manager User Guide.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.UpdateOpsItem`
- CLI: `aws ssm update-ops-item`
- boto3: `update_ops_item` (client `ssm`)
- IAM actions: `ssm:UpdateOpsItem`

Request (`UpdateOpsItemRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | no | length 1..2048; pattern `^[\s\S]*\S[\s\S]*$` | User-defined text that contains information about the OpsItem, in Markdown format. |
| `OperationalData` | map<string, [OpsItemDataValue](shapes-2.md#opsitemdatavalue)> | no |  | Add new keys or edit existing key-value pairs of the OperationalData map in the OpsItem object.<br>Operational data is custom data that provides useful reference details about the OpsItem. For example, you can specify log files, error strings, license keys, troubleshooting tips, or other relevant data. You enter operational data as key-value pairs. The key has a maximum length of 128 characters. The value has a maximum size of 20 KB.<br>Important:<br>Operational data keys can't begin with the following: `amazon`, `aws`, `amzn`, `ssm`, `/amazon`, `/aws`, `/amzn`, `/ssm`.<br>You can choose to make the data searchable by other users in the account or you can restrict search access. Searchable data means that all users with access to the OpsItem Overview page (as provided by the DescribeOpsItems API operation) can view and search on the specified data. Operational data that isn't searchable is only viewable by users who have access to the OpsItem (as provided by the GetOpsItem API operation).<br>Use the `/aws/resources` key in OperationalData to specify a related resource in the request. Use the `/aws/automations` key in OperationalData to associate an Automation runbook with the OpsItem. To view Amazon Web Services CLI example commands that use these keys, see [Creating OpsItems manually](https://docs.aws.amazon.com/systems-manager/latest/userguide/OpsCenter-manually-create-OpsItems.html) in the Amazon Web Services Systems Manager User Guide. |
| `OperationalDataToDelete` | list<string> | no |  | Keys that you want to remove from the OperationalData map. |
| `Notifications` | list<[OpsItemNotification](shapes-2.md#opsitemnotification)> | no |  | The Amazon Resource Name (ARN) of an SNS topic where notifications are sent when this OpsItem is edited or changed. |
| `Priority` | integer | no | range 1..5 | The importance of this OpsItem in relation to other OpsItems in the system. |
| `RelatedOpsItems` | list<[RelatedOpsItem](shapes-3.md#relatedopsitem)> | no |  | One or more OpsItems that share something in common with the current OpsItems. For example, related OpsItems can include OpsItems with similar error messages, impacted resources, or statuses for the impacted resource. |
| `Status` | [OpsItemStatus](shapes-2.md#opsitemstatus) | no |  | The OpsItem status. For more information, see [Editing OpsItem details](https://docs.aws.amazon.com/systems-manager/latest/userguide/OpsCenter-working-with-OpsItems-editing-details.html) in the Amazon Web Services Systems Manager User Guide. |
| `OpsItemId` | string | yes | pattern `^(oi)-[0-9a-f]{12}$` | The ID of the OpsItem. |
| `Title` | string | no | length 1..1024; pattern `^(?!\s*$).+$` | A short heading that describes the nature of the OpsItem and the impacted resource. |
| `Category` | string | no | length 1..64; pattern `^(?!\s*$).+$` | Specify a new category for an OpsItem. |
| `Severity` | string | no | length 1..64; pattern `^(?!\s*$).+$` | Specify a new severity for an OpsItem. |
| `ActualStartTime` | timestamp | no |  | The time a runbook workflow started. Currently reported only for the OpsItem type `/aws/changerequest`. |
| `ActualEndTime` | timestamp | no |  | The time a runbook workflow ended. Currently reported only for the OpsItem type `/aws/changerequest`. |
| `PlannedStartTime` | timestamp | no |  | The time specified in a change request for a runbook workflow to start. Currently supported only for the OpsItem type `/aws/changerequest`. |
| `PlannedEndTime` | timestamp | no |  | The time specified in a change request for a runbook workflow to end. Currently supported only for the OpsItem type `/aws/changerequest`. |
| `OpsItemArn` | string | no | length 20..2048; pattern `^arn:(aws[a-zA-Z-]*)?:ssm:[a-z0-9-\.]{0,63}:[0-9]{12}:opsitem` | The OpsItem Amazon Resource Name (ARN). |

Response (`UpdateOpsItemResponse`):

(no members)

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`OpsItemAccessDeniedException`](shapes-2.md#opsitemaccessdeniedexception), [`OpsItemAlreadyExistsException`](shapes-2.md#opsitemalreadyexistsexception), [`OpsItemConflictException`](shapes-2.md#opsitemconflictexception), [`OpsItemInvalidParameterException`](shapes-2.md#opsiteminvalidparameterexception), [`OpsItemLimitExceededException`](shapes-2.md#opsitemlimitexceededexception), [`OpsItemNotFoundException`](shapes-2.md#opsitemnotfoundexception)

### `UpdateOpsMetadata`

- Amazon Web Services Systems Manager calls this API operation when you edit OpsMetadata in Application Manager.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.UpdateOpsMetadata`
- CLI: `aws ssm update-ops-metadata`
- boto3: `update_ops_metadata` (client `ssm`)
- IAM actions: `ssm:UpdateOpsMetadata`

Request (`UpdateOpsMetadataRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OpsMetadataArn` | string | yes | length 1..1011; pattern `^arn:(aws[a-zA-Z-]*)?:ssm:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:opsmetadata\/([a-zA-Z0-9-_\.\/]*)$` | The Amazon Resource Name (ARN) of the OpsMetadata Object to update. |
| `MetadataToUpdate` | map<string, [MetadataValue](shapes-2.md#metadatavalue)> | no | length 1..5 | Metadata to add to an OpsMetadata object. |
| `KeysToDelete` | list<string> | no | length 1..10 | The metadata keys to delete from the OpsMetadata object. |

Response (`UpdateOpsMetadataResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OpsMetadataArn` | string | length 1..1011; pattern `^arn:(aws[a-zA-Z-]*)?:ssm:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:opsmetadata\/([a-zA-Z0-9-_\.\/]*)$` | The Amazon Resource Name (ARN) of the OpsMetadata Object that was updated. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`OpsMetadataInvalidArgumentException`](shapes-2.md#opsmetadatainvalidargumentexception), [`OpsMetadataKeyLimitExceededException`](shapes-2.md#opsmetadatakeylimitexceededexception), [`OpsMetadataNotFoundException`](shapes-3.md#opsmetadatanotfoundexception), [`OpsMetadataTooManyUpdatesException`](shapes-3.md#opsmetadatatoomanyupdatesexception)

### `UpdatePatchBaseline`

- Modifies an existing patch baseline. Fields not specified in the request are left unchanged.<br>Note:<br>For information about valid key-value pairs in `PatchFilters` for each supported operating system type, see PatchFilter.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.UpdatePatchBaseline`
- CLI: `aws ssm update-patch-baseline`
- boto3: `update_patch_baseline` (client `ssm`)
- IAM actions: `ssm:UpdatePatchBaseline`

Request (`UpdatePatchBaselineRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BaselineId` | string | yes | length 20..128; pattern `^[a-zA-Z0-9_\-:/]{20,128}$` | The ID of the patch baseline to update. |
| `Name` | string | no | length 3..128; pattern `^[a-zA-Z0-9_\-.]{3,128}$` | The name of the patch baseline. |
| `GlobalFilters` | [PatchFilterGroup](shapes-3.md#patchfiltergroup) | no |  | A set of global filters used to include patches in the baseline.<br>Important:<br>The `GlobalFilters` parameter can be configured only by using the CLI or an Amazon Web Services SDK. It can't be configured from the Patch Manager console, and its value isn't displayed in the console. |
| `ApprovalRules` | [PatchRuleGroup](shapes-3.md#patchrulegroup) | no |  | A set of rules used to include patches in the baseline. |
| `ApprovedPatches` | list<string> | no | length 0..50 | A list of explicitly approved patches for the baseline.<br>For information about accepted formats for lists of approved patches and rejected patches, see [Package name formats for approved and rejected patch lists](https://docs.aws.amazon.com/systems-manager/latest/userguide/patch-manager-approved-rejected-package-name-formats.html) in the Amazon Web Services Systems Manager User Guide. |
| `ApprovedPatchesComplianceLevel` | [PatchComplianceLevel](shapes-3.md#patchcompliancelevel) | no |  | Assigns a new compliance severity level to an existing patch baseline. |
| `ApprovedPatchesEnableNonSecurity` | boolean | no |  | Indicates whether the list of approved patches includes non-security updates that should be applied to the managed nodes. The default value is `false`. Applies to Linux managed nodes only. |
| `RejectedPatches` | list<string> | no | length 0..50 | A list of explicitly rejected patches for the baseline.<br>For information about accepted formats for lists of approved patches and rejected patches, see [Package name formats for approved and rejected patch lists](https://docs.aws.amazon.com/systems-manager/latest/userguide/patch-manager-approved-rejected-package-name-formats.html) in the Amazon Web Services Systems Manager User Guide. |
| `RejectedPatchesAction` | [PatchAction](shapes-3.md#patchaction) | no |  | The action for Patch Manager to take on patches included in the `RejectedPackages` list.<br>ALLOW_AS_DEPENDENCY<br>Linux and macOS: A package in the rejected patches list is installed only if it is a dependency of another package. It is considered compliant with the patch baseline, and its status is reported as `INSTALLED_OTHER`. This is the default action if no option is specified.<br>Windows Server: Windows Server doesn't support the concept of package dependencies. If a package in the rejected patches list and already installed on the node, its status is reported as `INSTALLED_OTHER`. Any package not already installed on the node is skipped. This is the default action if no option is specified.<br>BLOCK<br>All OSs: Packages in the rejected patches list, and packages that include them as dependencies, aren't installed by Patch Manager under any circumstances.<br>State value assignment for patch compliance:<br>- If a package was installed before it was added to the rejected patches list, or is installed outside of Patch Manager afterward, it's considered noncompliant with the patch baseline and its status is reported as `INSTALLED_REJECTED`.<br>- If an update attempts to install a dependency package that is now rejected by the baseline, when previous versions of the package were not rejected, the package being updated is reported as `MISSING` for `SCAN` operations and as `FAILED` for `INSTALL` operations. |
| `Description` | string | no | length 1..1024 | A description of the patch baseline. |
| `Sources` | list<[PatchSource](shapes-3.md#patchsource)> | no | length 0..20 | Information about the patches to use to update the managed nodes, including target operating systems and source repositories. Applies to Linux managed nodes only. |
| `AvailableSecurityUpdatesComplianceStatus` | [PatchComplianceStatus](shapes-3.md#patchcompliancestatus) | no |  | Indicates the status to be assigned to security patches that are available but not approved because they don't meet the installation criteria specified in the patch baseline.<br>Example scenario: Security patches that you might want installed can be skipped if you have specified a long period to wait after a patch is released before installation. If an update to the patch is released during your specified waiting period, the waiting period for installing the patch starts over. If the waiting period is too long, multiple versions of the patch could be released but never installed.<br>Supported for Windows Server managed nodes only. |
| `Replace` | boolean | no |  | If True, then all fields that are required by the CreatePatchBaseline operation are also required for this API request. Optional fields that aren't specified are set to null. |

Response (`UpdatePatchBaselineResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `BaselineId` | string | length 20..128; pattern `^[a-zA-Z0-9_\-:/]{20,128}$` | The ID of the deleted patch baseline. |
| `Name` | string | length 3..128; pattern `^[a-zA-Z0-9_\-.]{3,128}$` | The name of the patch baseline. |
| `OperatingSystem` | [OperatingSystem](shapes-2.md#operatingsystem) |  | The operating system rule used by the updated patch baseline. |
| `GlobalFilters` | [PatchFilterGroup](shapes-3.md#patchfiltergroup) |  | A set of global filters used to exclude patches from the baseline. |
| `ApprovalRules` | [PatchRuleGroup](shapes-3.md#patchrulegroup) |  | A set of rules used to include patches in the baseline. |
| `ApprovedPatches` | list<string> | length 0..50 | A list of explicitly approved patches for the baseline. |
| `ApprovedPatchesComplianceLevel` | [PatchComplianceLevel](shapes-3.md#patchcompliancelevel) |  | The compliance severity level assigned to the patch baseline after the update completed. |
| `ApprovedPatchesEnableNonSecurity` | boolean |  | Indicates whether the list of approved patches includes non-security updates that should be applied to the managed nodes. The default value is `false`. Applies to Linux managed nodes only. |
| `RejectedPatches` | list<string> | length 0..50 | A list of explicitly rejected patches for the baseline. |
| `RejectedPatchesAction` | [PatchAction](shapes-3.md#patchaction) |  | The action specified to take on patches included in the `RejectedPatches` list. A patch can be allowed only if it is a dependency of another package, or blocked entirely along with packages that include it as a dependency. |
| `CreatedDate` | timestamp |  | The date when the patch baseline was created. |
| `ModifiedDate` | timestamp |  | The date when the patch baseline was last modified. |
| `Description` | string | length 1..1024 | A description of the patch baseline. |
| `Sources` | list<[PatchSource](shapes-3.md#patchsource)> | length 0..20 | Information about the patches to use to update the managed nodes, including target operating systems and source repositories. Applies to Linux managed nodes only. |
| `AvailableSecurityUpdatesComplianceStatus` | [PatchComplianceStatus](shapes-3.md#patchcompliancestatus) |  | Indicates the compliance status of managed nodes for which security-related patches are available but were not approved. This preference is specified when the `CreatePatchBaseline` or `UpdatePatchBaseline` commands are run.<br>Applies to Windows Server managed nodes only. |

Errors: [`DoesNotExistException`](shapes-1.md#doesnotexistexception), [`InternalServerError`](shapes-1.md#internalservererror)

### `UpdateResourceDataSync`

- Update a resource data sync. After you create a resource data sync for a Region, you can't change the account options for that sync. For example, if you create a sync in the us-east-2 (Ohio) Region and you choose the `Include only the current account` option, you can't edit that sync later and choose the `Include all accounts from my Organizations configuration` option. Instead, you must delete the first resource data sync, and create a new one.<br>Note:<br>This API operation only supports a resource data sync that was created with a SyncFromSource `SyncType`.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.UpdateResourceDataSync`
- CLI: `aws ssm update-resource-data-sync`
- boto3: `update_resource_data_sync` (client `ssm`)
- IAM actions: `ssm:UpdateResourceDataSync`

Request (`UpdateResourceDataSyncRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SyncName` | string | yes | length 1..64 | The name of the resource data sync you want to update. |
| `SyncType` | string | yes | length 1..64 | The type of resource data sync. The supported `SyncType` is SyncFromSource. |
| `SyncSource` | [ResourceDataSyncSource](shapes-3.md#resourcedatasyncsource) | yes |  | Specify information about the data sources to synchronize. |

Response (`UpdateResourceDataSyncResult`):

(no members)

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`ResourceDataSyncConflictException`](shapes-3.md#resourcedatasyncconflictexception), [`ResourceDataSyncInvalidConfigurationException`](shapes-3.md#resourcedatasyncinvalidconfigurationexception), [`ResourceDataSyncNotFoundException`](shapes-3.md#resourcedatasyncnotfoundexception)

### `UpdateServiceSetting`

- `ServiceSetting` is an account-level setting for an Amazon Web Services service. This setting defines how a user interacts with or uses a service or a feature of a service. For example, if an Amazon Web Services service charges money to the account based on feature or service usage, then the Amazon Web Services service team might create a default setting of "false". This means the user can't use this feature unless they change the setting to "true" and intentionally opt in for a paid feature.<br>Services map a `SettingId` object to a setting value. Amazon Web Services services teams define the default value for a `SettingId`. You can't create a new `SettingId`, but you can overwrite the default value if you have the `ssm:UpdateServiceSetting` permission for the setting. Use the GetServiceSetting API operation to view the current value. Or, use the ResetServiceSetting to change the value back to the original value defined by the Amazon Web Services service team.<br>Update the service setting for the account.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.UpdateServiceSetting`
- CLI: `aws ssm update-service-setting`
- boto3: `update_service_setting` (client `ssm`)
- IAM actions: `ssm:UpdateServiceSetting`, `iam:PassRole`

Request (`UpdateServiceSettingRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SettingId` | string | yes | length 1..1000 | The Amazon Resource Name (ARN) of the service setting to update. For example, `arn:aws:ssm:us-east-1:111122223333:servicesetting/ssm/parameter-store/high-throughput-enabled`. The setting ID can be one of the following.<br>- `/ssm/appmanager/appmanager-enabled`<br>- `/ssm/automation/customer-script-log-destination`<br>- `/ssm/automation/customer-script-log-group-name`<br>- /ssm/automation/enable-adaptive-concurrency<br>- `/ssm/documents/console/public-sharing-permission`<br>- `/ssm/managed-instance/activation-tier`<br>- `/ssm/managed-instance/default-ec2-instance-management-role`<br>- `/ssm/opsinsights/opscenter`<br>- `/ssm/parameter-store/default-parameter-tier`<br>- `/ssm/parameter-store/high-throughput-enabled`<br>Note:<br>Permissions to update the `/ssm/managed-instance/default-ec2-instance-management-role` setting should only be provided to administrators. Implement least privilege access when allowing individuals to configure or modify the Default Host Management Configuration. |
| `SettingValue` | string | yes | length 1..4096 | The new value to specify for the service setting. The following list specifies the available values for each setting.<br>- For `/ssm/appmanager/appmanager-enabled`, enter `True` or `False`.<br>- For `/ssm/automation/customer-script-log-destination`, enter `CloudWatch`.<br>- For `/ssm/automation/customer-script-log-group-name`, enter the name of an Amazon CloudWatch Logs log group.<br>- For `/ssm/documents/console/public-sharing-permission`, enter `Enable` or `Disable`.<br>- For `/ssm/managed-instance/activation-tier`, enter `standard` or `advanced`.<br>- For `/ssm/managed-instance/default-ec2-instance-management-role`, enter the name of an IAM role.<br>- For `/ssm/opsinsights/opscenter`, enter `Enabled` or `Disabled`.<br>- For `/ssm/parameter-store/default-parameter-tier`, enter `Standard`, `Advanced`, or `Intelligent-Tiering`<br>- For `/ssm/parameter-store/high-throughput-enabled`, enter `true` or `false`. |

Response (`UpdateServiceSettingResult`):

(no members)

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`ServiceSettingNotFound`](shapes-3.md#servicesettingnotfound), [`TooManyUpdates`](shapes-4.md#toomanyupdates)

### `ValidateCloudConnector`

- Validates the configuration and connectivity of a cloud connector.
- HTTP: `POST /` with `X-Amz-Target: AmazonSSM.ValidateCloudConnector`
- CLI: `aws ssm validate-cloud-connector`
- boto3: `validate_cloud_connector` (client `ssm`)
- IAM actions: `ssm:ValidateCloudConnector`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ValidationFindings`, pageSize `MaxResults`
- Read-only

Request (`ValidateCloudConnectorRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CloudConnectorId` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the cloud connector to validate. |
| `MaxResults` | integer | no | range 0..75 | The maximum number of validation findings to return. |
| `NextToken` | string | no |  | The token for the next set of items to return. (You received this token from a previous call.) |

Response (`ValidateCloudConnectorResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ValidationFindings` | list<[ValidationFinding](shapes-4.md#validationfinding)> |  | A list of validation findings for the cloud connector. |
| `NextToken` | string |  | The token to use when requesting the next set of items. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ssm/service/2014-11-06/ssm-2014-11-06.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: input members of the operation `RegisterTaskWithMaintenanceWindow`: the model description of `TaskParameters` says "TaskParameters has been deprecated. To specify parameters to pass to a task when it runs, instead use the Parameters option in the TaskInvocationParameters structure. For information about how Systems Manager handles these options for the supported maintenance window task types, see MaintenanceWindowTaskInvocationParameters."; the model description of `LoggingInfo` says "LoggingInfo has been deprecated. To specify an Amazon Simple Storage Service (Amazon S3) bucket to contain logs, instead use the OutputS3BucketName and OutputS3KeyPrefix options in the TaskInvocationParameters structure. For information about how Amazon Web Services Systems Manager handles these options for the supported maintenance window task types, see MaintenanceWindowTaskInvocationParameters.".
- Deprecated: input members of the operation `SendCommand`: the model description of `OutputS3Region` says "(Deprecated) You can no longer specify this parameter. The system ignores it. Instead, Systems Manager automatically determines the Amazon Web Services Region of the S3 bucket.".
- Mentions deprecation: input members of the operation `SendCommand`: the model description of `DocumentHash` says "Sha1 hashes have been deprecated."; the model description of `DocumentHashType` says "Sha1 hashes have been deprecated." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Deprecated: input members of the operation `UpdateMaintenanceWindowTask`: the model description of `TaskParameters` says "TaskParameters has been deprecated. To specify parameters to pass to a task when it runs, instead use the Parameters option in the TaskInvocationParameters structure. For information about how Systems Manager handles these options for the supported maintenance window task types, see MaintenanceWindowTaskInvocationParameters."; the model description of `LoggingInfo` says "LoggingInfo has been deprecated. To specify an Amazon Simple Storage Service (Amazon S3) bucket to contain logs, instead use the OutputS3BucketName and OutputS3KeyPrefix options in the TaskInvocationParameters structure. For information about how Amazon Web Services Systems Manager handles these options for the supported maintenance window task types, see MaintenanceWindowTaskInvocationParameters.".
- Deprecated: output members of the operation `UpdateMaintenanceWindowTask`: the model description of `TaskParameters` says "TaskParameters has been deprecated. To specify parameters to pass to a task when it runs, instead use the Parameters option in the TaskInvocationParameters structure. For information about how Systems Manager handles these options for the supported maintenance window task types, see MaintenanceWindowTaskInvocationParameters."; the model description of `LoggingInfo` says "LoggingInfo has been deprecated. To specify an Amazon Simple Storage Service (Amazon S3) bucket to contain logs, instead use the OutputS3BucketName and OutputS3KeyPrefix options in the TaskInvocationParameters structure. For information about how Amazon Web Services Systems Manager handles these options for the supported maintenance window task types, see MaintenanceWindowTaskInvocationParameters.".
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ssm.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation. "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/ssm/2014-11-06/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/ssm/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
