---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/license-manager-linux-subscriptions/service/2018-05-10/license-manager-linux-subscriptions-2018-05-10.json
---

# AWS License Manager Linux Subscriptions operations (license-manager-linux-subscriptions)

## Signature / Usage

Operations of `license-manager-linux-subscriptions` (sdkId `License Manager Linux Subscriptions`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `DeregisterSubscriptionProvider`, built from the `smithy.api#http` trait; no values or body.

```http
POST /subscription/DeregisterSubscriptionProvider HTTP/1.1
```

## Options / Props

### `DeregisterSubscriptionProvider`

- Remove a third-party subscription provider from the Bring Your Own License (BYOL) subscriptions registered to your account.
- HTTP: `POST /subscription/DeregisterSubscriptionProvider` (success 200)
- CLI: `aws license-manager-linux-subscriptions deregister-subscription-provider`
- boto3: `deregister_subscription_provider` (client `license-manager-linux-subscriptions`)
- IAM actions: `license-manager-linux-subscriptions:DeregisterSubscriptionProvider`
- Idempotent

Request (`DeregisterSubscriptionProviderRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SubscriptionProviderArn` | string | body | yes | pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{1,510}/[a-z0-9-\.]{1,510}$` | The Amazon Resource Name (ARN) of the subscription provider resource to deregister. |

Response (`DeregisterSubscriptionProviderResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetRegisteredSubscriptionProvider`

- Get details for a Bring Your Own License (BYOL) subscription that's registered to your account.
- HTTP: `POST /subscription/GetRegisteredSubscriptionProvider` (success 200)
- CLI: `aws license-manager-linux-subscriptions get-registered-subscription-provider`
- boto3: `get_registered_subscription_provider` (client `license-manager-linux-subscriptions`)
- IAM actions: `license-manager-linux-subscriptions:GetRegisteredSubscriptionProvider`
- Idempotent

Request (`GetRegisteredSubscriptionProviderRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SubscriptionProviderArn` | string | body | yes | pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{1,510}/[a-z0-9-\.]{1,510}$` | The Amazon Resource Name (ARN) of the BYOL registration resource to get details for. |

Response (`GetRegisteredSubscriptionProviderResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `SubscriptionProviderArn` | string | body | pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{1,510}/[a-z0-9-\.]{1,510}$` | The Amazon Resource Name (ARN) for the BYOL registration resource specified in the request. |
| `SubscriptionProviderSource` | string | body |  | The subscription provider for the BYOL registration resource specified in the request. |
| `SecretArn` | string | body | pattern `^arn:[a-z0-9-\.]{1,63}:secretsmanager:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:secret:[^/]{1,1023}$` | The Amazon Resource Name (ARN) of the third-party access secret stored in Secrets Manager for the BYOL registration resource specified in the request. |
| `SubscriptionProviderStatus` | string | body |  | The status of the Linux subscription provider access token from the last successful subscription data request. |
| `SubscriptionProviderStatusMessage` | string | body |  | The detailed message from your subscription provider token status. |
| `LastSuccessfulDataRetrievalTime` | string | body |  | The timestamp from the last time License Manager retrieved subscription details from your registered third-party Linux subscription provider. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetServiceSettings`

- Lists the Linux subscriptions service settings for your account.
- HTTP: `POST /subscription/GetServiceSettings` (success 200)
- CLI: `aws license-manager-linux-subscriptions get-service-settings`
- boto3: `get_service_settings` (client `license-manager-linux-subscriptions`)
- IAM actions: `license-manager-linux-subscriptions:GetServiceSettings`
- Idempotent

Request (`GetServiceSettingsRequest`):

(no members)

Response (`GetServiceSettingsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `LinuxSubscriptionsDiscovery` | string | body |  | Lists if discovery has been enabled for Linux subscriptions. |
| `LinuxSubscriptionsDiscoverySettings` | [LinuxSubscriptionsDiscoverySettings](shapes-1.md#linuxsubscriptionsdiscoverysettings) | body |  | Lists the settings defined for Linux subscriptions discovery. The settings include if Organizations integration has been enabled, and which Regions data will be aggregated from. |
| `Status` | string | body |  | Indicates the status of Linux subscriptions settings being applied. |
| `StatusMessage` | map<string, string> | body |  | A message which details the Linux subscriptions service settings current status. |
| `HomeRegions` | list<string> | body | length 1..100 | The Region in which License Manager displays the aggregated data for Linux subscriptions. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListLinuxSubscriptionInstances`

- Lists the running Amazon EC2 instances that were discovered with commercial Linux subscriptions.
- HTTP: `POST /subscription/ListLinuxSubscriptionInstances` (success 200)
- CLI: `aws license-manager-linux-subscriptions list-linux-subscription-instances`
- boto3: `list_linux_subscription_instances` (client `license-manager-linux-subscriptions`)
- IAM actions: `license-manager-linux-subscriptions:ListLinuxSubscriptionInstances`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `Instances`
- Idempotent

Request (`ListLinuxSubscriptionInstancesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Filters` | list<[Filter](shapes-1.md#filter)> | body | no |  | An array of structures that you can use to filter the results by your specified criteria. For example, you can specify `Region` in the `Name`, with the `contains` operator to list all subscriptions that match a partial string in the `Value`, such as `us-west`.<br>For each filter, you can specify one of the following values for the `Name` key to streamline results:<br>- `AccountID`<br>- `AmiID`<br>- `DualSubscription`<br>- `InstanceID`<br>- `InstanceType`<br>- `ProductCode`<br>- `Region`<br>- `Status`<br>- `UsageOperation`<br>For each filter, you can use one of the following `Operator` values to define the behavior of the filter:<br>- `contains`<br>- `equals`<br>- `Notequal` |
| `MaxResults` | integer | body | no |  | The maximum items to return in a request. |
| `NextToken` | string | body | no | length 1..16384 | A token to specify where to start paginating. This is the nextToken from a previously truncated response. |

Response (`ListLinuxSubscriptionInstancesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Instances` | list<[Instance](shapes-1.md#instance)> | body |  | An array that contains instance objects. |
| `NextToken` | string | body |  | The next token used for paginated responses. When this field isn't empty, there are additional elements that the service hasn't included in this request. Use this token with the next request to retrieve additional objects. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListLinuxSubscriptions`

- Lists the Linux subscriptions that have been discovered. If you have linked your organization, the returned results will include data aggregated across your accounts in Organizations.
- HTTP: `POST /subscription/ListLinuxSubscriptions` (success 200)
- CLI: `aws license-manager-linux-subscriptions list-linux-subscriptions`
- boto3: `list_linux_subscriptions` (client `license-manager-linux-subscriptions`)
- IAM actions: `license-manager-linux-subscriptions:ListLinuxSubscriptions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `Subscriptions`
- Idempotent

Request (`ListLinuxSubscriptionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Filters` | list<[Filter](shapes-1.md#filter)> | body | no |  | An array of structures that you can use to filter the results to those that match one or more sets of key-value pairs that you specify. For example, you can filter by the name of `Subscription` with an optional operator to see subscriptions that match, partially match, or don't match a certain subscription's name.<br>The valid names for this filter are:<br>- `Subscription`<br>The valid Operators for this filter are:<br>- `contains`<br>- `equals`<br>- `Notequal` |
| `MaxResults` | integer | body | no |  | The maximum items to return in a request. |
| `NextToken` | string | body | no | length 1..16384 | A token to specify where to start paginating. This is the nextToken from a previously truncated response. |

Response (`ListLinuxSubscriptionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Subscriptions` | list<[Subscription](shapes-1.md#subscription)> | body |  | An array that contains subscription objects. |
| `NextToken` | string | body |  | The next token used for paginated responses. When this field isn't empty, there are additional elements that the service hasn't included in this request. Use this token with the next request to retrieve additional objects. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListRegisteredSubscriptionProviders`

- List Bring Your Own License (BYOL) subscription registration resources for your account.
- HTTP: `POST /subscription/ListRegisteredSubscriptionProviders` (success 200)
- CLI: `aws license-manager-linux-subscriptions list-registered-subscription-providers`
- boto3: `list_registered_subscription_providers` (client `license-manager-linux-subscriptions`)
- IAM actions: `license-manager-linux-subscriptions:ListRegisteredSubscriptionProviders`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `RegisteredSubscriptionProviders`
- Idempotent

Request (`ListRegisteredSubscriptionProvidersRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SubscriptionProviderSources` | list<string> | body | no |  | To filter your results, specify which subscription providers to return in the list. |
| `MaxResults` | integer | body | no | range 1..100 | The maximum items to return in a request. |
| `NextToken` | string | body | no |  | A token to specify where to start paginating. This is the nextToken from a previously truncated response. |

Response (`ListRegisteredSubscriptionProvidersResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RegisteredSubscriptionProviders` | list<[RegisteredSubscriptionProvider](shapes-1.md#registeredsubscriptionprovider)> | body |  | The list of BYOL registration resources that fit the criteria you specified in the request. |
| `NextToken` | string | body |  | The next token used for paginated responses. When this field isn't empty, there are additional elements that the service hasn't included in this request. Use this token with the next request to retrieve additional objects. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- List the metadata tags that are assigned to the specified Amazon Web Services resource.
- HTTP: `GET /tags/{resourceArn}`
- CLI: `aws license-manager-linux-subscriptions list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `license-manager-linux-subscriptions`)
- IAM actions: `license-manager-linux-subscriptions:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{1,510}/[a-z0-9-\.]{1,510}$` | The Amazon Resource Name (ARN) of the resource for which to list metadata tags. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tags` | map<string, string> | body | length 0..50; sensitive | The metadata tags for the requested resource. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `RegisterSubscriptionProvider`

- Register the supported third-party subscription provider for your Bring Your Own License (BYOL) subscription.
- HTTP: `POST /subscription/RegisterSubscriptionProvider` (success 200)
- CLI: `aws license-manager-linux-subscriptions register-subscription-provider`
- boto3: `register_subscription_provider` (client `license-manager-linux-subscriptions`)
- IAM actions: `license-manager-linux-subscriptions:RegisterSubscriptionProvider`, `license-manager-linux-subscriptions:TagResource`
- Idempotent

Request (`RegisterSubscriptionProviderRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SubscriptionProviderSource` | string | body | yes |  | The supported Linux subscription provider to register. |
| `SecretArn` | string | body | yes | pattern `^arn:[a-z0-9-\.]{1,63}:secretsmanager:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:secret:[^/]{1,1023}$` | The Amazon Resource Name (ARN) of the secret where you've stored your subscription provider's access token. For RHEL subscriptions managed through the Red Hat Subscription Manager (RHSM), the secret contains your Red Hat Offline token. |
| `Tags` | map<string, string> | body | no | length 0..50; sensitive | The metadata tags to assign to your registered Linux subscription provider resource. |

Response (`RegisterSubscriptionProviderResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `SubscriptionProviderSource` | string | body |  | The Linux subscription provider that you registered. |
| `SubscriptionProviderArn` | string | body |  | The Amazon Resource Name (ARN) of the Linux subscription provider resource that you registered. |
| `SubscriptionProviderStatus` | string | body |  | Indicates the status of the registration action for the Linux subscription provider that you requested. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Add metadata tags to the specified Amazon Web Services resource.
- HTTP: `PUT /tags/{resourceArn}`
- CLI: `aws license-manager-linux-subscriptions tag-resource`
- boto3: `tag_resource` (client `license-manager-linux-subscriptions`)
- IAM actions: `license-manager-linux-subscriptions:TagResource`
- Idempotent

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{1,510}/[a-z0-9-\.]{1,510}$` | The Amazon Resource Name (ARN) of the Amazon Web Services resource to which to add the specified metadata tags. |
| `tags` | map<string, string> | body | yes | length 0..50; sensitive | The metadata tags to assign to the Amazon Web Services resource. Tags are formatted as key value pairs. |

Response (`TagResourceResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Remove one or more metadata tag from the specified Amazon Web Services resource.
- HTTP: `DELETE /tags/{resourceArn}`
- CLI: `aws license-manager-linux-subscriptions untag-resource`
- boto3: `untag_resource` (client `license-manager-linux-subscriptions`)
- IAM actions: `license-manager-linux-subscriptions:UntagResource`
- Idempotent

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{1,510}/[a-z0-9-\.]{1,510}$` | The Amazon Resource Name (ARN) of the Amazon Web Services resource to remove the metadata tags from. |
| `tagKeys` | list<string> | query `tagKeys` | yes | length 0..50; sensitive | A list of metadata tag keys to remove from the requested resource. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UpdateServiceSettings`

- Updates the service settings for Linux subscriptions.
- HTTP: `POST /subscription/UpdateServiceSettings` (success 200)
- CLI: `aws license-manager-linux-subscriptions update-service-settings`
- boto3: `update_service_settings` (client `license-manager-linux-subscriptions`)
- IAM actions: `license-manager-linux-subscriptions:UpdateServiceSettings`
- Idempotent

Request (`UpdateServiceSettingsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `LinuxSubscriptionsDiscovery` | string | body | yes |  | Describes if the discovery of Linux subscriptions is enabled. |
| `LinuxSubscriptionsDiscoverySettings` | [LinuxSubscriptionsDiscoverySettings](shapes-1.md#linuxsubscriptionsdiscoverysettings) | body | yes |  | The settings defined for Linux subscriptions discovery. The settings include if Organizations integration has been enabled, and which Regions data will be aggregated from. |
| `AllowUpdate` | boolean | body | no |  | Describes if updates are allowed to the service settings for Linux subscriptions. If you allow updates, you can aggregate Linux subscription data in more than one home Region. |

Response (`UpdateServiceSettingsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `LinuxSubscriptionsDiscovery` | string | body |  | Lists if discovery has been enabled for Linux subscriptions. |
| `LinuxSubscriptionsDiscoverySettings` | [LinuxSubscriptionsDiscoverySettings](shapes-1.md#linuxsubscriptionsdiscoverysettings) | body |  | The settings defined for Linux subscriptions discovery. The settings include if Organizations integration has been enabled, and which Regions data will be aggregated from. |
| `Status` | string | body |  | Indicates the status of Linux subscriptions settings being applied. |
| `StatusMessage` | map<string, string> | body |  | A message which details the Linux subscriptions service settings current status. |
| `HomeRegions` | list<string> | body | length 1..100 | The Region in which License Manager displays the aggregated data for Linux subscriptions. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/license-manager-linux-subscriptions/service/2018-05-10/license-manager-linux-subscriptions-2018-05-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_license-manager-linux-subscriptions.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/license-manager-linux-subscriptions/2018-05-10/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/license-manager-linux-subscriptions/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
