---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/oam/service/2022-06-10/oam-2022-06-10.json
---

# CloudWatch Observability Access Manager operations (oam)

## Signature / Usage

Operations of `oam` (sdkId `OAM`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CreateLink`, built from the `smithy.api#http` trait; no values or body.

```http
POST /CreateLink HTTP/1.1
```

## Options / Props

### `CreateLink`

- Creates a link between a source account and a sink that you have created in a monitoring account. After the link is created, data is sent from the source account to the monitoring account. When you create a link, you can optionally specify filters that specify which metric namespaces and which log groups are shared from the source account to the monitoring account.<br>Before you create a link, you must create a sink in the monitoring account and create a sink policy in that account. The sink policy must permit the source account to link to it. You can grant permission to source accounts by granting permission to an entire organization or to individual accounts.<br>For more information, see [CreateSink](https://docs.aws.amazon.com/OAM/latest/APIReference/API_CreateSink.html) and [PutSinkPolicy](https://docs.aws.amazon.com/OAM/latest/APIReference/API_PutSinkPolicy.html).<br>Each monitoring account can be linked to as many as 100,000 source accounts.<br>Each source account can be linked to as many as five monitoring accounts.
- HTTP: `POST /CreateLink`
- CLI: `aws oam create-link`
- boto3: `create_link` (client `oam`)
- IAM actions: `oam:CreateLink`, `oam:TagResource`, `application-signals:Link`, `applicationinsights:Link`, `cloudwatch:Link`, `internetmonitor:Link`, `logs:Link`, `xray:Link`

Request (`CreateLinkInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `LabelTemplate` | string | body | yes | length 1..64 | Specify a friendly human-readable name to use to identify this source account when you are viewing data from it in the monitoring account.<br>You can use a custom label or use the following variables:<br>- `$AccountName` is the name of the account<br>- `$AccountEmail` is the globally unique email address of the account<br>- `$AccountEmailNoDomain` is the email address of the account without the domain name<br>Note:<br>In the Amazon Web Services GovCloud (US-East) and Amazon Web Services GovCloud (US-West) Regions, the only supported option is to use custom labels, and the `$AccountName`, `$AccountEmail`, and `$AccountEmailNoDomain` variables all resolve as account-id instead of the specified variable. |
| `ResourceTypes` | list<[ResourceType](shapes-1.md#resourcetype)> | body | yes | length 1..50 | An array of strings that define which types of data that the source account shares with the monitoring account. |
| `SinkIdentifier` | string | body | yes | pattern `^[a-zA-Z0-9][a-zA-Z0-9_:\.\-\/]{0,2047}$` | The ARN of the sink to use to create this link. You can use [ListSinks](https://docs.aws.amazon.com/OAM/latest/APIReference/API_ListSinks.html) to find the ARNs of sinks.<br>For more information about sinks, see [CreateSink](https://docs.aws.amazon.com/OAM/latest/APIReference/API_CreateSink.html). |
| `Tags` | map<string, string> | body | no | length 0..50 | Assigns one or more tags (key-value pairs) to the link.<br>Tags can help you organize and categorize your resources. You can also use them to scope user permissions by granting a user permission to access or change only resources with certain tag values.<br>For more information about using tags to control access, see [Controlling access to Amazon Web Services resources using tags](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_tags.html). |
| `LinkConfiguration` | [LinkConfiguration](shapes-1.md#linkconfiguration) | body | no |  | Use this structure to optionally create filters that specify that only some metric namespaces or log groups are to be shared from the source account to the monitoring account. |

Response (`CreateLinkOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The ARN of the link that is newly created. |
| `Id` | string | body |  | The random ID string that Amazon Web Services generated as part of the link ARN. |
| `Label` | string | body |  | The label that you assigned to this link. If the `labelTemplate` includes variables, this field displays the variables resolved to their actual values. |
| `LabelTemplate` | string | body |  | The exact label template that you specified, with the variables not resolved. |
| `ResourceTypes` | list<string> | body |  | The resource types supported by this link. |
| `SinkArn` | string | body |  | The ARN of the sink that is used for this link. |
| `Tags` | map<string, string> | body |  | The tags assigned to the link. |
| `LinkConfiguration` | [LinkConfiguration](shapes-1.md#linkconfiguration) | body |  | This structure includes filters that specify which metric namespaces and which log groups are shared from the source account to the monitoring account. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServiceFault`](shapes-1.md#internalservicefault), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`MissingRequiredParameterException`](shapes-1.md#missingrequiredparameterexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception)

### `CreateSink`

- Use this to create a sink in the current account, so that it can be used as a monitoring account in CloudWatch cross-account observability. A sink is a resource that represents an attachment point in a monitoring account. Source accounts can link to the sink to send observability data.<br>After you create a sink, you must create a sink policy that allows source accounts to attach to it. For more information, see [PutSinkPolicy](https://docs.aws.amazon.com/OAM/latest/APIReference/API_PutSinkPolicy.html).<br>Each account can contain one sink per Region. If you delete a sink, you can then create a new one in that Region.
- HTTP: `POST /CreateSink`
- CLI: `aws oam create-sink`
- boto3: `create_sink` (client `oam`)
- IAM actions: `oam:CreateSink`, `oam:TagResource`

Request (`CreateSinkInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | body | yes | pattern `^[a-zA-Z0-9_\.\-]{1,255}$` | A name for the sink. |
| `Tags` | map<string, string> | body | no | length 0..50 | Assigns one or more tags (key-value pairs) to the link.<br>Tags can help you organize and categorize your resources. You can also use them to scope user permissions by granting a user permission to access or change only resources with certain tag values.<br>For more information about using tags to control access, see [Controlling access to Amazon Web Services resources using tags](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_tags.html). |

Response (`CreateSinkOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The ARN of the sink that is newly created. |
| `Id` | string | body |  | The random ID string that Amazon Web Services generated as part of the sink ARN. |
| `Name` | string | body |  | The name of the sink. |
| `Tags` | map<string, string> | body |  | The tags assigned to the sink. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServiceFault`](shapes-1.md#internalservicefault), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`MissingRequiredParameterException`](shapes-1.md#missingrequiredparameterexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception)

### `DeleteLink`

- Deletes a link between a monitoring account sink and a source account. You must run this operation in the source account.
- HTTP: `POST /DeleteLink`
- CLI: `aws oam delete-link`
- boto3: `delete_link` (client `oam`)
- IAM actions: `oam:DeleteLink`

Request (`DeleteLinkInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Identifier` | string | body | yes | pattern `^[a-zA-Z0-9][a-zA-Z0-9_:\.\-\/]{0,2047}$` | The ARN of the link to delete. |

Response (`DeleteLinkOutput`):

(no members)

Errors: [`InternalServiceFault`](shapes-1.md#internalservicefault), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`MissingRequiredParameterException`](shapes-1.md#missingrequiredparameterexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteSink`

- Deletes a sink. You must delete all links to a sink before you can delete that sink.
- HTTP: `POST /DeleteSink`
- CLI: `aws oam delete-sink`
- boto3: `delete_sink` (client `oam`)
- IAM actions: `oam:DeleteSink`

Request (`DeleteSinkInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Identifier` | string | body | yes | pattern `^[a-zA-Z0-9][a-zA-Z0-9_:\.\-\/]{0,2047}$` | The ARN of the sink to delete. |

Response (`DeleteSinkOutput`):

(no members)

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServiceFault`](shapes-1.md#internalservicefault), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`MissingRequiredParameterException`](shapes-1.md#missingrequiredparameterexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetLink`

- Returns complete information about one link.<br>To use this operation, provide the link ARN. To retrieve a list of link ARNs, use [ListLinks](https://docs.aws.amazon.com/OAM/latest/APIReference/API_ListLinks.html).
- HTTP: `POST /GetLink`
- CLI: `aws oam get-link`
- boto3: `get_link` (client `oam`)
- IAM actions: `oam:GetLink`
- Read-only

Request (`GetLinkInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Identifier` | string | body | yes | pattern `^[a-zA-Z0-9][a-zA-Z0-9_:\.\-\/]{0,2047}$` | The ARN of the link to retrieve information for. |
| `IncludeTags` | boolean | body | no |  | Specifies whether to include the tags associated with the link in the response. When `IncludeTags` is set to `true` and the caller has the required permission, `oam:ListTagsForResource`, the API will return the tags for the specified resource. If the caller doesn't have the required permission, `oam:ListTagsForResource`, the API will raise an exception.<br>The default value is `false`. |

Response (`GetLinkOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The ARN of the link. |
| `Id` | string | body |  | The random ID string that Amazon Web Services generated as part of the link ARN. |
| `Label` | string | body |  | The label that you assigned to this link, with the variables resolved to their actual values. |
| `LabelTemplate` | string | body |  | The exact label template that was specified when the link was created, with the template variables not resolved. |
| `ResourceTypes` | list<string> | body |  | The resource types supported by this link. |
| `SinkArn` | string | body |  | The ARN of the sink that is used for this link. |
| `Tags` | map<string, string> | body |  | The tags assigned to the link. |
| `LinkConfiguration` | [LinkConfiguration](shapes-1.md#linkconfiguration) | body |  | This structure includes filters that specify which metric namespaces and which log groups are shared from the source account to the monitoring account. |

Errors: [`InternalServiceFault`](shapes-1.md#internalservicefault), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`MissingRequiredParameterException`](shapes-1.md#missingrequiredparameterexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetSink`

- Returns complete information about one monitoring account sink.<br>To use this operation, provide the sink ARN. To retrieve a list of sink ARNs, use [ListSinks](https://docs.aws.amazon.com/OAM/latest/APIReference/API_ListSinks.html).
- HTTP: `POST /GetSink`
- CLI: `aws oam get-sink`
- boto3: `get_sink` (client `oam`)
- IAM actions: `oam:GetSink`
- Read-only

Request (`GetSinkInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Identifier` | string | body | yes | pattern `^[a-zA-Z0-9][a-zA-Z0-9_:\.\-\/]{0,2047}$` | The ARN of the sink to retrieve information for. |
| `IncludeTags` | boolean | body | no |  | Specifies whether to include the tags associated with the sink in the response. When `IncludeTags` is set to `true` and the caller has the required permission, `oam:ListTagsForResource`, the API will return the tags for the specified resource. If the caller doesn't have the required permission, `oam:ListTagsForResource`, the API will raise an exception.<br>The default value is `false`. |

Response (`GetSinkOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The ARN of the sink. |
| `Id` | string | body |  | The random ID string that Amazon Web Services generated as part of the sink ARN. |
| `Name` | string | body |  | The name of the sink. |
| `Tags` | map<string, string> | body |  | The tags assigned to the sink. |

Errors: [`InternalServiceFault`](shapes-1.md#internalservicefault), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`MissingRequiredParameterException`](shapes-1.md#missingrequiredparameterexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetSinkPolicy`

- Returns the current sink policy attached to this sink. The sink policy specifies what accounts can attach to this sink as source accounts, and what types of data they can share.
- HTTP: `POST /GetSinkPolicy`
- CLI: `aws oam get-sink-policy`
- boto3: `get_sink_policy` (client `oam`)
- IAM actions: `oam:GetSinkPolicy`
- Read-only

Request (`GetSinkPolicyInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SinkIdentifier` | string | body | yes | pattern `^[a-zA-Z0-9][a-zA-Z0-9_:\.\-\/]{0,2047}$` | The ARN of the sink to retrieve the policy of. |

Response (`GetSinkPolicyOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `SinkArn` | string | body |  | The ARN of the sink. |
| `SinkId` | string | body |  | The random ID string that Amazon Web Services generated as part of the sink ARN. |
| `Policy` | string | body |  | The policy that you specified, in JSON format. |

Errors: [`InternalServiceFault`](shapes-1.md#internalservicefault), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`MissingRequiredParameterException`](shapes-1.md#missingrequiredparameterexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListAttachedLinks`

- Returns a list of source account links that are linked to this monitoring account sink.<br>To use this operation, provide the sink ARN. To retrieve a list of sink ARNs, use [ListSinks](https://docs.aws.amazon.com/OAM/latest/APIReference/API_ListSinks.html).<br>To find a list of links for one source account, use [ListLinks](https://docs.aws.amazon.com/OAM/latest/APIReference/API_ListLinks.html).
- HTTP: `POST /ListAttachedLinks`
- CLI: `aws oam list-attached-links`
- boto3: `list_attached_links` (client `oam`)
- IAM actions: `oam:ListAttachedLinks`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `Items`
- Read-only

Request (`ListAttachedLinksInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | body | no | range 1..1000 | Limits the number of returned links to the specified number. |
| `NextToken` | string | body | no |  | The token for the next set of items to return. You received this token from a previous call. |
| `SinkIdentifier` | string | body | yes | pattern `^[a-zA-Z0-9][a-zA-Z0-9_:\.\-\/]{0,2047}$` | The ARN of the sink that you want to retrieve links for. |

Response (`ListAttachedLinksOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Items` | list<[ListAttachedLinksItem](shapes-1.md#listattachedlinksitem)> | body |  | An array of structures that contain the information about the attached links. |
| `NextToken` | string | body |  | The token to use when requesting the next set of links. |

Errors: [`InternalServiceFault`](shapes-1.md#internalservicefault), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`MissingRequiredParameterException`](shapes-1.md#missingrequiredparameterexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListLinks`

- Use this operation in a source account to return a list of links to monitoring account sinks that this source account has.<br>To find a list of links for one monitoring account sink, use [ListAttachedLinks](https://docs.aws.amazon.com/OAM/latest/APIReference/API_ListAttachedLinks.html) from within the monitoring account.
- HTTP: `POST /ListLinks`
- CLI: `aws oam list-links`
- boto3: `list_links` (client `oam`)
- IAM actions: `oam:ListLinks`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `Items`
- Read-only

Request (`ListLinksInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | body | no | range 1..5 | Limits the number of returned links to the specified number. |
| `NextToken` | string | body | no |  | The token for the next set of items to return. You received this token from a previous call. |

Response (`ListLinksOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Items` | list<[ListLinksItem](shapes-1.md#listlinksitem)> | body |  | An array of structures that contain the information about the returned links. |
| `NextToken` | string | body |  | The token to use when requesting the next set of links. |

Errors: [`InternalServiceFault`](shapes-1.md#internalservicefault), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListSinks`

- Use this operation in a monitoring account to return the list of sinks created in that account.
- HTTP: `POST /ListSinks`
- CLI: `aws oam list-sinks`
- boto3: `list_sinks` (client `oam`)
- IAM actions: `oam:ListSinks`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `Items`
- Read-only

Request (`ListSinksInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | body | no | range 1..100 | Limits the number of returned links to the specified number. |
| `NextToken` | string | body | no |  | The token for the next set of items to return. You received this token from a previous call. |

Response (`ListSinksOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Items` | list<[ListSinksItem](shapes-1.md#listsinksitem)> | body |  | An array of structures that contain the information about the returned sinks. |
| `NextToken` | string | body |  | The token to use when requesting the next set of sinks. |

Errors: [`InternalServiceFault`](shapes-1.md#internalservicefault), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListTagsForResource`

- Displays the tags associated with a resource. Both sinks and links support tagging.
- HTTP: `GET /tags/{ResourceArn}` (success 200)
- CLI: `aws oam list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `oam`)
- IAM actions: `oam:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | pattern `^arn:(\w\|-)+:oam:.+:.+:.+` | The ARN of the resource that you want to view tags for.<br>The ARN format of a sink is `arn:aws:oam:Region:account-id:sink/sink-id`<br>The ARN format of a link is `arn:aws:oam:Region:account-id:link/link-id`<br>For more information about ARN format, see [CloudWatch Logs resources and operations](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/iam-access-control-overview-cwl.html).<br>Important:<br>Unlike tagging permissions in other Amazon Web Services services, to retrieve the list of tags for links or sinks you must have the `oam:RequestTag` permission. The `aws:ReguestTag` permission does not allow you to tag and untag links and sinks. |

Response (`ListTagsForResourceOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Tags` | map<string, string> | body |  | The list of tags associated with the requested resource.> |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `PutSinkPolicy`

- Creates or updates the resource policy that grants permissions to source accounts to link to the monitoring account sink. When you create a sink policy, you can grant permissions to all accounts in an organization or to individual accounts.<br>You can also use a sink policy to limit the types of data that is shared. The six types of services with their respective resource types that you can allow or deny are:<br>- Metrics - Specify with `AWS::CloudWatch::Metric`<br>- Log groups - Specify with `AWS::Logs::LogGroup`<br>- Traces - Specify with `AWS::XRay::Trace`<br>- Application Insights - Applications - Specify with `AWS::ApplicationInsights::Application`<br>- Internet Monitor - Specify with `AWS::InternetMonitor::Monitor`<br>- Application Signals - Specify with `AWS::ApplicationSignals::Service` and `AWS::ApplicationSignals::ServiceLevelObjective`<br>See the examples in this section to see how to specify permitted source accounts and data types.
- HTTP: `POST /PutSinkPolicy`
- CLI: `aws oam put-sink-policy`
- boto3: `put_sink_policy` (client `oam`)
- IAM actions: `oam:PutSinkPolicy`

Request (`PutSinkPolicyInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SinkIdentifier` | string | body | yes | pattern `^[a-zA-Z0-9][a-zA-Z0-9_:\.\-\/]{0,2047}$` | The ARN of the sink to attach this policy to. |
| `Policy` | string | body | yes |  | The JSON policy to use. If you are updating an existing policy, the entire existing policy is replaced by what you specify here.<br>The policy must be in JSON string format with quotation marks escaped and no newlines.<br>For examples of different types of policies, see the Examples section on this page. |

Response (`PutSinkPolicyOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `SinkArn` | string | body |  | The ARN of the sink. |
| `SinkId` | string | body |  | The random ID string that Amazon Web Services generated as part of the sink ARN. |
| `Policy` | string | body |  | The policy that you specified. |

Errors: [`InternalServiceFault`](shapes-1.md#internalservicefault), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`MissingRequiredParameterException`](shapes-1.md#missingrequiredparameterexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `TagResource`

- Assigns one or more tags (key-value pairs) to the specified resource. Both sinks and links can be tagged.<br>Tags can help you organize and categorize your resources. You can also use them to scope user permissions by granting a user permission to access or change only resources with certain tag values.<br>Tags don't have any semantic meaning to Amazon Web Services and are interpreted strictly as strings of characters.<br>You can use the `TagResource` action with a resource that already has tags. If you specify a new tag key for the alarm, this tag is appended to the list of tags associated with the alarm. If you specify a tag key that is already associated with the alarm, the new tag value that you specify replaces the previous value for that tag.<br>You can associate as many as 50 tags with a resource.<br>Important:<br>Unlike tagging permissions in other Amazon Web Services services, to tag or untag links and sinks you must have the `oam:ResourceTag` permission. The `iam:ResourceTag` permission does not allow you to tag and untag links and sinks.
- HTTP: `PUT /tags/{ResourceArn}` (success 200)
- CLI: `aws oam tag-resource`
- boto3: `tag_resource` (client `oam`)
- IAM actions: `oam:TagResource`

Request (`TagResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | pattern `^arn:(\w\|-)+:oam:.+:.+:.+` | The ARN of the resource that you're adding tags to.<br>The ARN format of a sink is `arn:aws:oam:Region:account-id:sink/sink-id`<br>The ARN format of a link is `arn:aws:oam:Region:account-id:link/link-id`<br>For more information about ARN format, see [CloudWatch Logs resources and operations](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/iam-access-control-overview-cwl.html). |
| `Tags` | map<string, string> | body | yes | length 0..50 | The list of key-value pairs to associate with the resource. |

Response (`TagResourceOutput`):

(no members)

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyTagsException`](shapes-1.md#toomanytagsexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Removes one or more tags from the specified resource.<br>Important:<br>Unlike tagging permissions in other Amazon Web Services services, to tag or untag links and sinks you must have the `oam:ResourceTag` permission. The `iam:TagResource` permission does not allow you to tag and untag links and sinks.
- HTTP: `DELETE /tags/{ResourceArn}` (success 200)
- CLI: `aws oam untag-resource`
- boto3: `untag_resource` (client `oam`)
- IAM actions: `oam:UntagResource`

Request (`UntagResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | pattern `^arn:(\w\|-)+:oam:.+:.+:.+` | The ARN of the resource that you're removing tags from.<br>The ARN format of a sink is `arn:aws:oam:Region:account-id:sink/sink-id`<br>The ARN format of a link is `arn:aws:oam:Region:account-id:link/link-id`<br>For more information about ARN format, see [CloudWatch Logs resources and operations](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/iam-access-control-overview-cwl.html). |
| `TagKeys` | list<string> | query `tagKeys` | yes |  | The list of tag keys to remove from the resource. |

Response (`UntagResourceOutput`):

(no members)

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateLink`

- Use this operation to change what types of data are shared from a source account to its linked monitoring account sink. You can't change the sink or change the monitoring account with this operation.<br>When you update a link, you can optionally specify filters that specify which metric namespaces and which log groups are shared from the source account to the monitoring account.<br>To update the list of tags associated with the sink, use [TagResource](https://docs.aws.amazon.com/OAM/latest/APIReference/API_TagResource.html).
- HTTP: `POST /UpdateLink`
- CLI: `aws oam update-link`
- boto3: `update_link` (client `oam`)
- IAM actions: `oam:UpdateLink`, `application-signals:Link`, `applicationinsights:Link`, `cloudwatch:Link`, `internetmonitor:Link`, `logs:Link`, `xray:Link`

Request (`UpdateLinkInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Identifier` | string | body | yes | pattern `^[a-zA-Z0-9][a-zA-Z0-9_:\.\-\/]{0,2047}$` | The ARN of the link that you want to update. |
| `ResourceTypes` | list<[ResourceType](shapes-1.md#resourcetype)> | body | yes | length 1..50 | An array of strings that define which types of data that the source account will send to the monitoring account.<br>Your input here replaces the current set of data types that are shared. |
| `LinkConfiguration` | [LinkConfiguration](shapes-1.md#linkconfiguration) | body | no |  | Use this structure to filter which metric namespaces and which log groups are to be shared from the source account to the monitoring account. |
| `IncludeTags` | boolean | body | no |  | Specifies whether to include the tags associated with the link in the response after the update operation. When `IncludeTags` is set to `true` and the caller has the required permission, `oam:ListTagsForResource`, the API will return the tags for the specified resource. If the caller doesn't have the required permission, `oam:ListTagsForResource`, the API will raise an exception.<br>The default value is `false`. |

Response (`UpdateLinkOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body |  | The ARN of the link that you have updated. |
| `Id` | string | body |  | The random ID string that Amazon Web Services generated as part of the sink ARN. |
| `Label` | string | body |  | The label assigned to this link, with the variables resolved to their actual values. |
| `LabelTemplate` | string | body | length 1..64 | The exact label template that was specified when the link was created, with the template variables not resolved. |
| `ResourceTypes` | list<string> | body |  | The resource types now supported by this link. |
| `SinkArn` | string | body |  | The ARN of the sink that is used for this link. |
| `Tags` | map<string, string> | body |  | The tags assigned to the link. |
| `LinkConfiguration` | [LinkConfiguration](shapes-1.md#linkconfiguration) | body |  | This structure includes filters that specify which metric namespaces and which log groups are shared from the source account to the monitoring account. |

Errors: [`InternalServiceFault`](shapes-1.md#internalservicefault), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`MissingRequiredParameterException`](shapes-1.md#missingrequiredparameterexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

## Notes

- Corrected from the official docs: the source says "to retrieve the list of tags for links or sinks you must have the `oam:RequestTag` permission" (`ListTagsForResource`, member `ResourceArn`) and "to tag or untag links and sinks you must have the `oam:ResourceTag` permission" (`TagResource`, `UntagResource`); https://docs.aws.amazon.com/service-authorization/latest/reference/list_oam.html (retrieved 2026-12-14) lists the IAM actions `oam:ListTagsForResource`, `oam:TagResource` and `oam:UntagResource` for these operations and defines no action or condition key named `oam:RequestTag` or `oam:ResourceTag`; its tag condition keys are `aws:RequestTag/${TagKey}` ("Filters access by the presence of tag key-value pairs in the request") and `aws:ResourceTag/${TagKey}` ("Filters access by tag key-value pairs attached to the resource"). The operation and member descriptions are kept verbatim from the model.
- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/oam/service/2022-06-10/oam-2022-06-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_oam.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/oam/2022-06-10/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/oam/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
