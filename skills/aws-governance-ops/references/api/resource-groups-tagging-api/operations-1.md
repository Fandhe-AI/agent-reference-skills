---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/resource-groups-tagging-api/service/2017-01-26/resource-groups-tagging-api-2017-01-26.json
---

# AWS Resource Groups Tagging API operations (resource-groups-tagging-api)

## Signature / Usage

Operations of `resource-groups-tagging-api` (sdkId `Resource Groups Tagging API`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `DescribeReportCreation`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: ResourceGroupsTaggingAPI_20170126.DescribeReportCreation
```

## Options / Props

### `DescribeReportCreation`

- Describes the status of the `StartReportCreation` operation.<br>You can call this operation only from the organization's management account and from the us-east-1 Region.
- HTTP: `POST /` with `X-Amz-Target: ResourceGroupsTaggingAPI_20170126.DescribeReportCreation`
- CLI: `aws resourcegroupstaggingapi describe-report-creation`
- boto3: `describe_report_creation` (client `resourcegroupstaggingapi`)
- IAM actions: not listed in the Service Authorization Reference

Request (`DescribeReportCreationInput`):

(no members)

Response (`DescribeReportCreationOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Status` | string |  | Reports the status of the operation.<br>The operation status can be one of the following:<br>- `RUNNING` - Report creation is in progress.<br>- `SUCCEEDED` - Report creation is complete. You can open the report from the Amazon S3 bucket that you specified when you ran `StartReportCreation`.<br>- `FAILED` - Report creation timed out or the Amazon S3 bucket is not accessible.<br>- `NO REPORT` - No report was generated in the last 90 days. |
| `S3Location` | string |  | The path to the Amazon S3 bucket where the report was stored on creation. |
| `StartDate` | string |  | The date and time that the report was started. |
| `ErrorMessage` | string |  | Details of the common errors that all operations return. |

Errors: [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ThrottledException`](shapes-1.md#throttledexception)

### `GetComplianceSummary`

- Returns a table that shows counts of resources that are noncompliant with their tag policies.<br>For more information on tag policies, see [Tag Policies](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_tag-policies.html) in the Organizations User Guide.<br>You can call this operation only from the organization's management account and from the us-east-1 Region.<br>This operation supports pagination, where the response can be sent in multiple pages. You should check the `PaginationToken` response parameter to determine if there are additional results available to return. Repeat the query, passing the `PaginationToken` response parameter value as an input to the next request until you recieve a `null` value. A null value for `PaginationToken` indicates that there are no more results waiting to be returned.
- HTTP: `POST /` with `X-Amz-Target: ResourceGroupsTaggingAPI_20170126.GetComplianceSummary`
- CLI: `aws resourcegroupstaggingapi get-compliance-summary`
- boto3: `get_compliance_summary` (client `resourcegroupstaggingapi`)
- IAM actions: not listed in the Service Authorization Reference
- Paginated: inputToken `PaginationToken`, outputToken `PaginationToken`, items `SummaryList`, pageSize `MaxResults`

Request (`GetComplianceSummaryInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetIdFilters` | list<string> | no | length 1..100 | Specifies target identifiers (usually, specific account IDs) to limit the output by. If you use this parameter, the count of returned noncompliant resources includes only resources with the specified target IDs. |
| `RegionFilters` | list<string> | no | length 1..100 | Specifies a list of Amazon Web Services Regions to limit the output to. If you use this parameter, the count of returned noncompliant resources includes only resources in the specified Regions. |
| `ResourceTypeFilters` | list<string> | no |  | Specifies that you want the response to include information for only resources of the specified types. The format of each resource type is `service[:resourceType]`. For example, specifying a resource type of `ec2` returns all Amazon EC2 resources (which includes EC2 instances). Specifying a resource type of `ec2:instance` returns only EC2 instances.<br>The string for each service name and resource type is the same as that embedded in a resource's Amazon Resource Name (ARN). Consult the [Amazon Web Services General Reference](https://docs.aws.amazon.com/general/latest/gr/) for the following:<br>- For a list of service name strings, see [Amazon Web Services Service Namespaces](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html#genref-aws-service-namespaces).<br>- For resource type strings, see [Example ARNs](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html#arns-syntax).<br>- For more information about ARNs, see [Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html).<br>Note:<br>For the list of services whose resources you can tag using the Resource Groups Tagging API, see [Services that support the Resource Groups Tagging API](https://docs.aws.amazon.com/resourcegroupstagging/latest/APIReference/supported-services.html). If an Amazon Web Services service isn't listed on that page, you might still be able to tag that service's resources by using that service's native tagging operations instead of using Resource Groups Tagging API operations. All tagged resources, whether the tagging used the Resource Groups Tagging API or not, are returned by the `Get*` operation.<br>You can specify multiple resource types by using a comma separated array. The array can include up to 100 items. Note that the length constraint requirement applies to each resource type filter. |
| `TagKeyFilters` | list<string> | no | length 1..50 | Specifies that you want the response to include information for only resources that have tags with the specified tag keys. If you use this parameter, the count of returned noncompliant resources includes only resources that have the specified tag keys. |
| `GroupBy` | list<[GroupByAttribute](shapes-1.md#groupbyattribute)> | no |  | Specifies a list of attributes to group the counts of noncompliant resources by. If supplied, the counts are sorted by those attributes. |
| `MaxResults` | integer | no | range 1..1000 | Specifies the maximum number of results to be returned in each page. A query can return fewer than this maximum, even if there are more results still to return. You should always check the `PaginationToken` response value to see if there are more results. You can specify a minimum of 1 and a maximum value of 100. |
| `PaginationToken` | string | no | length 0..2048; pattern `^[\s\S]*$` | Specifies a `PaginationToken` response value from a previous request to indicate that you want the next page of results. Leave this parameter empty in your initial request. |

Response (`GetComplianceSummaryOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SummaryList` | list<[Summary](shapes-1.md#summary)> |  | A table that shows counts of noncompliant resources. |
| `PaginationToken` | string | length 0..2048; pattern `^[\s\S]*$` | A string that indicates that there is more data available than this response contains. To receive the next part of the response, specify this response value as the `PaginationToken` value in the request for the next page. |

Errors: [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ThrottledException`](shapes-1.md#throttledexception)

### `GetResources`

- Returns all the tagged or previously tagged resources that are located in the specified Amazon Web Services Region for the account.<br>Depending on what information you want returned, you can also specify the following:<br>- Filters that specify what tags and resource types you want returned. The response includes all tags that are associated with the requested resources.<br>- Information about compliance with the account's effective tag policy. For more information on tag policies, see [Tag Policies](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_tag-policies.html) in the Organizations User Guide.<br>This operation supports pagination, where the response can be sent in multiple pages. You should check the `PaginationToken` response parameter to determine if there are additional results available to return. Repeat the query, passing the `PaginationToken` response parameter value as an input to the next request until you recieve a `null` value. A null value for `PaginationToken` indicates that there are no more results waiting to be returned.<br>Note:<br>`GetResources` does not return untagged resources.<br>To find untagged resources in your account, use Amazon Web Services Resource Explorer with a query that uses `tag:none`. For more information, see [Search query syntax reference for Resource Explorer](https://docs.aws.amazon.com/resource-explorer/latest/userguide/using-search-query-syntax.html).
- HTTP: `POST /` with `X-Amz-Target: ResourceGroupsTaggingAPI_20170126.GetResources`
- CLI: `aws resourcegroupstaggingapi get-resources`
- boto3: `get_resources` (client `resourcegroupstaggingapi`)
- IAM actions: not listed in the Service Authorization Reference
- Paginated: inputToken `PaginationToken`, outputToken `PaginationToken`, items `ResourceTagMappingList`, pageSize `ResourcesPerPage`

Request (`GetResourcesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PaginationToken` | string | no | length 0..2048; pattern `^[\s\S]*$` | Specifies a `PaginationToken` response value from a previous request to indicate that you want the next page of results. Leave this parameter empty in your initial request. |
| `TagFilters` | list<[TagFilter](shapes-1.md#tagfilter)> | no | length 0..50 | Specifies a list of TagFilters (keys and values) to restrict the output to only those resources that have tags with the specified keys and, if included, the specified values. Each `TagFilter` must contain a key with values optional. A request can include up to 50 keys, and each key can include up to 20 values.<br>You can't specify both this parameter and the `ResourceArnList` parameter in the same request. If you do, you get an `Invalid Parameter` exception.<br>Note the following when deciding how to use TagFilters:<br>- If you don't specify a `TagFilter`, the response includes all resources that are currently tagged or ever had a tag. Resources that were previously tagged, but do not currently have tags, are shown with an empty tag set, like this: `"Tags": []`.<br>- If you specify more than one filter in a single request, the response returns only those resources that satisfy all filters.<br>- If you specify a filter that contains more than one value for a key, the response returns resources that match any of the specified values for that key.<br>- If you don't specify a value for a key, the response returns all resources that are tagged with that key, with any or no value.<br>For example, for the following filters: `filter1= {key1,{value1}}`, `filter2={key2,{value2,value3,value4}}`, `filter3= {key3}`:<br>- `GetResources({filter1})` returns resources tagged with `key1=value1`<br>- `GetResources({filter2})` returns resources tagged with `key2=value2` or `key2=value3` or `key2=value4`<br>- `GetResources({filter3})` returns resources tagged with any tag with the key `key3`, and with any or no value<br>- `GetResources({filter1,filter2,filter3})` returns resources tagged with `(key1=value1) and (key2=value2 or key2=value3 or key2=value4) and (key3, any or no value)` |
| `ResourcesPerPage` | integer | no |  | Specifies the maximum number of results to be returned in each page. A query can return fewer than this maximum, even if there are more results still to return. You should always check the `PaginationToken` response value to see if there are more results. You can specify a minimum of 1 and a maximum value of 100. |
| `TagsPerPage` | integer | no |  | Amazon Web Services recommends using `ResourcesPerPage` instead of this parameter.<br>A limit that restricts the number of tags (key and value pairs) returned by `GetResources` in paginated output. A resource with no tags is counted as having one tag (one key and value pair).<br>`GetResources` does not split a resource and its associated tags across pages. If the specified `TagsPerPage` would cause such a break, a `PaginationToken` is returned in place of the affected resource and its tags. Use that token in another request to get the remaining data. For example, if you specify a `TagsPerPage` of `100` and the account has 22 resources with 10 tags each (meaning that each resource has 10 key and value pairs), the output will consist of three pages. The first page displays the first 10 resources, each with its 10 tags. The second page displays the next 10 resources, each with its 10 tags. The third page displays the remaining 2 resources, each with its 10 tags.<br>You can set `TagsPerPage` to a minimum of 100 items up to a maximum of 500 items. |
| `ResourceTypeFilters` | list<string> | no |  | Specifies the resource types that you want included in the response. The format of each resource type is `service[:resourceType]`. For example, specifying a service of `ec2` returns all Amazon EC2 resources (which includes EC2 instances). Specifying a resource type of `ec2:instance` returns only EC2 instances.<br>You can't specify both this parameter and the `ResourceArnList` parameter in the same request. If you do, you get an `Invalid Parameter` exception.<br>The string for each service name and resource type is the same as that embedded in a resource's Amazon Resource Name (ARN).<br>Note:<br>For the list of services whose resources you can tag using the Resource Groups Tagging API, see [Services that support the Resource Groups Tagging API](https://docs.aws.amazon.com/resourcegroupstagging/latest/APIReference/supported-services.html). If an Amazon Web Services service isn't listed on that page, you might still be able to tag that service's resources by using that service's native tagging operations instead of using Resource Groups Tagging API operations. All tagged resources, whether the tagging used the Resource Groups Tagging API or not, are returned by the `Get*` operation.<br>You can specify multiple resource types by using an array. The array can include up to 100 items. Note that the length constraint requirement applies to each resource type filter. For example, the following string would limit the response to only Amazon EC2 instances, Amazon S3 buckets, or any Audit Manager resource:<br>`ec2:instance,s3:bucket,auditmanager` |
| `IncludeComplianceDetails` | boolean | no |  | Specifies whether to include details regarding the compliance with the effective tag policy. Set this to `true` to determine whether resources are compliant with the tag policy and to get details. |
| `ExcludeCompliantResources` | boolean | no |  | Specifies whether to exclude resources that are compliant with the tag policy. Set this to `true` if you are interested in retrieving information on noncompliant resources only.<br>You can use this parameter only if the `IncludeComplianceDetails` parameter is also set to `true`. |
| `ResourceARNList` | list<string> | no | length 1..100 | Specifies a list of ARNs of resources for which you want to retrieve tag data.<br>You can't specify both this parameter and the `ResourceTypeFilters` parameter in the same request. If you do, you get an `Invalid Parameter` exception.<br>You can't specify both this parameter and the `TagFilters` parameter in the same request. If you do, you get an `Invalid Parameter` exception.<br>You can't specify both this parameter and any of the pagination parameters (`ResourcesPerPage`, `TagsPerPage`, `PaginationToken`) in the same request. If you do, you get an `Invalid Parameter` exception.<br>If a resource specified by this parameter doesn't exist, it doesn't generate an error; it simply isn't included in the response.<br>An ARN (Amazon Resource Name) uniquely identifies a resource. For more information, see [Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference. |

Response (`GetResourcesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PaginationToken` | string | length 0..2048; pattern `^[\s\S]*$` | A string that indicates that there is more data available than this response contains. To receive the next part of the response, specify this response value as the `PaginationToken` value in the request for the next page. |
| `ResourceTagMappingList` | list<[ResourceTagMapping](shapes-1.md#resourcetagmapping)> |  | A list of resource ARNs and the tags (keys and values) associated with each. |

Errors: [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`PaginationTokenExpiredException`](shapes-1.md#paginationtokenexpiredexception), [`ThrottledException`](shapes-1.md#throttledexception)

### `GetTagKeys`

- Returns all tag keys currently in use in the specified Amazon Web Services Region for the calling account.<br>This operation supports pagination, where the response can be sent in multiple pages. You should check the `PaginationToken` response parameter to determine if there are additional results available to return. Repeat the query, passing the `PaginationToken` response parameter value as an input to the next request until you recieve a `null` value. A null value for `PaginationToken` indicates that there are no more results waiting to be returned.
- HTTP: `POST /` with `X-Amz-Target: ResourceGroupsTaggingAPI_20170126.GetTagKeys`
- CLI: `aws resourcegroupstaggingapi get-tag-keys`
- boto3: `get_tag_keys` (client `resourcegroupstaggingapi`)
- IAM actions: not listed in the Service Authorization Reference
- Paginated: inputToken `PaginationToken`, outputToken `PaginationToken`, items `TagKeys`

Request (`GetTagKeysInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PaginationToken` | string | no | length 0..2048; pattern `^[\s\S]*$` | Specifies a `PaginationToken` response value from a previous request to indicate that you want the next page of results. Leave this parameter empty in your initial request. |

Response (`GetTagKeysOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PaginationToken` | string | length 0..2048; pattern `^[\s\S]*$` | A string that indicates that there is more data available than this response contains. To receive the next part of the response, specify this response value as the `PaginationToken` value in the request for the next page. |
| `TagKeys` | list<string> |  | A list of all tag keys in the Amazon Web Services account. |

Errors: [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`PaginationTokenExpiredException`](shapes-1.md#paginationtokenexpiredexception), [`ThrottledException`](shapes-1.md#throttledexception)

### `GetTagValues`

- Returns all tag values for the specified key that are used in the specified Amazon Web Services Region for the calling account.<br>This operation supports pagination, where the response can be sent in multiple pages. You should check the `PaginationToken` response parameter to determine if there are additional results available to return. Repeat the query, passing the `PaginationToken` response parameter value as an input to the next request until you recieve a `null` value. A null value for `PaginationToken` indicates that there are no more results waiting to be returned.
- HTTP: `POST /` with `X-Amz-Target: ResourceGroupsTaggingAPI_20170126.GetTagValues`
- CLI: `aws resourcegroupstaggingapi get-tag-values`
- boto3: `get_tag_values` (client `resourcegroupstaggingapi`)
- IAM actions: not listed in the Service Authorization Reference
- Paginated: inputToken `PaginationToken`, outputToken `PaginationToken`, items `TagValues`

Request (`GetTagValuesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PaginationToken` | string | no | length 0..2048; pattern `^[\s\S]*$` | Specifies a `PaginationToken` response value from a previous request to indicate that you want the next page of results. Leave this parameter empty in your initial request. |
| `Key` | string | yes | length 1..128; pattern `^[\s\S]*$` | Specifies the tag key for which you want to list all existing values that are currently used in the specified Amazon Web Services Region for the calling account. |

Response (`GetTagValuesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PaginationToken` | string | length 0..2048; pattern `^[\s\S]*$` | A string that indicates that there is more data available than this response contains. To receive the next part of the response, specify this response value as the `PaginationToken` value in the request for the next page. |
| `TagValues` | list<string> |  | A list of all tag values for the specified key currently used in the specified Amazon Web Services Region for the calling account. |

Errors: [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`PaginationTokenExpiredException`](shapes-1.md#paginationtokenexpiredexception), [`ThrottledException`](shapes-1.md#throttledexception)

### `ListRequiredTags`

- Lists the required tags for supported resource types in an Amazon Web Services account.
- HTTP: `POST /` with `X-Amz-Target: ResourceGroupsTaggingAPI_20170126.ListRequiredTags`
- CLI: `aws resourcegroupstaggingapi list-required-tags`
- boto3: `list_required_tags` (client `resourcegroupstaggingapi`)
- IAM actions: not listed in the Service Authorization Reference
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `RequiredTags`, pageSize `MaxResults`

Request (`ListRequiredTagsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 0..2048; pattern `^[\s\S]*$` | A token for requesting another page of required tags if the `NextToken` response element indicates that more required tags are available. Use the value of the returned `NextToken` element in your request until the token comes back as null. Pass null if this is the first call. |
| `MaxResults` | integer | no | range 1..200 | The maximum number of required tags. |

Response (`ListRequiredTagsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RequiredTags` | list<[RequiredTag](shapes-1.md#requiredtag)> |  | The required tags. |
| `NextToken` | string | length 0..2048; pattern `^[\s\S]*$` | A token for requesting another page of required tags if the `NextToken` response element indicates that more required tags are available. Use the value of the returned `NextToken` element in your request until the token comes back as null. Pass null if this is the first call. |

Errors: [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`PaginationTokenExpiredException`](shapes-1.md#paginationtokenexpiredexception), [`ThrottledException`](shapes-1.md#throttledexception)

### `StartReportCreation`

- Generates a report that lists all tagged resources in the accounts across your organization and tells whether each resource is compliant with the effective tag policy. Compliance data is refreshed daily. The report is generated asynchronously.<br>The generated report is saved to the following location:<br>`s3://amzn-s3-demo-bucket/AwsTagPolicies/o-exampleorgid/YYYY-MM-ddTHH:mm:ssZ/report.csv`<br>For more information about evaluating resource compliance with tag policies, including the required permissions, review [Permissions for evaluating organization-wide compliance](https://docs.aws.amazon.com/tag-editor/latest/userguide/tag-policies-orgs.html#tag-policies-permissions-org) in the Tagging Amazon Web Services Resources and Tag Editor user guide.<br>You can call this operation only from the organization's management account and from the us-east-1 Region.<br>If the account associated with the identity used to call `StartReportCreation` is different from the account that owns the Amazon S3 bucket, there must be a bucket policy attached to the bucket to provide access. For more information, review [Amazon S3 bucket policy for report storage](https://docs.aws.amazon.com/tag-editor/latest/userguide/tag-policies-orgs.html#bucket-policy) in the Tagging Amazon Web Services Resources and Tag Editor user guide.
- HTTP: `POST /` with `X-Amz-Target: ResourceGroupsTaggingAPI_20170126.StartReportCreation`
- CLI: `aws resourcegroupstaggingapi start-report-creation`
- boto3: `start_report_creation` (client `resourcegroupstaggingapi`)
- IAM actions: not listed in the Service Authorization Reference

Request (`StartReportCreationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Bucket` | string | yes | length 3..63; pattern `^[a-z0-9.-]*$` | The name of the Amazon S3 bucket where the report will be stored; for example:<br>`amzn-s3-demo-bucket`<br>For more information on S3 bucket requirements, including an example bucket policy, see the example Amazon S3 bucket policy on this page. |

Response (`StartReportCreationOutput`):

(no members)

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ThrottledException`](shapes-1.md#throttledexception)

### `TagResources`

- Applies one or more tags to the specified resources. Note the following:<br>- Not all resources can have tags. For a list of services with resources that support tagging using this operation, see [Services that support the Resource Groups Tagging API](https://docs.aws.amazon.com/resourcegroupstagging/latest/APIReference/supported-services.html). If the resource doesn't yet support this operation, the resource's service might support tagging using its own API operations. For more information, refer to the documentation for that service.<br>- Each resource can have up to 50 tags. For other limits, see [Tag Naming and Usage Conventions](https://docs.aws.amazon.com/general/latest/gr/aws_tagging.html#tag-conventions) in the Amazon Web Services General Reference.<br>- You can only tag resources that are located in the specified Amazon Web Services Region for the Amazon Web Services account.<br>- To add tags to a resource, you need the necessary permissions for the service that the resource belongs to as well as permissions for adding tags. For more information, see the documentation for each service.<br>- When you use the [Amazon Web Services Resource Groups Tagging API](https://docs.aws.amazon.com/resourcegroupstagging/latest/APIReference/overview.html) to update tags for Amazon Web Services CloudFormation stack sets, Amazon Web Services calls the [Amazon Web Services CloudFormation `UpdateStack`](https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_UpdateStack.html) operation. This operation may initiate additional resource property updates in addition to the desired tag updates. To avoid unexpected resource updates, Amazon Web Services recommends that you only apply or update tags to your CloudFormation stack sets using Amazon Web Services CloudFormation.<br>Important:<br>Do not store personally identifiable information (PII) or other confidential or sensitive information in tags. We use tags to provide you with billing and administration services. Tags are not intended to be used for private or sensitive data.<br>Minimum permissions<br>In addition to the `tag:TagResources` permission required by this operation, you must also have the tagging permission defined by the service that created the resource. For example, to tag an Amazon EC2 instance using the `TagResources` operation, you must have both of the following permissions:<br>- `tag:TagResources`<br>- `ec2:CreateTags`<br>Note:<br>In addition, some services might have specific requirements for tagging some types of resources. For example, to tag an Amazon S3 bucket, you must also have the `s3:GetBucketTagging` permission. If the expected minimum permissions don't work, check the documentation for that service's tagging APIs for more information.
- HTTP: `POST /` with `X-Amz-Target: ResourceGroupsTaggingAPI_20170126.TagResources`
- CLI: `aws resourcegroupstaggingapi tag-resources`
- boto3: `tag_resources` (client `resourcegroupstaggingapi`)
- IAM actions: not listed in the Service Authorization Reference
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `tag:TagResources`, `ec2:CreateTags`, `s3:GetBucketTagging`

Request (`TagResourcesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARNList` | list<string> | yes | length 1..20 | Specifies the list of ARNs of the resources that you want to apply tags to.<br>An ARN (Amazon Resource Name) uniquely identifies a resource. For more information, see [Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference. |
| `Tags` | map<string, string> | yes | length 1..50 | Specifies a list of tags that you want to add to the specified resources. A tag consists of a key and a value that you define. |

Response (`TagResourcesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FailedResourcesMap` | map<string, [FailureInfo](shapes-1.md#failureinfo)> |  | A map containing a key-value pair for each failed item that couldn't be tagged. The key is the ARN of the failed resource. The value is a `FailureInfo` object that contains an error code, a status code, and an error message. If there are no errors, the `FailedResourcesMap` is empty. |

Errors: [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ThrottledException`](shapes-1.md#throttledexception)

### `UntagResources`

- Removes the specified tags from the specified resources. When you specify a tag key, the action removes both that key and its associated value. The operation succeeds even if you attempt to remove tags from a resource that were already removed. Note the following:<br>- To remove tags from a resource, you need the necessary permissions for the service that the resource belongs to as well as permissions for removing tags. For more information, see the documentation for the service whose resource you want to untag.<br>- You can only tag resources that are located in the specified Amazon Web Services Region for the calling Amazon Web Services account.<br>Minimum permissions<br>In addition to the `tag:UntagResources` permission required by this operation, you must also have the remove tags permission defined by the service that created the resource. For example, to remove the tags from an Amazon EC2 instance using the `UntagResources` operation, you must have both of the following permissions:<br>- `tag:UntagResources`<br>- `ec2:DeleteTags`<br>Note:<br>In addition, some services might have specific requirements for untagging some types of resources. For example, to untag Amazon Web Services Glue Connection, you must also have the `glue:GetConnection` permission. If the expected minimum permissions don't work, check the documentation for that service's tagging APIs for more information.
- HTTP: `POST /` with `X-Amz-Target: ResourceGroupsTaggingAPI_20170126.UntagResources`
- CLI: `aws resourcegroupstaggingapi untag-resources`
- boto3: `untag_resources` (client `resourcegroupstaggingapi`)
- IAM actions: not listed in the Service Authorization Reference
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `tag:UntagResources`, `ec2:DeleteTags`, `glue:GetConnection`

Request (`UntagResourcesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARNList` | list<string> | yes | length 1..20 | Specifies a list of ARNs of the resources that you want to remove tags from.<br>An ARN (Amazon Resource Name) uniquely identifies a resource. For more information, see [Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference. |
| `TagKeys` | list<string> | yes | length 1..50 | Specifies a list of tag keys that you want to remove from the specified resources. |

Response (`UntagResourcesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FailedResourcesMap` | map<string, [FailureInfo](shapes-1.md#failureinfo)> |  | A map containing a key-value pair for each failed item that couldn't be untagged. The key is the ARN of the failed resource. The value is a `FailureInfo` object that contains an error code, a status code, and an error message. If there are no errors, the `FailedResourcesMap` is empty. |

Errors: [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ThrottledException`](shapes-1.md#throttledexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/resource-groups-tagging-api/service/2017-01-26/resource-groups-tagging-api-2017-01-26.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/reference_policies_actions-resources-contextkeys.html (no section maps operations of this service) (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation. "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/resourcegroupstaggingapi/2017-01-26/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published (counts for the whole service): the Service Authorization Reference JSON maps 9 operation(s) of this service to IAM actions that the documentation does not map (shown as "not listed"). The JSON states no license, so it is used only for a local cross-check and nothing from it is shown.
- Source: https://docs.aws.amazon.com/cli/latest/reference/resourcegroupstaggingapi/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
