---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/s3-control/service/2018-08-20/s3-control-2018-08-20.json
---

# AWS S3 Control operations (s3-control) (part 2/2)

## Signature / Usage

Operations of `s3-control` (sdkId `S3 Control`, protocol `restXml`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `ListAccessPointsForObjectLambda`, built from the `smithy.api#http` trait; no values or body.

```http
GET /v20180820/accesspointforobjectlambda HTTP/1.1
```

## Options / Props

### `ListAccessPointsForObjectLambda`

- Note:<br>This operation is not supported by directory buckets.<br>Returns some or all (up to 1,000) access points associated with the Object Lambda Access Point per call. If there are more access points than what can be returned in one call, the response will include a continuation token that you can use to list the additional access points.<br>The following actions are related to `ListAccessPointsForObjectLambda`:<br>- [CreateAccessPointForObjectLambda](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_CreateAccessPointForObjectLambda.html)<br>- [DeleteAccessPointForObjectLambda](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_DeleteAccessPointForObjectLambda.html)<br>- [GetAccessPointForObjectLambda](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetAccessPointForObjectLambda.html)
- HTTP: `GET /v20180820/accesspointforobjectlambda` (success 200)
- CLI: `aws s3control list-access-points-for-object-lambda`
- boto3: `list_access_points_for_object_lambda` (client `s3control`)
- IAM actions: `s3:ListAccessPointsForObjectLambda`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ObjectLambdaAccessPointList`, pageSize `MaxResults`

Request (`ListAccessPointsForObjectLambdaRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The account ID for the account that owns the specified Object Lambda Access Point. |
| `NextToken` | string | query `nextToken` | no | length 1..1024 | If the list has more access points than can be returned in one call to this API, this field contains a continuation token that you can provide in subsequent calls to this API to retrieve additional access points. |
| `MaxResults` | integer | query `maxResults` | no | range 0..1000; model default `0` | The maximum number of access points that you want to include in the list. The response may contain fewer access points but will never contain more. If there are more than this number of access points, then the response will include a continuation token in the `NextToken` field that you can use to retrieve the next page of access points. |

Response (`ListAccessPointsForObjectLambdaResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ObjectLambdaAccessPointList` | list<[ObjectLambdaAccessPoint](shapes-1.md#objectlambdaaccesspoint)> | body |  | Returns list of Object Lambda Access Points. |
| `NextToken` | string | body | length 1..1024 | If the list has more access points than can be returned in one call to this API, this field contains a continuation token that you can provide in subsequent calls to this API to retrieve additional access points. |

### `ListCallerAccessGrants`

- Use this API to list the access grants that grant the caller access to Amazon S3 data through S3 Access Grants. The caller (grantee) can be an Identity and Access Management (IAM) identity or a corporate directory identity from IAM Identity Center or IAM federation. You must pass the Amazon Web Services account of the S3 data owner (grantor) in the request. By default, S3 Access Grants returns grants from the instance of the Amazon Web Services account ID in the request. To return grants from all instances shared with the caller's account through Amazon Web Services Resource Access Manager (RAM), set the `InstanceScope` parameter to `ALL`. You can, optionally, narrow the results by `GrantScope`, using a fragment of the data's S3 path, and S3 Access Grants will return only the grants with a path that contains the path fragment. You can also pass the `AllowedByApplication` filter in the request, which returns only the grants authorized for applications, whether the application is the caller's Identity Center application or any other application (`ALL`). For more information, see [List the caller's access grants](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-list-grants.html) in the Amazon S3 User Guide.<br>For a corporate user, the results include grants for the IAM role, the user, and the user's groups. For users who sign in through IAM federation, they also include grants for the user's attributes. S3 Access Grants denies the request if it can't find the user in IAM Identity Center. This applies when your IAM identity provider is configured for [group-based access](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_federation_configure_group_access.html), or when your IAM Identity Center instance uses the simplified experience.<br>Some sessions come from IAM federation or from an IAM Identity Center instance that uses the simplified experience for trusted identity propagation. The results for these sessions don't include grants with an application ARN, because those grants don't match them. For these sessions, the `AllowedByApplication` filter doesn't change the results.<br>Permissions<br>You must have the `s3:ListCallerAccessGrants` permission to use this operation.
- HTTP: `GET /v20180820/accessgrantsinstance/caller/grants` (success 200)
- CLI: `aws s3control list-caller-access-grants`
- boto3: `list_caller_access_grants` (client `s3control`)
- IAM actions: `s3:ListCallerAccessGrants`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `CallerAccessGrantsList`, pageSize `MaxResults`

Request (`ListCallerAccessGrantsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID of the S3 Access Grants instance. |
| `GrantScope` | string | query `grantscope` | no | length 1..2000; pattern `^.+$` | The S3 path of the data that you would like to access. Must start with `s3://`. You can optionally pass only the beginning characters of a path, and S3 Access Grants will search for all applicable grants for the path fragment. |
| `NextToken` | string | query `nextToken` | no |  | A pagination token to request the next page of results. Pass this value into a subsequent `List Caller Access Grants` request in order to retrieve the next page of results.<br>If the caller's identity changes between requests, the request fails with an `InvalidNextToken` error. For example, this happens when the user is renamed. Start a new request without `NextToken`. |
| `MaxResults` | integer | query `maxResults` | no | range 0..1000; model default `0` | The maximum number of access grants that you would like returned in the `List Caller Access Grants` response. If the results include the pagination token `NextToken`, make another call using the `NextToken` to determine if there are more results. |
| `AllowedByApplication` | boolean | query `allowedByApplication` | no | model default `false` | If this optional parameter is passed in the request, a filter is applied to the results. The results will include only the access grants for the caller's Identity Center application or for any other applications (`ALL`).<br>Some sessions come from IAM federation or from an IAM Identity Center instance that uses the simplified experience for trusted identity propagation. The results for these sessions never include grants with an application ARN, so this filter doesn't change them. |
| `InstanceScope` | [InstanceScope](shapes-1.md#instancescope) | query `instanceScope` | no |  | The scope of S3 Access Grants instances to list grants from.<br>- `SELF` – Lists grants from the instance of the Amazon Web Services account ID in the request.<br>- `ALL` – Lists grants from the instance of the Amazon Web Services account ID in the request and all instances shared with the caller's account through Amazon Web Services Resource Access Manager (RAM). |

Response (`ListCallerAccessGrantsResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body |  | A pagination token that you can use to request the next page of results. Pass this value into a subsequent `List Caller Access Grants` request in order to retrieve the next page of results. |
| `CallerAccessGrantsList` | list<[ListCallerAccessGrantsEntry](shapes-1.md#listcalleraccessgrantsentry)> | body |  | A list of the caller's access grants that were created using S3 Access Grants and that grant the caller access to the S3 data of the Amazon Web Services account ID that was specified in the request. |

### `ListJobs`

- Lists current S3 Batch Operations jobs as well as the jobs that have ended within the last 90 days for the Amazon Web Services account making the request. For more information, see [S3 Batch Operations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops.html) in the Amazon S3 User Guide.<br>Permissions<br>To use the `ListJobs` operation, you must have permission to perform the `s3:ListJobs` action.<br>Related actions include:<br>- [CreateJob](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_CreateJob.html)<br>- [DescribeJob](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_DescribeJob.html)<br>- [UpdateJobPriority](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_UpdateJobPriority.html)<br>- [UpdateJobStatus](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_UpdateJobStatus.html)
- HTTP: `GET /v20180820/jobs` (success 200)
- CLI: `aws s3control list-jobs`
- boto3: `list_jobs` (client `s3control`)
- IAM actions: `s3:ListJobs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListJobsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID associated with the S3 Batch Operations job. |
| `JobStatuses` | list<[JobStatus](shapes-1.md#jobstatus)> | query `jobStatuses` | no |  | The `List Jobs` request returns jobs that match the statuses listed in this element. |
| `NextToken` | string | query `nextToken` | no | length 1..1024; pattern `^[A-Za-z0-9\+\:\/\=\?\#-_]+$` | A pagination token to request the next page of results. Use the token that Amazon S3 returned in the `NextToken` element of the `ListJobsResult` from the previous `List Jobs` request. |
| `MaxResults` | integer | query `maxResults` | no | range 0..1000 | The maximum number of jobs that Amazon S3 will include in the `List Jobs` response. If there are more jobs than this number, the response will include a pagination token in the `NextToken` field to enable you to retrieve the next page of results. |

Response (`ListJobsResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body | length 1..1024; pattern `^[A-Za-z0-9\+\:\/\=\?\#-_]+$` | If the `List Jobs` request produced more than the maximum number of results, you can pass this value into a subsequent `List Jobs` request in order to retrieve the next page of results. |
| `Jobs` | list<[JobListDescriptor](shapes-1.md#joblistdescriptor)> | body |  | The list of current jobs and jobs that have ended within the last 30 days. |

Errors: [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `ListMultiRegionAccessPoints`

- Note:<br>This operation is not supported by directory buckets.<br>Returns a list of the Multi-Region Access Points currently associated with the specified Amazon Web Services account. Each call can return up to 100 Multi-Region Access Points, the maximum number of Multi-Region Access Points that can be associated with a single account.<br>This action will always be routed to the US West (Oregon) Region. For more information about the restrictions around working with Multi-Region Access Points, see [Multi-Region Access Point restrictions and limitations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/MultiRegionAccessPointRestrictions.html) in the Amazon S3 User Guide.<br>The following actions are related to `ListMultiRegionAccessPoint`:<br>- [CreateMultiRegionAccessPoint](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_CreateMultiRegionAccessPoint.html)<br>- [DeleteMultiRegionAccessPoint](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_DeleteMultiRegionAccessPoint.html)<br>- [DescribeMultiRegionAccessPointOperation](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_DescribeMultiRegionAccessPointOperation.html)<br>- [GetMultiRegionAccessPoint](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetMultiRegionAccessPoint.html)
- HTTP: `GET /v20180820/mrap/instances` (success 200)
- CLI: `aws s3control list-multi-region-access-points`
- boto3: `list_multi_region_access_points` (client `s3control`)
- IAM actions: `s3:ListMultiRegionAccessPoints`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListMultiRegionAccessPointsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID for the owner of the Multi-Region Access Point. |
| `NextToken` | string | query `nextToken` | no | length 1..1024 | Not currently used. Do not use this parameter. |
| `MaxResults` | integer | query `maxResults` | no | range 0..1000; model default `0` | Not currently used. Do not use this parameter. |

Response (`ListMultiRegionAccessPointsResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AccessPoints` | list<[MultiRegionAccessPointReport](shapes-1.md#multiregionaccesspointreport)> | body |  | The list of Multi-Region Access Points associated with the user. |
| `NextToken` | string | body | length 1..1024 | If the specified bucket has more Multi-Region Access Points than can be returned in one call to this action, this field contains a continuation token. You can use this token tin subsequent calls to this action to retrieve additional Multi-Region Access Points. |

### `ListRegionalBuckets`

- Note:<br>This operation is not supported by directory buckets.<br>Returns a list of all Outposts buckets in an Outpost that are owned by the authenticated sender of the request. For more information, see [Using Amazon S3 on Outposts](https://docs.aws.amazon.com/AmazonS3/latest/userguide/S3onOutposts.html) in the Amazon S3 User Guide.<br>For an example of the request syntax for Amazon S3 on Outposts that uses the S3 on Outposts endpoint hostname prefix and `x-amz-outpost-id` in your request, see the [Examples](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_ListRegionalBuckets.html#API_control_ListRegionalBuckets_Examples) section.
- HTTP: `GET /v20180820/bucket` (success 200)
- CLI: `aws s3control list-regional-buckets`
- boto3: `list_regional_buckets` (client `s3control`)
- IAM actions: `s3-outposts:ListRegionalBuckets`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListRegionalBucketsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID of the Outposts bucket. |
| `NextToken` | string | query `nextToken` | no | length 1..1024 |  |
| `MaxResults` | integer | query `maxResults` | no | range 0..1000; model default `0` |  |
| `OutpostId` | string | header `x-amz-outpost-id` | no | length 1..64 | The ID of the Outposts resource.<br>Note:<br>This ID is required by Amazon S3 on Outposts buckets. |

Response (`ListRegionalBucketsResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RegionalBucketList` | list<[RegionalBucket](shapes-1.md#regionalbucket)> | body |  |  |
| `NextToken` | string | body | length 1..1024 | `NextToken` is sent when `isTruncated` is true, which means there are more buckets that can be listed. The next list requests to Amazon S3 can be continued with this `NextToken`. `NextToken` is obfuscated and is not a real key. |

### `ListStorageLensConfigurations`

- Note:<br>This operation is not supported by directory buckets.<br>Gets a list of Amazon S3 Storage Lens configurations. For more information about S3 Storage Lens, see [Assessing your storage activity and usage with Amazon S3 Storage Lens](https://docs.aws.amazon.com/AmazonS3/latest/dev/storage_lens.html) in the Amazon S3 User Guide.<br>Note:<br>To use this action, you must have permission to perform the `s3:ListStorageLensConfigurations` action. For more information, see [Setting permissions to use Amazon S3 Storage Lens](https://docs.aws.amazon.com/AmazonS3/latest/dev/storage_lens_iam_permissions.html) in the Amazon S3 User Guide.
- HTTP: `GET /v20180820/storagelens` (success 200)
- CLI: `aws s3control list-storage-lens-configurations`
- boto3: `list_storage_lens_configurations` (client `s3control`)
- IAM actions: `s3:ListStorageLensConfigurations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`

Request (`ListStorageLensConfigurationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The account ID of the requester. |
| `NextToken` | string | query `nextToken` | no |  | A pagination token to request the next page of results. |

Response (`ListStorageLensConfigurationsResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body |  | If the request produced more than the maximum number of S3 Storage Lens configuration results, you can pass this value into a subsequent request to retrieve the next page of results. |
| `StorageLensConfigurationList` | list<[ListStorageLensConfigurationEntry](shapes-1.md#liststoragelensconfigurationentry)> | body |  | A list of S3 Storage Lens configurations. |

### `ListStorageLensGroups`

- Lists all the Storage Lens groups in the specified home Region.<br>To use this operation, you must have the permission to perform the `s3:ListStorageLensGroups` action. For more information about the required Storage Lens Groups permissions, see [Setting account permissions to use S3 Storage Lens groups](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens_iam_permissions.html#storage_lens_groups_permissions).<br>For information about Storage Lens groups errors, see [List of Amazon S3 Storage Lens error codes](https://docs.aws.amazon.com/AmazonS3/latest/API/ErrorResponses.html#S3LensErrorCodeList).
- HTTP: `GET /v20180820/storagelensgroup` (success 200)
- CLI: `aws s3control list-storage-lens-groups`
- boto3: `list_storage_lens_groups` (client `s3control`)
- IAM actions: `s3:ListStorageLensGroups`
- Paginated: inputToken `NextToken`, outputToken `NextToken`

Request (`ListStorageLensGroupsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID that owns the Storage Lens groups. |
| `NextToken` | string | query `nextToken` | no |  | The token for the next set of results, or `null` if there are no more results. |

Response (`ListStorageLensGroupsResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body |  | If `NextToken` is returned, there are more Storage Lens groups results available. The value of `NextToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. Each pagination token expires after 24 hours. |
| `StorageLensGroupList` | list<[ListStorageLensGroupEntry](shapes-1.md#liststoragelensgroupentry)> | body |  | The list of Storage Lens groups that exist in the specified home Region. |

### `ListTagsForResource`

- This operation allows you to list all of the tags for a specified resource. Each tag is a label consisting of a key and value. Tags can help you organize, track costs for, and control access to resources.<br>Note:<br>This operation is only supported for the following Amazon S3 resources:<br>- [General purpose buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/buckets-tagging.html)<br>- [Access Points for directory buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-db-tagging.html)<br>- [Access Points for general purpose buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-tagging.html)<br>- [Directory buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-tagging.html)<br>- [S3 Storage Lens groups](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-lens-groups.html)<br>- [S3 Access Grants instances, registered locations, and grants](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-tagging.html).<br>Permissions<br>For general purpose buckets, access points for general purpose buckets, Storage Lens groups, and S3 Access Grants, you must have the `s3:ListTagsForResource` permission to use this operation.<br>Directory bucket permissions<br>For directory buckets, you must have the `s3express:ListTagsForResource` permission to use this operation. For more information about directory buckets policies and permissions, see [Identity and Access Management (IAM) for S3 Express One Zone](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-permissions.html) in the Amazon S3 User Guide.<br>HTTP Host header syntax<br>Directory buckets - The HTTP Host header syntax is `s3express-control.region.amazonaws.com`.<br>For information about S3 Tagging errors, see [List of Amazon S3 Tagging error codes](https://docs.aws.amazon.com/AmazonS3/latest/API/ErrorResponses.html#S3TaggingErrorCodeList).
- HTTP: `GET /v20180820/tags/{ResourceArn+}` (success 200)
- CLI: `aws s3control list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `s3control`)
- IAM actions: `s3:ListTagsForResource`, `s3express:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID of the resource owner. |
| `ResourceArn` | string | uri | yes | length 0..1011; pattern `^arn:[^:]+:s3(express)?:[^:]` | The Amazon Resource Name (ARN) of the S3 resource that you want to list tags for. The tagged resource can be a directory bucket, S3 Storage Lens group or S3 Access Grants instance, registered location, or grant. |

Response (`ListTagsForResourceResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Tags` | list<[Tag](shapes-2.md#tag)> | body | length 0..50 | The Amazon Web Services resource tags that are associated with the resource. |

### `PutAccessGrantsInstanceResourcePolicy`

- Updates the resource policy of the S3 Access Grants instance.<br>Permissions<br>You must have the `s3:PutAccessGrantsInstanceResourcePolicy` permission to use this operation.
- HTTP: `PUT /v20180820/accessgrantsinstance/resourcepolicy` (success 200)
- CLI: `aws s3control put-access-grants-instance-resource-policy`
- boto3: `put_access_grants_instance_resource_policy` (client `s3control`)
- IAM actions: `s3:PutAccessGrantsInstanceResourcePolicy`

Request (`PutAccessGrantsInstanceResourcePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID of the S3 Access Grants instance. |
| `Policy` | string | body | yes | length 1..350000 | The resource policy of the S3 Access Grants instance that you are updating. |
| `Organization` | string | body | no | length 12..34; pattern `^o-[a-z0-9]{10,32}$` | The Organization of the resource policy of the S3 Access Grants instance. |

Response (`PutAccessGrantsInstanceResourcePolicyResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Policy` | string | body | length 1..350000 | The updated resource policy of the S3 Access Grants instance. |
| `Organization` | string | body | length 12..34; pattern `^o-[a-z0-9]{10,32}$` | The Organization of the resource policy of the S3 Access Grants instance. |
| `CreatedAt` | timestamp | body |  | The date and time when you created the S3 Access Grants instance resource policy. |

### `PutAccessPointConfigurationForObjectLambda`

- Note:<br>This operation is not supported by directory buckets.<br>Replaces configuration for an Object Lambda Access Point.<br>The following actions are related to `PutAccessPointConfigurationForObjectLambda`:<br>- [GetAccessPointConfigurationForObjectLambda](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetAccessPointConfigurationForObjectLambda.html)
- HTTP: `PUT /v20180820/accesspointforobjectlambda/{Name}/configuration` (success 200)
- CLI: `aws s3control put-access-point-configuration-for-object-lambda`
- boto3: `put_access_point_configuration_for_object_lambda` (client `s3control`)
- IAM actions: `s3:PutAccessPointConfigurationForObjectLambda`

Request (`PutAccessPointConfigurationForObjectLambdaRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The account ID for the account that owns the specified Object Lambda Access Point. |
| `Name` | string | uri | yes | length 3..45; pattern `^[a-z0-9]([a-z0-9\-]*[a-z0-9])?$` | The name of the Object Lambda Access Point. |
| `Configuration` | [ObjectLambdaConfiguration](shapes-1.md#objectlambdaconfiguration) | body | yes |  | Object Lambda Access Point configuration document. |

Response: none

### `PutAccessPointPolicy`

- Associates an access policy with the specified access point. Each access point can have only one policy, so a request made to this API replaces any existing policy associated with the specified access point.<br>All Amazon S3 on Outposts REST API requests for this action require an additional parameter of `x-amz-outpost-id` to be passed with the request. In addition, you must use an S3 on Outposts endpoint hostname prefix instead of `s3-control`. For an example of the request syntax for Amazon S3 on Outposts that uses the S3 on Outposts endpoint hostname prefix and the `x-amz-outpost-id` derived by using the access point ARN, see the [Examples](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_PutAccessPointPolicy.html#API_control_PutAccessPointPolicy_Examples) section.<br>The following actions are related to `PutAccessPointPolicy`:<br>- [GetAccessPointPolicy](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetAccessPointPolicy.html)<br>- [DeleteAccessPointPolicy](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_DeleteAccessPointPolicy.html)
- HTTP: `PUT /v20180820/accesspoint/{Name}/policy` (success 200)
- CLI: `aws s3control put-access-point-policy`
- boto3: `put_access_point_policy` (client `s3control`)
- IAM actions: `s3:PutAccessPointPolicy`, `s3express:PutAccessPointPolicy`, `s3-outposts:PutAccessPointPolicy`

Request (`PutAccessPointPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID for owner of the bucket associated with the specified access point. |
| `Name` | string | uri | yes | length 3..255 | The name of the access point that you want to associate with the specified policy.<br>For using this parameter with Amazon S3 on Outposts with the REST API, you must specify the name and the x-amz-outpost-id as well.<br>For using this parameter with S3 on Outposts with the Amazon Web Services SDK and CLI, you must specify the ARN of the access point accessed in the format `arn:aws:s3-outposts:<Region>:<account-id>:outpost/<outpost-id>/accesspoint/<my-accesspoint-name>`. For example, to access the access point `reports-ap` through Outpost `my-outpost` owned by account `123456789012` in Region `us-west-2`, use the URL encoding of `arn:aws:s3-outposts:us-west-2:123456789012:outpost/my-outpost/accesspoint/reports-ap`. The value must be URL encoded. |
| `Policy` | string | body | yes |  | The policy that you want to apply to the specified access point. For more information about access point policies, see [Managing data access with Amazon S3 access points](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points.html) or [Managing access to shared datasets in directory buckets with access points](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-directory-buckets.html) in the Amazon S3 User Guide. |

Response: none

### `PutAccessPointPolicyForObjectLambda`

- Note:<br>This operation is not supported by directory buckets.<br>Creates or replaces resource policy for an Object Lambda Access Point. For an example policy, see [Creating Object Lambda Access Points](https://docs.aws.amazon.com/AmazonS3/latest/userguide/olap-create.html#olap-create-cli) in the Amazon S3 User Guide.<br>The following actions are related to `PutAccessPointPolicyForObjectLambda`:<br>- [DeleteAccessPointPolicyForObjectLambda](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_DeleteAccessPointPolicyForObjectLambda.html)<br>- [GetAccessPointPolicyForObjectLambda](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetAccessPointPolicyForObjectLambda.html)
- HTTP: `PUT /v20180820/accesspointforobjectlambda/{Name}/policy` (success 200)
- CLI: `aws s3control put-access-point-policy-for-object-lambda`
- boto3: `put_access_point_policy_for_object_lambda` (client `s3control`)
- IAM actions: `s3:PutAccessPointPolicyForObjectLambda`

Request (`PutAccessPointPolicyForObjectLambdaRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The account ID for the account that owns the specified Object Lambda Access Point. |
| `Name` | string | uri | yes | length 3..45; pattern `^[a-z0-9]([a-z0-9\-]*[a-z0-9])?$` | The name of the Object Lambda Access Point. |
| `Policy` | string | body | yes |  | Object Lambda Access Point resource policy document. |

Response: none

### `PutAccessPointScope`

- Creates or replaces the access point scope for a directory bucket. You can use the access point scope to restrict access to specific prefixes, API operations, or a combination of both.<br>Note:<br>You can specify any amount of prefixes, but the total length of characters of all prefixes must be less than 256 bytes in size.<br>To use this operation, you must have the permission to perform the `s3express:PutAccessPointScope` action.<br>For information about REST API errors, see [REST error responses](https://docs.aws.amazon.com/AmazonS3/latest/API/ErrorResponses.html#RESTErrorResponses).
- HTTP: `PUT /v20180820/accesspoint/{Name}/scope` (success 200)
- CLI: `aws s3control put-access-point-scope`
- boto3: `put_access_point_scope` (client `s3control`)
- IAM actions: `s3express:PutAccessPointScope`

Request (`PutAccessPointScopeRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID that owns the access point with scope that you want to create or replace. |
| `Name` | string | uri | yes | length 3..255 | The name of the access point with the scope that you want to create or replace. |
| `Scope` | [Scope](shapes-2.md#scope) | body | yes |  | Object prefixes, API operations, or a combination of both. |

Response: none

### `PutBucketLifecycleConfiguration`

- Note:<br>This action puts a lifecycle configuration to an Amazon S3 on Outposts bucket. To put a lifecycle configuration to an S3 bucket, see [PutBucketLifecycleConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutBucketLifecycleConfiguration.html) in the Amazon S3 API Reference.<br>Creates a new lifecycle configuration for the S3 on Outposts bucket or replaces an existing lifecycle configuration. Outposts buckets only support lifecycle configurations that delete/expire objects after a certain period of time and abort incomplete multipart uploads.<br>All Amazon S3 on Outposts REST API requests for this action require an additional parameter of `x-amz-outpost-id` to be passed with the request. In addition, you must use an S3 on Outposts endpoint hostname prefix instead of `s3-control`. For an example of the request syntax for Amazon S3 on Outposts that uses the S3 on Outposts endpoint hostname prefix and the `x-amz-outpost-id` derived by using the access point ARN, see the [Examples](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_PutBucketLifecycleConfiguration.html#API_control_PutBucketLifecycleConfiguration_Examples) section.<br>The following actions are related to `PutBucketLifecycleConfiguration`:<br>- [GetBucketLifecycleConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetBucketLifecycleConfiguration.html)<br>- [DeleteBucketLifecycleConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_DeleteBucketLifecycleConfiguration.html)
- HTTP: `PUT /v20180820/bucket/{Bucket}/lifecycleconfiguration` (success 200)
- CLI: `aws s3control put-bucket-lifecycle-configuration`
- boto3: `put_bucket_lifecycle_configuration` (client `s3control`)
- IAM actions: `s3-outposts:PutLifecycleConfiguration`

Request (`PutBucketLifecycleConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID of the Outposts bucket. |
| `Bucket` | string | uri | yes | length 3..255 | The name of the bucket for which to set the configuration. |
| `LifecycleConfiguration` | [LifecycleConfiguration](shapes-1.md#lifecycleconfiguration) | payload | no |  | Container for lifecycle rules. You can add as many as 1,000 rules. |

Response: none

### `PutBucketPolicy`

- Note:<br>This action puts a bucket policy to an Amazon S3 on Outposts bucket. To put a policy on an S3 bucket, see [PutBucketPolicy](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutBucketPolicy.html) in the Amazon S3 API Reference.<br>Applies an Amazon S3 bucket policy to an Outposts bucket. For more information, see [Using Amazon S3 on Outposts](https://docs.aws.amazon.com/AmazonS3/latest/userguide/S3onOutposts.html) in the Amazon S3 User Guide.<br>If you are using an identity other than the root user of the Amazon Web Services account that owns the Outposts bucket, the calling identity must have the `PutBucketPolicy` permissions on the specified Outposts bucket and belong to the bucket owner's account in order to use this action.<br>If you don't have `PutBucketPolicy` permissions, Amazon S3 returns a `403 Access Denied` error. If you have the correct permissions, but you're not using an identity that belongs to the bucket owner's account, Amazon S3 returns a `405 Method Not Allowed` error.<br>Important:<br>As a security precaution, the root user of the Amazon Web Services account that owns a bucket can always use this action, even if the policy explicitly denies the root user the ability to perform this action.<br>For more information about bucket policies, see [Using Bucket Policies and User Policies](https://docs.aws.amazon.com/AmazonS3/latest/dev/using-iam-policies.html).<br>All Amazon S3 on Outposts REST API requests for this action require an additional parameter of `x-amz-outpost-id` to be passed with the request. In addition, you must use an S3 on Outposts endpoint hostname prefix instead of `s3-control`. For an example of the request syntax for Amazon S3 on Outposts that uses the S3 on Outposts endpoint hostname prefix and the `x-amz-outpost-id` derived by using the access point ARN, see the [Examples](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_PutBucketPolicy.html#API_control_PutBucketPolicy_Examples) section.<br>The following actions are related to `PutBucketPolicy`:<br>- [GetBucketPolicy](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetBucketPolicy.html)<br>- [DeleteBucketPolicy](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_DeleteBucketPolicy.html)
- HTTP: `PUT /v20180820/bucket/{Bucket}/policy` (success 200)
- CLI: `aws s3control put-bucket-policy`
- boto3: `put_bucket_policy` (client `s3control`)
- IAM actions: `s3-outposts:PutBucketPolicy`

Request (`PutBucketPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID of the Outposts bucket. |
| `Bucket` | string | uri | yes | length 3..255 | Specifies the bucket.<br>For using this parameter with Amazon S3 on Outposts with the REST API, you must specify the name and the x-amz-outpost-id as well.<br>For using this parameter with S3 on Outposts with the Amazon Web Services SDK and CLI, you must specify the ARN of the bucket accessed in the format `arn:aws:s3-outposts:<Region>:<account-id>:outpost/<outpost-id>/bucket/<my-bucket-name>`. For example, to access the bucket `reports` through Outpost `my-outpost` owned by account `123456789012` in Region `us-west-2`, use the URL encoding of `arn:aws:s3-outposts:us-west-2:123456789012:outpost/my-outpost/bucket/reports`. The value must be URL encoded. |
| `ConfirmRemoveSelfBucketAccess` | boolean | header `x-amz-confirm-remove-self-bucket-access` | no | model default `false` | Set this parameter to true to confirm that you want to remove your permissions to change this bucket policy in the future.<br>Note:<br>This is not supported by Amazon S3 on Outposts buckets. |
| `Policy` | string | body | yes |  | The bucket policy as a JSON document. |

Response: none

### `PutBucketReplication`

- Note:<br>This action creates an Amazon S3 on Outposts bucket's replication configuration. To create an S3 bucket's replication configuration, see [PutBucketReplication](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutBucketReplication.html) in the Amazon S3 API Reference.<br>Creates a replication configuration or replaces an existing one. For information about S3 replication on Outposts configuration, see [Replicating objects for S3 on Outposts](https://docs.aws.amazon.com/AmazonS3/latest/userguide/S3OutpostsReplication.html) in the Amazon S3 User Guide.<br>Note:<br>It can take a while to propagate `PUT` or `DELETE` requests for a replication configuration to all S3 on Outposts systems. Therefore, the replication configuration that's returned by a `GET` request soon after a `PUT` or `DELETE` request might return a more recent result than what's on the Outpost. If an Outpost is offline, the delay in updating the replication configuration on that Outpost can be significant.<br>Specify the replication configuration in the request body. In the replication configuration, you provide the following information:<br>- The name of the destination bucket or buckets where you want S3 on Outposts to replicate objects<br>- The Identity and Access Management (IAM) role that S3 on Outposts can assume to replicate objects on your behalf<br>- Other relevant information, such as replication rules<br>A replication configuration must include at least one rule and can contain a maximum of 100. Each rule identifies a subset of objects to replicate by filtering the objects in the source Outposts bucket. To choose additional subsets of objects to replicate, add a rule for each subset.<br>To specify a subset of the objects in the source Outposts bucket to apply a replication rule to, add the `Filter` element as a child of the `Rule` element. You can filter objects based on an object key prefix, one or more object tags, or both. When you add the `Filter` element in the configuration, you must also add the following elements: `DeleteMarkerReplication`, `Status`, and `Priority`.<br>Using `PutBucketReplication` on Outposts requires that both the source and destination buckets must have versioning enabled. For information about enabling versioning on a bucket, see [Managing S3 Versioning for your S3 on Outposts bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/S3OutpostsManagingVersioning.html).<br>For information about S3 on Outposts replication failure reasons, see [Replication failure reasons](https://docs.aws.amazon.com/AmazonS3/latest/userguide/outposts-replication-eventbridge.html#outposts-replication-failure-codes) in the Amazon S3 User Guide.<br>Handling Replication of Encrypted Objects<br>Outposts buckets are encrypted at all times. All the objects in the source Outposts bucket are encrypted and can be replicated. Also, all the replicas in the destination Outposts bucket are encrypted with the same encryption key as the objects in the source Outposts bucket.<br>Permissions<br>To create a `PutBucketReplication` request, you must have `s3-outposts:PutReplicationConfiguration` permissions for the bucket. The Outposts bucket owner has this permission by default and can grant it to others. For more information about permissions, see [Setting up IAM with S3 on Outposts](https://docs.aws.amazon.com/AmazonS3/latest/userguide/S3OutpostsIAM.html) and [Managing access to S3 on Outposts buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/S3OutpostsBucketPolicy.html).<br>Note:<br>To perform this operation, the user or role must also have the `iam:CreateRole` and `iam:PassRole` permissions. For more information, see [Granting a user permissions to pass a role to an Amazon Web Services service](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_passrole.html).<br>All Amazon S3 on Outposts REST API requests for this action require an additional parameter of `x-amz-outpost-id` to be passed with the request. In addition, you must use an S3 on Outposts endpoint hostname prefix instead of `s3-control`. For an example of the request syntax for Amazon S3 on Outposts that uses the S3 on Outposts endpoint hostname prefix and the `x-amz-outpost-id` derived by using the access point ARN, see the [Examples](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_PutBucketReplication.html#API_control_PutBucketReplication_Examples) section.<br>The following operations are related to `PutBucketReplication`:<br>- [GetBucketReplication](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetBucketReplication.html)<br>- [DeleteBucketReplication](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_DeleteBucketReplication.html)
- HTTP: `PUT /v20180820/bucket/{Bucket}/replication` (success 200)
- CLI: `aws s3control put-bucket-replication`
- boto3: `put_bucket_replication` (client `s3control`)
- IAM actions: `iam:PassRole`, `s3-outposts:PutReplicationConfiguration`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `iam:CreateRole`

Request (`PutBucketReplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID of the Outposts bucket. |
| `Bucket` | string | uri | yes | length 3..255 | Specifies the S3 on Outposts bucket to set the configuration for.<br>For using this parameter with Amazon S3 on Outposts with the REST API, you must specify the name and the x-amz-outpost-id as well.<br>For using this parameter with S3 on Outposts with the Amazon Web Services SDK and CLI, you must specify the ARN of the bucket accessed in the format `arn:aws:s3-outposts:<Region>:<account-id>:outpost/<outpost-id>/bucket/<my-bucket-name>`. For example, to access the bucket `reports` through Outpost `my-outpost` owned by account `123456789012` in Region `us-west-2`, use the URL encoding of `arn:aws:s3-outposts:us-west-2:123456789012:outpost/my-outpost/bucket/reports`. The value must be URL encoded. |
| `ReplicationConfiguration` | [ReplicationConfiguration](shapes-1.md#replicationconfiguration) | payload | yes |  |  |

Response: none

### `PutBucketTagging`

- Note:<br>This action puts tags on an Amazon S3 on Outposts bucket. To put tags on an S3 bucket, see [PutBucketTagging](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutBucketTagging.html) in the Amazon S3 API Reference.<br>Sets the tags for an S3 on Outposts bucket. For more information, see [Using Amazon S3 on Outposts](https://docs.aws.amazon.com/AmazonS3/latest/userguide/S3onOutposts.html) in the Amazon S3 User Guide.<br>Use tags to organize your Amazon Web Services bill to reflect your own cost structure. To do this, sign up to get your Amazon Web Services account bill with tag key values included. Then, to see the cost of combined resources, organize your billing information according to resources with the same tag key values. For example, you can tag several resources with a specific application name, and then organize your billing information to see the total cost of that application across several services. For more information, see [Cost allocation and tagging](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/cost-alloc-tags.html).<br>Note:<br>Within a bucket, if you add a tag that has the same key as an existing tag, the new value overwrites the old value. For more information, see [Using cost allocation in Amazon S3 bucket tags](https://docs.aws.amazon.com/AmazonS3/latest/userguide/CostAllocTagging.html).<br>To use this action, you must have permissions to perform the `s3-outposts:PutBucketTagging` action. The Outposts bucket owner has this permission by default and can grant this permission to others. For more information about permissions, see [Permissions Related to Bucket Subresource Operations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-with-s3-actions.html#using-with-s3-actions-related-to-bucket-subresources) and [Managing access permissions to your Amazon S3 resources](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-access-control.html).<br>`PutBucketTagging` has the following special errors:<br>- Error code: `InvalidTagError`<br>- Description: The tag provided was not a valid tag. This error can occur if the tag did not pass input validation. For information about tag restrictions, see [User-Defined Tag Restrictions](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/allocation-tag-restrictions.html) and [Amazon Web Services-Generated Cost Allocation Tag Restrictions](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/aws-tag-restrictions.html).<br>- Error code: `MalformedXMLError`<br>- Description: The XML provided does not match the schema.<br>- Error code: `OperationAbortedError`<br>- Description: A conflicting conditional action is currently in progress against this resource. Try again.<br>- Error code: `InternalError`<br>- Description: The service was unable to apply the provided tag to the bucket.<br>All Amazon S3 on Outposts REST API requests for this action require an additional parameter of `x-amz-outpost-id` to be passed with the request. In addition, you must use an S3 on Outposts endpoint hostname prefix instead of `s3-control`. For an example of the request syntax for Amazon S3 on Outposts that uses the S3 on Outposts endpoint hostname prefix and the `x-amz-outpost-id` derived by using the access point ARN, see the [Examples](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_PutBucketTagging.html#API_control_PutBucketTagging_Examples) section.<br>The following actions are related to `PutBucketTagging`:<br>- [GetBucketTagging](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetBucketTagging.html)<br>- [DeleteBucketTagging](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_DeleteBucketTagging.html)
- HTTP: `PUT /v20180820/bucket/{Bucket}/tagging` (success 200)
- CLI: `aws s3control put-bucket-tagging`
- boto3: `put_bucket_tagging` (client `s3control`)
- IAM actions: `s3-outposts:PutBucketTagging`

Request (`PutBucketTaggingRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID of the Outposts bucket. |
| `Bucket` | string | uri | yes | length 3..255 | The Amazon Resource Name (ARN) of the bucket.<br>For using this parameter with Amazon S3 on Outposts with the REST API, you must specify the name and the x-amz-outpost-id as well.<br>For using this parameter with S3 on Outposts with the Amazon Web Services SDK and CLI, you must specify the ARN of the bucket accessed in the format `arn:aws:s3-outposts:<Region>:<account-id>:outpost/<outpost-id>/bucket/<my-bucket-name>`. For example, to access the bucket `reports` through Outpost `my-outpost` owned by account `123456789012` in Region `us-west-2`, use the URL encoding of `arn:aws:s3-outposts:us-west-2:123456789012:outpost/my-outpost/bucket/reports`. The value must be URL encoded. |
| `Tagging` | [Tagging](shapes-2.md#tagging) | payload | yes |  |  |

Response: none

### `PutBucketVersioning`

- Note:<br>This operation sets the versioning state for S3 on Outposts buckets only. To set the versioning state for an S3 bucket, see [PutBucketVersioning](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutBucketVersioning.html) in the Amazon S3 API Reference.<br>Sets the versioning state for an S3 on Outposts bucket. With S3 Versioning, you can save multiple distinct copies of your objects and recover from unintended user actions and application failures.<br>You can set the versioning state to one of the following:<br>- Enabled - Enables versioning for the objects in the bucket. All objects added to the bucket receive a unique version ID.<br>- Suspended - Suspends versioning for the objects in the bucket. All objects added to the bucket receive the version ID `null`.<br>If you've never set versioning on your bucket, it has no versioning state. In that case, a [GetBucketVersioning](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetBucketVersioning.html) request does not return a versioning state value.<br>When you enable S3 Versioning, for each object in your bucket, you have a current version and zero or more noncurrent versions. You can configure your bucket S3 Lifecycle rules to expire noncurrent versions after a specified time period. For more information, see [Creating and managing a lifecycle configuration for your S3 on Outposts bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/S3OutpostsLifecycleManaging.html) in the Amazon S3 User Guide.<br>If you have an object expiration lifecycle configuration in your non-versioned bucket and you want to maintain the same permanent delete behavior when you enable versioning, you must add a noncurrent expiration policy. The noncurrent expiration lifecycle configuration will manage the deletes of the noncurrent object versions in the version-enabled bucket. For more information, see [Versioning](https://docs.aws.amazon.com/AmazonS3/latest/userguide/Versioning.html) in the Amazon S3 User Guide.<br>All Amazon S3 on Outposts REST API requests for this action require an additional parameter of `x-amz-outpost-id` to be passed with the request. In addition, you must use an S3 on Outposts endpoint hostname prefix instead of `s3-control`. For an example of the request syntax for Amazon S3 on Outposts that uses the S3 on Outposts endpoint hostname prefix and the `x-amz-outpost-id` derived by using the access point ARN, see the [Examples](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_PutBucketVersioning.html#API_control_PutBucketVersioning_Examples) section.<br>The following operations are related to `PutBucketVersioning` for S3 on Outposts.<br>- [GetBucketVersioning](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetBucketVersioning.html)<br>- [PutBucketLifecycleConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_PutBucketLifecycleConfiguration.html)<br>- [GetBucketLifecycleConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetBucketLifecycleConfiguration.html)
- HTTP: `PUT /v20180820/bucket/{Bucket}/versioning` (success 200)
- CLI: `aws s3control put-bucket-versioning`
- boto3: `put_bucket_versioning` (client `s3control`)
- IAM actions: not listed in the Service Authorization Reference

Request (`PutBucketVersioningRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID of the S3 on Outposts bucket. |
| `Bucket` | string | uri | yes | length 3..255 | The S3 on Outposts bucket to set the versioning state for. |
| `MFA` | string | header `x-amz-mfa` | no |  | The concatenation of the authentication device's serial number, a space, and the value that is displayed on your authentication device. |
| `VersioningConfiguration` | [VersioningConfiguration](shapes-2.md#versioningconfiguration) | payload | yes |  | The root-level tag for the `VersioningConfiguration` parameters. |

Response: none

### `PutJobTagging`

- Sets the supplied tag-set on an S3 Batch Operations job.<br>A tag is a key-value pair. You can associate S3 Batch Operations tags with any job by sending a PUT request against the tagging subresource that is associated with the job. To modify the existing tag set, you can either replace the existing tag set entirely, or make changes within the existing tag set by retrieving the existing tag set using [GetJobTagging](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetJobTagging.html), modify that tag set, and use this operation to replace the tag set with the one you modified. For more information, see [Controlling access and labeling jobs using tags](https://docs.aws.amazon.com/AmazonS3/latest/dev/batch-ops-managing-jobs.html#batch-ops-job-tags) in the Amazon S3 User Guide.<br>Note:<br>- If you send this request with an empty tag set, Amazon S3 deletes the existing tag set on the Batch Operations job. If you use this method, you are charged for a Tier 1 Request (PUT). For more information, see [Amazon S3 pricing](http://aws.amazon.com/s3/pricing/).<br>- For deleting existing tags for your Batch Operations job, a [DeleteJobTagging](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_DeleteJobTagging.html) request is preferred because it achieves the same result without incurring charges.<br>- A few things to consider about using tags:<br>- Amazon S3 limits the maximum number of tags to 50 tags per job.<br>- You can associate up to 50 tags with a job as long as they have unique tag keys.<br>- A tag key can be up to 128 Unicode characters in length, and tag values can be up to 256 Unicode characters in length.<br>- The key and values are case sensitive.<br>- For tagging-related restrictions related to characters and encodings, see [User-Defined Tag Restrictions](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/allocation-tag-restrictions.html) in the Billing and Cost Management User Guide.<br>Permissions<br>To use the `PutJobTagging` operation, you must have permission to perform the `s3:PutJobTagging` action.<br>Related actions include:<br>- [CreateJob](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_CreateJob.html)<br>- [GetJobTagging](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetJobTagging.html)<br>- [DeleteJobTagging](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_DeleteJobTagging.html)
- HTTP: `PUT /v20180820/jobs/{JobId}/tagging` (success 200)
- CLI: `aws s3control put-job-tagging`
- boto3: `put_job_tagging` (client `s3control`)
- IAM actions: `s3:PutJobTagging`

Request (`PutJobTaggingRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID associated with the S3 Batch Operations job. |
| `JobId` | string | uri | yes | length 5..36; pattern `^[a-zA-Z0-9\-\_]+$` | The ID for the S3 Batch Operations job whose tags you want to replace. |
| `Tags` | list<[S3Tag](shapes-2.md#s3tag)> | body | yes |  | The set of tags to associate with the S3 Batch Operations job. |

Response (`PutJobTaggingResult`):

(no members)

Errors: [`InternalServiceException`](shapes-1.md#internalserviceexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`TooManyTagsException`](shapes-2.md#toomanytagsexception)

### `PutMultiRegionAccessPointPolicy`

- Note:<br>This operation is not supported by directory buckets.<br>Associates an access control policy with the specified Multi-Region Access Point. Each Multi-Region Access Point can have only one policy, so a request made to this action replaces any existing policy that is associated with the specified Multi-Region Access Point.<br>This action will always be routed to the US West (Oregon) Region. For more information about the restrictions around working with Multi-Region Access Points, see [Multi-Region Access Point restrictions and limitations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/MultiRegionAccessPointRestrictions.html) in the Amazon S3 User Guide.<br>The following actions are related to `PutMultiRegionAccessPointPolicy`:<br>- [GetMultiRegionAccessPointPolicy](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetMultiRegionAccessPointPolicy.html)<br>- [GetMultiRegionAccessPointPolicyStatus](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetMultiRegionAccessPointPolicyStatus.html)
- HTTP: `POST /v20180820/async-requests/mrap/put-policy` (success 200)
- CLI: `aws s3control put-multi-region-access-point-policy`
- boto3: `put_multi_region_access_point_policy` (client `s3control`)
- IAM actions: `s3:PutMultiRegionAccessPointPolicy`

Request (`PutMultiRegionAccessPointPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID for the owner of the Multi-Region Access Point. |
| `ClientToken` | string | body | yes | length 0..64; pattern `^\S+$` | An idempotency token used to identify the request and guarantee that requests are unique. |
| `Details` | [PutMultiRegionAccessPointPolicyInput](shapes-1.md#putmultiregionaccesspointpolicyinput) | body | yes |  | A container element containing the details of the policy for the Multi-Region Access Point. |

Response (`PutMultiRegionAccessPointPolicyResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RequestTokenARN` | string | body | length 1..1024; pattern `^arn:.+$` | The request token associated with the request. You can use this token with [DescribeMultiRegionAccessPointOperation](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_DescribeMultiRegionAccessPointOperation.html) to determine the status of asynchronous requests. |

### `PutPublicAccessBlock`

- Note:<br>This operation is not supported by directory buckets.<br>Creates or modifies the `PublicAccessBlock` configuration for an Amazon Web Services account. This operation may be restricted when the account is managed by organization-level Block Public Access policies. You might get an Access Denied (403) error when the account is managed by organization-level Block Public Access policies. Organization-level policies override account-level settings, preventing direct account-level modifications. For this operation, users must have the `s3:PutAccountPublicAccessBlock` permission. For more information, see [Using Amazon S3 block public access](https://docs.aws.amazon.com/AmazonS3/latest/dev/access-control-block-public-access.html).<br>Related actions include:<br>- [GetPublicAccessBlock](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetPublicAccessBlock.html)<br>- [DeletePublicAccessBlock](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_DeletePublicAccessBlock.html)
- HTTP: `PUT /v20180820/configuration/publicAccessBlock` (success 200)
- CLI: `aws s3control put-public-access-block`
- boto3: `put_public_access_block` (client `s3control`)
- IAM actions: `s3:PutAccountPublicAccessBlock`

Request (`PutPublicAccessBlockRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PublicAccessBlockConfiguration` | [PublicAccessBlockConfiguration](shapes-1.md#publicaccessblockconfiguration) | payload | yes |  | The `PublicAccessBlock` configuration that you want to apply to the specified Amazon Web Services account. |
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The account ID for the Amazon Web Services account whose `PublicAccessBlock` configuration you want to set. |

Response: none

### `PutStorageLensConfiguration`

- Note:<br>This operation is not supported by directory buckets.<br>Puts an Amazon S3 Storage Lens configuration. For more information about S3 Storage Lens, see [Working with Amazon S3 Storage Lens](https://docs.aws.amazon.com/AmazonS3/latest/dev/storage_lens.html) in the Amazon S3 User Guide. For a complete list of S3 Storage Lens metrics, see [S3 Storage Lens metrics glossary](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens_metrics_glossary.html) in the Amazon S3 User Guide.<br>Note:<br>To use this action, you must have permission to perform the `s3:PutStorageLensConfiguration` action. For more information, see [Setting permissions to use Amazon S3 Storage Lens](https://docs.aws.amazon.com/AmazonS3/latest/dev/storage_lens_iam_permissions.html) in the Amazon S3 User Guide.
- HTTP: `PUT /v20180820/storagelens/{ConfigId}` (success 200)
- CLI: `aws s3control put-storage-lens-configuration`
- boto3: `put_storage_lens_configuration` (client `s3control`)
- IAM actions: `s3:PutStorageLensConfiguration`

Request (`PutStorageLensConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConfigId` | string | uri | yes | length 1..64; pattern `^[a-zA-Z0-9\-\_]+$` | The ID of the S3 Storage Lens configuration. |
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The account ID of the requester. |
| `StorageLensConfiguration` | [StorageLensConfiguration](shapes-2.md#storagelensconfiguration) | body | yes |  | The S3 Storage Lens configuration. |
| `Tags` | list<[StorageLensTag](shapes-2.md#storagelenstag)> | body | no |  | The tag set of the S3 Storage Lens configuration.<br>Note:<br>You can set up to a maximum of 50 tags. |

Response: none

### `PutStorageLensConfigurationTagging`

- Note:<br>This operation is not supported by directory buckets.<br>Put or replace tags on an existing Amazon S3 Storage Lens configuration. For more information about S3 Storage Lens, see [Assessing your storage activity and usage with Amazon S3 Storage Lens](https://docs.aws.amazon.com/AmazonS3/latest/dev/storage_lens.html) in the Amazon S3 User Guide.<br>Note:<br>To use this action, you must have permission to perform the `s3:PutStorageLensConfigurationTagging` action. For more information, see [Setting permissions to use Amazon S3 Storage Lens](https://docs.aws.amazon.com/AmazonS3/latest/dev/storage_lens_iam_permissions.html) in the Amazon S3 User Guide.
- HTTP: `PUT /v20180820/storagelens/{ConfigId}/tagging` (success 200)
- CLI: `aws s3control put-storage-lens-configuration-tagging`
- boto3: `put_storage_lens_configuration_tagging` (client `s3control`)
- IAM actions: `s3:PutStorageLensConfigurationTagging`

Request (`PutStorageLensConfigurationTaggingRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConfigId` | string | uri | yes | length 1..64; pattern `^[a-zA-Z0-9\-\_]+$` | The ID of the S3 Storage Lens configuration. |
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The account ID of the requester. |
| `Tags` | list<[StorageLensTag](shapes-2.md#storagelenstag)> | body | yes |  | The tag set of the S3 Storage Lens configuration.<br>Note:<br>You can set up to a maximum of 50 tags. |

Response (`PutStorageLensConfigurationTaggingResult`):

(no members)

### `SubmitMultiRegionAccessPointRoutes`

- Note:<br>This operation is not supported by directory buckets.<br>Submits an updated route configuration for a Multi-Region Access Point. This API operation updates the routing status for the specified Regions from active to passive, or from passive to active. A value of `0` indicates a passive status, which means that traffic won't be routed to the specified Region. A value of `100` indicates an active status, which means that traffic will be routed to the specified Region. At least one Region must be active at all times.<br>When the routing configuration is changed, any in-progress operations (uploads, copies, deletes, and so on) to formerly active Regions will continue to run to their final completion state (success or failure). The routing configurations of any Regions that aren’t specified remain unchanged.<br>Note:<br>Updated routing configurations might not be immediately applied. It can take up to 2 minutes for your changes to take effect.<br>To submit routing control changes and failover requests, use the Amazon S3 failover control infrastructure endpoints in these five Amazon Web Services Regions:<br>- `us-east-1`<br>- `us-west-2`<br>- `ap-southeast-2`<br>- `ap-northeast-1`<br>- `eu-west-1`
- HTTP: `PATCH /v20180820/mrap/instances/{Mrap+}/routes` (success 200)
- CLI: `aws s3control submit-multi-region-access-point-routes`
- boto3: `submit_multi_region_access_point_routes` (client `s3control`)
- IAM actions: `s3:SubmitMultiRegionAccessPointRoutes`

Request (`SubmitMultiRegionAccessPointRoutesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID for the owner of the Multi-Region Access Point. |
| `Mrap` | string | uri | yes | length 0..200; pattern `^[a-zA-Z0-9\:.-]{3,200}$` | The Multi-Region Access Point ARN. |
| `RouteUpdates` | list<[MultiRegionAccessPointRoute](shapes-1.md#multiregionaccesspointroute)> | body | yes |  | The different routes that make up the new route configuration. Active routes return a value of `100`, and passive routes return a value of `0`. |

Response (`SubmitMultiRegionAccessPointRoutesResult`):

(no members)

### `TagResource`

- Creates a new user-defined tag or updates an existing tag. Each tag is a label consisting of a key and value that is applied to your resource. Tags can help you organize, track costs for, and control access to your resources. You can add up to 50 Amazon Web Services resource tags for each S3 resource.<br>Note:<br>This operation is only supported for the following Amazon S3 resource:<br>- [General purpose buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/buckets-tagging.html)<br>- [Access Points for directory buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-db-tagging.html)<br>- [Access Points for general purpose buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-tagging.html)<br>- [Directory buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-tagging.html)<br>- [S3 Storage Lens groups](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-lens-groups.html)<br>- [S3 Access Grants instances, registered locations, or grants](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-tagging.html).<br>Permissions<br>For general purpose buckets, access points for general purpose buckets, Storage Lens groups, and S3 Access Grants, you must have the `s3:TagResource` permission to use this operation.<br>Directory bucket permissions<br>For directory buckets, you must have the `s3express:TagResource` permission to use this operation. For more information about directory buckets policies and permissions, see [Identity and Access Management (IAM) for S3 Express One Zone](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-permissions.html) in the Amazon S3 User Guide.<br>HTTP Host header syntax<br>Directory buckets - The HTTP Host header syntax is `s3express-control.region.amazonaws.com`.<br>For information about S3 Tagging errors, see [List of Amazon S3 Tagging error codes](https://docs.aws.amazon.com/AmazonS3/latest/API/ErrorResponses.html#S3TaggingErrorCodeList).
- HTTP: `POST /v20180820/tags/{ResourceArn+}` (success 204)
- CLI: `aws s3control tag-resource`
- boto3: `tag_resource` (client `s3control`)
- IAM actions: `s3:TagResource`, `s3express:TagResource`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID that created the S3 resource that you're trying to add tags to or the requester's account ID. |
| `ResourceArn` | string | uri | yes | length 0..1011; pattern `^arn:[^:]+:s3(express)?:[^:]` | The Amazon Resource Name (ARN) of the S3 resource that you're applying tags to. The tagged resource can be a directory bucket, S3 Storage Lens group or S3 Access Grants instance, registered location, or grant. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | body | yes | length 0..50 | The Amazon Web Services resource tags that you want to add to the specified S3 resource. |

Response (`TagResourceResult`):

(no members)

### `UntagResource`

- This operation removes the specified user-defined tags from an S3 resource. You can pass one or more tag keys.<br>Note:<br>This operation is only supported for the following Amazon S3 resources:<br>- [General purpose buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/buckets-tagging.html)<br>- [Access Points for directory buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-db-tagging.html)<br>- [Access Points for general purpose buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-tagging.html)<br>- [Directory buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-tagging.html)<br>- [S3 Storage Lens groups](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-lens-groups.html)<br>- [S3 Access Grants instances, registered locations, and grants](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-tagging.html).<br>Permissions<br>For general purpose buckets, access points for general purpose buckets, Storage Lens groups, and S3 Access Grants, you must have the `s3:UntagResource` permission to use this operation.<br>Directory bucket permissions<br>For directory buckets, you must have the `s3express:UntagResource` permission to use this operation. For more information about directory buckets policies and permissions, see [Identity and Access Management (IAM) for S3 Express One Zone](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-permissions.html) in the Amazon S3 User Guide.<br>HTTP Host header syntax<br>Directory buckets - The HTTP Host header syntax is `s3express-control.region.amazonaws.com`.<br>For information about S3 Tagging errors, see [List of Amazon S3 Tagging error codes](https://docs.aws.amazon.com/AmazonS3/latest/API/ErrorResponses.html#S3TaggingErrorCodeList).
- HTTP: `DELETE /v20180820/tags/{ResourceArn+}` (success 204)
- CLI: `aws s3control untag-resource`
- boto3: `untag_resource` (client `s3control`)
- IAM actions: `s3:UntagResource`, `s3express:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID that owns the resource that you're trying to remove the tags from. |
| `ResourceArn` | string | uri | yes | length 0..1011; pattern `^arn:[^:]+:s3(express)?:[^:]` | The Amazon Resource Name (ARN) of the S3 resource that you're removing tags from. The tagged resource can be a directory bucket, S3 Storage Lens group or S3 Access Grants instance, registered location, or grant. |
| `TagKeys` | list<string> | query `tagKeys` | yes | length 0..50 | The array of tag key-value pairs that you're trying to remove from of the S3 resource. |

Response (`UntagResourceResult`):

(no members)

### `UpdateAccessGrantsLocation`

- Updates the IAM role of a registered location in your S3 Access Grants instance.<br>Permissions<br>You must have the `s3:UpdateAccessGrantsLocation` permission to use this operation.<br>Additional Permissions<br>You must also have the following permission: `iam:PassRole`
- HTTP: `PUT /v20180820/accessgrantsinstance/location/{AccessGrantsLocationId}` (success 200)
- CLI: `aws s3control update-access-grants-location`
- boto3: `update_access_grants_location` (client `s3control`)
- IAM actions: `s3:UpdateAccessGrantsLocation`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `iam:PassRole`

Request (`UpdateAccessGrantsLocationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID of the S3 Access Grants instance. |
| `AccessGrantsLocationId` | string | uri | yes | length 1..64; pattern `^[a-zA-Z0-9\-]+$` | The ID of the registered location that you are updating. S3 Access Grants assigns this ID when you register the location. S3 Access Grants assigns the ID `default` to the default location `s3://` and assigns an auto-generated ID to other locations that you register.<br>The ID of the registered location to which you are granting access. S3 Access Grants assigned this ID when you registered the location. S3 Access Grants assigns the ID `default` to the default location `s3://` and assigns an auto-generated ID to other locations that you register.<br>If you are passing the `default` location, you cannot create an access grant for the entire default location. You must also specify a bucket or a bucket and prefix in the `Subprefix` field. |
| `IAMRoleArn` | string | body | yes | length 1..2048; pattern `^arn:[^:]+:iam::\d{12}:role/` | The Amazon Resource Name (ARN) of the IAM role for the registered location. S3 Access Grants assumes this role to manage access to the registered location. |

Response (`UpdateAccessGrantsLocationResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CreatedAt` | timestamp | body |  | The date and time when you registered the location. |
| `AccessGrantsLocationId` | string | body | length 1..64; pattern `^[a-zA-Z0-9\-]+$` | The ID of the registered location to which you are granting access. S3 Access Grants assigned this ID when you registered the location. S3 Access Grants assigns the ID `default` to the default location `s3://` and assigns an auto-generated ID to other locations that you register. |
| `AccessGrantsLocationArn` | string | body | length 1..2048; pattern `^arn:[a-z\-]+:s3:[a-z0-9\-]+:\d{12}:access\-grants\/location/[a-zA-Z0-9\-]+$` | The Amazon Resource Name (ARN) of the registered location that you are updating. |
| `LocationScope` | string | body | length 1..2000; pattern `^.+$` | The S3 URI path of the location that you are updating. You cannot update the scope of the registered location. The location scope can be the default S3 location `s3://`, the S3 path to a bucket `s3://<bucket>`, or the S3 path to a bucket and prefix `s3://<bucket>/<prefix>`. |
| `IAMRoleArn` | string | body | length 1..2048; pattern `^arn:[^:]+:iam::\d{12}:role/` | The Amazon Resource Name (ARN) of the IAM role of the registered location. S3 Access Grants assumes this role to manage access to the registered location. |

### `UpdateJobPriority`

- Updates an existing S3 Batch Operations job's priority. For more information, see [S3 Batch Operations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops.html) in the Amazon S3 User Guide.<br>Permissions<br>To use the `UpdateJobPriority` operation, you must have permission to perform the `s3:UpdateJobPriority` action.<br>Related actions include:<br>- [CreateJob](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_CreateJob.html)<br>- [ListJobs](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_ListJobs.html)<br>- [DescribeJob](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_DescribeJob.html)<br>- [UpdateJobStatus](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_UpdateJobStatus.html)
- HTTP: `POST /v20180820/jobs/{JobId}/priority` (success 200)
- CLI: `aws s3control update-job-priority`
- boto3: `update_job_priority` (client `s3control`)
- IAM actions: `s3:UpdateJobPriority`

Request (`UpdateJobPriorityRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID associated with the S3 Batch Operations job. |
| `JobId` | string | uri | yes | length 5..36; pattern `^[a-zA-Z0-9\-\_]+$` | The ID for the job whose priority you want to update. |
| `Priority` | integer | query `priority` | yes | range 0..2147483647; model default `0` | The priority you want to assign to this job. |

Response (`UpdateJobPriorityResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | body | length 5..36; pattern `^[a-zA-Z0-9\-\_]+$` | The ID for the job whose priority Amazon S3 updated. |
| `Priority` | integer | body | range 0..2147483647; model default `0` | The new priority assigned to the specified job. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `UpdateJobStatus`

- Updates the status for the specified job. Use this operation to confirm that you want to run a job or to cancel an existing job. For more information, see [S3 Batch Operations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops.html) in the Amazon S3 User Guide.<br>Permissions<br>To use the `UpdateJobStatus` operation, you must have permission to perform the `s3:UpdateJobStatus` action.<br>Related actions include:<br>- [CreateJob](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_CreateJob.html)<br>- [ListJobs](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_ListJobs.html)<br>- [DescribeJob](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_DescribeJob.html)<br>- [UpdateJobStatus](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_UpdateJobStatus.html)
- HTTP: `POST /v20180820/jobs/{JobId}/status` (success 200)
- CLI: `aws s3control update-job-status`
- boto3: `update_job_status` (client `s3control`)
- IAM actions: `s3:UpdateJobStatus`

Request (`UpdateJobStatusRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID associated with the S3 Batch Operations job. |
| `JobId` | string | uri | yes | length 5..36; pattern `^[a-zA-Z0-9\-\_]+$` | The ID of the job whose status you want to update. |
| `RequestedJobStatus` | [RequestedJobStatus](shapes-2.md#requestedjobstatus) | query `requestedJobStatus` | yes |  | The status that you want to move the specified job to. |
| `StatusUpdateReason` | string | query `statusUpdateReason` | no | length 1..256 | A description of the reason why you want to change the specified job's status. This field can be any string up to the maximum length. |

Response (`UpdateJobStatusResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | body | length 5..36; pattern `^[a-zA-Z0-9\-\_]+$` | The ID for the job whose status was updated. |
| `Status` | [JobStatus](shapes-1.md#jobstatus) | body |  | The current status for the specified job. |
| `StatusUpdateReason` | string | body | length 1..256 | The reason that the specified job's status was updated. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`JobStatusException`](shapes-1.md#jobstatusexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `UpdateStorageLensGroup`

- Updates the existing Storage Lens group.<br>To use this operation, you must have the permission to perform the `s3:UpdateStorageLensGroup` action. For more information about the required Storage Lens Groups permissions, see [Setting account permissions to use S3 Storage Lens groups](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens_iam_permissions.html#storage_lens_groups_permissions).<br>For information about Storage Lens groups errors, see [List of Amazon S3 Storage Lens error codes](https://docs.aws.amazon.com/AmazonS3/latest/API/ErrorResponses.html#S3LensErrorCodeList).
- HTTP: `PUT /v20180820/storagelensgroup/{Name}` (success 204)
- CLI: `aws s3control update-storage-lens-group`
- boto3: `update_storage_lens_group` (client `s3control`)
- IAM actions: `s3:UpdateStorageLensGroup`

Request (`UpdateStorageLensGroupRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..64; pattern `^[a-zA-Z0-9\-\_]+$` | The name of the Storage Lens group that you want to update. |
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID of the Storage Lens group owner. |
| `StorageLensGroup` | [StorageLensGroup](shapes-2.md#storagelensgroup) | body | yes |  | The JSON file that contains the Storage Lens group configuration. |

Response: none

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/s3-control/service/2018-08-20/s3-control-2018-08-20.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3outposts.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3express.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation (or that every action it maps is documented for another API; see the line below). "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Checked against the actions table of the Service Authorization Reference: the "API operations defined by" entry of these operations lists actions whose own entries in the actions table link to an operation of another API (the reference lists same-named operations of several APIs under one entry); only those actions are left out. `PutBucketLifecycleConfiguration`: the entry lists `s3:PutLifecycleConfiguration`, `s3express:PutLifecycleConfiguration`; the actions table links `s3:PutLifecycleConfiguration` to https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutBucketLifecycleConfiguration.html; `s3express:PutLifecycleConfiguration` to https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutBucketLifecycleConfiguration.html, so those actions are not shown; added: `s3-outposts:PutLifecycleConfiguration`, which the actions table links to https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_PutBucketLifecycleConfiguration.html | `PutBucketPolicy`: the entry lists `s3:PutBucketPolicy`; the actions table links `s3:PutBucketPolicy` to https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutBucketPolicy.html, so that action is not shown; added: `s3-outposts:PutBucketPolicy`, which the actions table links to https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_PutBucketPolicy.html | `PutBucketReplication`: the entry lists `s3:PutReplicationConfiguration`, `iam:PassRole`; the actions table links `s3:PutReplicationConfiguration` to https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutBucketReplication.html, so that action is not shown; kept: `iam:PassRole`; added: `s3-outposts:PutReplicationConfiguration`, which the actions table links to https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_PutBucketReplication.html | `PutBucketTagging`: the entry lists `s3:PutBucketTagging`; the actions table links `s3:PutBucketTagging` to https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutBucketTagging.html, so that action is not shown; added: `s3-outposts:PutBucketTagging`, which the actions table links to https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_PutBucketTagging.html | `PutBucketVersioning`: the entry lists `s3:PutBucketVersioning`; the actions table links `s3:PutBucketVersioning` to https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutBucketVersioning.html, so that action is not shown; shown as "not listed" because no other action is documented for this operation | `PutPublicAccessBlock`: the entry lists `s3:PutBucketPublicAccessBlock`; the actions table links `s3:PutBucketPublicAccessBlock` to https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutPublicAccessBlock.html, so that action is not shown; added: `s3:PutAccountPublicAccessBlock`, which the actions table links to https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_PutPublicAccessBlock.html.
- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry does not list these actions, but their own entries in the actions table link to the operation's API Reference page. `ListRegionalBuckets`: `s3-outposts:ListRegionalBuckets` (linked to https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_ListRegionalBuckets.html) | `ListTagsForResource`: `s3express:ListTagsForResource` (linked to https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_ListTagsForResource.html) | `PutAccessPointPolicy`: `s3express:PutAccessPointPolicy` (linked to https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_PutAccessPointPolicy.html); `s3-outposts:PutAccessPointPolicy` (linked to https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_PutAccessPointPolicy.html) | `PutAccessPointScope`: `s3express:PutAccessPointScope` (linked to https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_PutAccessPointScope.html) | `TagResource`: `s3express:TagResource` (linked to https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_TagResource.html) | `UntagResource`: `s3express:UntagResource` (linked to https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_UntagResource.html).
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/s3control/2018-08-20/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Corrected from the official docs: the model documentation of `ListMultiRegionAccessPoints` says "The following actions are related to ListMultiRegionAccessPoint:"; the operation is `ListMultiRegionAccessPoints` (plural); the model has no operation `ListMultiRegionAccessPoint`, and the API Reference page repeats the model text. The Amazon S3 API Reference (ListMultiRegionAccessPoints) (https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_ListMultiRegionAccessPoints.html, retrieved 2026-12-02) states "Returns a list of the Multi-Region Access Points currently associated with the specified AWS account.". The table keeps the model text.
- Source inconsistency: the model documentation of `ListJobsResult.Jobs` says "The list of current jobs and jobs that have ended within the last 30 days."; the Amazon S3 User Guide (Listing jobs) (https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops-list-jobs.html, retrieved 2026-12-02) states "The list provides information about jobs that haven't yet finished, and jobs that finished within the last 90 days."; the operation documentation of `ListJobs` and the Amazon S3 API Reference for `ListJobs` say jobs that have ended within the last 90 days, and the User Guide states 90 days. The table keeps the model text.
- Source: https://docs.aws.amazon.com/cli/latest/reference/s3control/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
