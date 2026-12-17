---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/license-manager-linux-subscriptions/service/2018-05-10/license-manager-linux-subscriptions-2018-05-10.json
---

# AWS License Manager Linux Subscriptions data types (license-manager-linux-subscriptions)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `license-manager-linux-subscriptions`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/license-manager-linux-subscriptions/service/2018-05-10/license-manager-linux-subscriptions-2018-05-10.json#L359-L370 (shape `InternalServerException`, lines 359-370 of the model file, verbatim):

```json
    "com.amazonaws.licensemanagerlinuxsubscriptions#InternalServerException": {
      "type": "structure",
      "members": {
        "message": {
          "target": "smithy.api#String"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>An exception occurred with the service.</p>",
        "smithy.api#error": "server"
      }
    },
```

## Options / Props

### Filter

- Kind: structure
- A filter object that is used to return more specific results from a describe operation. Filters can be used to match a set of resources by specific criteria.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The type of name to filter by. |
| `Values` | list<string> | no | length 1..100 | One or more values for the name to filter by. |
| `Operator` | string | no | length 1..20 | An operator for filtering results. |

### Instance

- Kind: structure
- Details discovered information about a running instance using Linux subscriptions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AmiId` | string | no |  | The AMI ID used to launch the instance. |
| `InstanceID` | string | no |  | The instance ID of the resource. |
| `InstanceType` | string | no |  | The instance type of the resource. |
| `AccountID` | string | no |  | The account ID which owns the instance. |
| `Status` | string | no |  | The status of the instance. |
| `Region` | string | no |  | The Region the instance is running in. |
| `UsageOperation` | string | no |  | The usage operation of the instance. For more information, see For more information, see [Usage operation values](https://docs.aws.amazon.com/license-manager/latest/userguide/linux-subscriptions-usage-operation.html) in the License Manager User Guide. |
| `ProductCode` | list<string> | no |  | The product code for the instance. For more information, see [Usage operation values](https://docs.aws.amazon.com/license-manager/latest/userguide/linux-subscriptions-usage-operation.html) in the License Manager User Guide . |
| `LastUpdatedTime` | string | no |  | The time in which the last discovery updated the instance details. |
| `SubscriptionName` | string | no |  | The name of the license subscription that the instance uses. |
| `OsVersion` | string | no |  | The operating system software version that runs on your instance. |
| `SubscriptionProviderCreateTime` | string | no |  | The timestamp when you registered the third-party Linux subscription provider for the subscription that the instance uses. |
| `SubscriptionProviderUpdateTime` | string | no |  | The timestamp from the last time that the instance synced with the registered third-party Linux subscription provider. |
| `DualSubscription` | string | no |  | Indicates that you have two different license subscriptions for the same software on your instance. |
| `RegisteredWithSubscriptionProvider` | string | no |  | Indicates that your instance uses a BYOL license subscription from a third-party Linux subscription provider that you've registered with License Manager. |

### InternalServerException

- Kind: structure (error, server)
- An exception occurred with the service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### LinuxSubscriptionsDiscoverySettings

- Kind: structure
- Lists the settings defined for discovering Linux subscriptions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceRegions` | list<string> | yes | length 1..100 | The Regions in which to discover data for Linux subscriptions. |
| `OrganizationIntegration` | string | yes |  | Details if you have enabled resource discovery across your accounts in Organizations. |

### RegisteredSubscriptionProvider

- Kind: structure
- A third-party provider for operating system (OS) platform software and license subscriptions, such as Red Hat. When you register a third-party Linux subscription provider, License Manager can get subscription data from the registered provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubscriptionProviderArn` | string | no | pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{1,510}/[a-z0-9-\.]{1,510}$` | The Amazon Resource Name (ARN) of the Linux subscription provider resource that you registered. |
| `SubscriptionProviderSource` | string | no |  | A supported third-party Linux subscription provider. License Manager currently supports Red Hat subscriptions. |
| `SecretArn` | string | no | pattern `^arn:[a-z0-9-\.]{1,63}:secretsmanager:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:secret:[^/]{1,1023}$` | The Amazon Resource Name (ARN) of the Secrets Manager secret that stores your registered Linux subscription provider access token. For RHEL account subscriptions, this is the offline token. |
| `SubscriptionProviderStatus` | string | no |  | Indicates the status of your registered Linux subscription provider access token from the last time License Manager retrieved subscription data. For RHEL account subscriptions, this is the status of the offline token. |
| `SubscriptionProviderStatusMessage` | string | no |  | A detailed message that's associated with your BYOL subscription provider token status. |
| `LastSuccessfulDataRetrievalTime` | string | no |  | The timestamp from the last time that License Manager accessed third-party subscription data for your account from your registered Linux subscription provider. |

### ResourceNotFoundException

- Kind: structure (error, client)
- Unable to find the requested Amazon Web Services resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### Subscription

- Kind: structure
- An object which details a discovered Linux subscription.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the subscription. |
| `Type` | string | no |  | The type of subscription. The type can be subscription-included with Amazon EC2, Bring Your Own Subscription model (BYOS), or from the Amazon Web Services Marketplace. Certain subscriptions may use licensing from the Amazon Web Services Marketplace as well as OS licensing from Amazon EC2 or BYOS. |
| `InstanceCount` | long | no |  | The total amount of running instances using this subscription. |

### ThrottlingException

- Kind: structure (error, client)
- The request was denied due to request throttling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ValidationException

- Kind: structure (error, client)
- The provided input is not valid. Try your request again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/license-manager-linux-subscriptions/service/2018-05-10/license-manager-linux-subscriptions-2018-05-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
