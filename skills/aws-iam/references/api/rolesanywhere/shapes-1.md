---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/rolesanywhere/service/2018-05-10/rolesanywhere-2018-05-10.json
---

# IAM Roles Anywhere data types (rolesanywhere)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `rolesanywhere`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/rolesanywhere/service/2018-05-10/rolesanywhere-2018-05-10.json#L4-L16 (shape `AccessDeniedException`, lines 4-16 of the model file, verbatim):

```json
    "com.amazonaws.rolesanywhere#AccessDeniedException": {
      "type": "structure",
      "members": {
        "message": {
          "target": "smithy.api#String"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>You do not have sufficient access to perform this action.</p>",
        "smithy.api#error": "client",
        "smithy.api#httpError": 403
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You do not have sufficient access to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### AttributeMapping

- Kind: structure
- A mapping applied to the authenticating end-entity certificate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `certificateField` | string | no |  | Fields (x509Subject, x509Issuer and x509SAN) within X.509 certificates. |
| `mappingRules` | list<[MappingRule](shapes-1.md#mappingrule)> | no |  | A list of mapping entries for every supported specifier or sub-field. |

### CredentialSummary

- Kind: structure
- A record of a presented X509 credential from a temporary credential request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `seenAt` | timestamp | no |  | The ISO-8601 time stamp of when the certificate was last used in a temporary credential request. |
| `serialNumber` | string | no |  | The serial number of the certificate. |
| `issuer` | string | no |  | The fully qualified domain name of the issuing certificate for the presented end-entity certificate. |
| `enabled` | boolean | no |  | Indicates whether the credential is enabled. |
| `x509CertificateData` | string | no |  | The PEM-encoded data of the certificate. |
| `failed` | boolean | no |  | Indicates whether the temporary credential request was successful. |

### CrlDetail

- Kind: structure
- The state of the certificate revocation list (CRL) after a read or write operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `crlId` | string | no | length 36..36; pattern `[a-f0-9]{8}-([a-z0-9]{4}-){3}[a-z0-9]{12}` | The unique identifier of the certificate revocation list (CRL). |
| `crlArn` | string | no | length 1..1011; pattern `^arn:aws(-[^:]+)?:rolesanywhere(:.*){2}(:crl/.*)$` | The ARN of the certificate revocation list (CRL). |
| `name` | string | no |  | The name of the certificate revocation list (CRL). |
| `enabled` | boolean | no |  | Indicates whether the certificate revocation list (CRL) is enabled. |
| `crlData` | blob | no |  | The state of the certificate revocation list (CRL) after a read or write operation. |
| `trustAnchorArn` | string | no | length 1..1011; pattern `^arn:aws(-[^:]+)?:rolesanywhere(:.*){2}(:trust-anchor/.*)$` | The ARN of the TrustAnchor the certificate revocation list (CRL) will provide revocation for. |
| `createdAt` | timestamp | no |  | The ISO-8601 timestamp when the certificate revocation list (CRL) was created. |
| `updatedAt` | timestamp | no |  | The ISO-8601 timestamp when the certificate revocation list (CRL) was last updated. |
| `aliasName` | string | no | length 0..256; pattern `^(?!.*//)([A-Za-z]([A-Za-z0-9_/-]*[A-Za-z0-9_-])?)?$` | The alias of the certificate revocation list (CRL). Present only if the CRL has an alias. |
| `aliasArn` | string | no | length 1..1011; pattern `^arn:aws(-[^:]+)?:rolesanywhere(:.*){2}(:alias/crl/.*)$` | The alias ARN of the certificate revocation list (CRL), in the form `arn:partition:rolesanywhere:region:account:alias/crl/alias-name`. Present only if the CRL has an alias.<br>You can use the alias ARN in place of the resource ID or ARN in the request parameters whose descriptions say that they accept an alias ARN. Don't use the alias ARN in Identity and Access Management (IAM) policies. A policy statement that names an alias ARN doesn't apply to the resource that holds the alias. Write policies with the ARN that contains the resource ID instead. |
| `previousAliasName` | string | no | length 0..256; pattern `^(?!.*//)([A-Za-z]([A-Za-z0-9_/-]*[A-Za-z0-9_-])?)?$` | The alias that the resource had before the update request. IAM Roles Anywhere returns this value only in the response to an update request that changed or removed an existing alias. It isn't returned when the alias was unchanged, when the resource had no alias before the request, or by other operations. |

### InstanceProperty

- Kind: structure
- A key-value pair you set that identifies a property of the authenticating instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `seenAt` | timestamp | no |  | The ISO-8601 time stamp of when the certificate was last used in a temporary credential request. |
| `properties` | map<string, string> | no | length 0..50 | A list of instanceProperty objects. |
| `failed` | boolean | no |  | Indicates whether the temporary credential request was successful. |

### MappingRule

- Kind: structure
- A single mapping entry for each supported specifier or sub-field.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `specifier` | string | yes | length ..60 | Specifier within a certificate field, such as CN, OU, or UID from the Subject field. |

### NotificationSetting

- Kind: structure
- Customizable notification settings that will be applied to notification events. IAM Roles Anywhere consumes these settings while notifying across multiple channels - CloudWatch metrics, EventBridge, and Health Dashboard.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enabled` | boolean | yes |  | Indicates whether the notification setting is enabled. |
| `event` | string | yes |  | The event to which this notification setting is applied. |
| `threshold` | integer | no | range 1..360 | The number of days before a notification event. This value is required for a notification setting that is enabled. |
| `channel` | string | no |  | The specified channel of notification. IAM Roles Anywhere uses CloudWatch metrics, EventBridge, and Health Dashboard to notify for an event.<br>Note:<br>In the absence of a specific channel, IAM Roles Anywhere applies this setting to 'ALL' channels. |

### NotificationSettingDetail

- Kind: structure
- The state of a notification setting.<br>A notification setting includes information such as event name, threshold, status of the notification setting, and the channel to notify.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enabled` | boolean | yes |  | Indicates whether the notification setting is enabled. |
| `event` | string | yes |  | The event to which this notification setting is applied. |
| `threshold` | integer | no | range 1..360 | The number of days before a notification event. |
| `channel` | string | no |  | The specified channel of notification. IAM Roles Anywhere uses CloudWatch metrics, EventBridge, and Health Dashboard to notify for an event.<br>Note:<br>In the absence of a specific channel, IAM Roles Anywhere applies this setting to 'ALL' channels. |
| `configuredBy` | string | no | length 1..200 | The principal that configured the notification setting. For default settings configured by IAM Roles Anywhere, the value is `rolesanywhere.amazonaws.com`, and for customized notifications settings, it is the respective account ID. |

### NotificationSettingKey

- Kind: structure
- A notification setting key to reset. A notification setting key includes the event and the channel.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `event` | string | yes |  | The notification setting event to reset. |
| `channel` | string | no |  | The specified channel of notification. |

### ProfileDetail

- Kind: structure
- The state of the profile after a read or write operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `profileId` | string | no | length 36..36; pattern `[a-f0-9]{8}-([a-z0-9]{4}-){3}[a-z0-9]{12}` | The unique identifier of the profile. |
| `profileArn` | string | no | length 1..1011; pattern `^arn:aws(-[^:]+)?:rolesanywhere(:.*){2}(:profile/.*)$` | The ARN of the profile. |
| `name` | string | no | length 1..255; pattern `^[ a-zA-Z0-9-_]*$` | The name of the profile. |
| `requireInstanceProperties` | boolean | no |  | Unused, saved for future use. Will likely specify whether instance properties are required in temporary credential requests with this profile. |
| `enabled` | boolean | no |  | Indicates whether the profile is enabled. |
| `createdBy` | string | no |  | The Amazon Web Services account that created the profile. |
| `sessionPolicy` | string | no |  | A session policy that applies to the trust boundary of the vended session credentials. |
| `roleArns` | list<string> | no | length 0..250 | A list of IAM roles that this profile can assume in a temporary credential request. |
| `managedPolicyArns` | list<string> | no | length 0..50 | A list of managed policy ARNs that apply to the vended session credentials. |
| `createdAt` | timestamp | no |  | The ISO-8601 timestamp when the profile was created. |
| `updatedAt` | timestamp | no |  | The ISO-8601 timestamp when the profile was last updated. |
| `durationSeconds` | integer | no |  | Used to determine how long sessions vended using this profile are valid for. See the `Expiration` section of the [CreateSession API documentation](https://docs.aws.amazon.com/rolesanywhere/latest/userguide/authentication-create-session.html#credentials-object) page for more details. In requests, if this value is not provided, the default value will be 3600. |
| `acceptRoleSessionName` | boolean | no |  | Used to determine if a custom role session name will be accepted in a temporary credential request. |
| `attributeMappings` | list<[AttributeMapping](shapes-1.md#attributemapping)> | no |  | A mapping applied to the authenticating end-entity certificate. |
| `aliasName` | string | no | length 0..256; pattern `^(?!.*//)([A-Za-z]([A-Za-z0-9_/-]*[A-Za-z0-9_-])?)?$` | The alias of the profile. Present only if the profile has an alias. |
| `aliasArn` | string | no | length 1..1011; pattern `^arn:aws(-[^:]+)?:rolesanywhere(:.*){2}(:alias/profile/.*)$` | The alias ARN of the profile, in the form `arn:partition:rolesanywhere:region:account:alias/profile/alias-name`. Present only if the profile has an alias.<br>You can use the alias ARN in place of the resource ID or ARN in the request parameters whose descriptions say that they accept an alias ARN. Don't use the alias ARN in Identity and Access Management (IAM) policies. A policy statement that names an alias ARN doesn't apply to the resource that holds the alias. Write policies with the ARN that contains the resource ID instead. |
| `tipConfiguration` | [TipConfiguration](shapes-1.md#tipconfiguration) | no |  | The trusted identity propagation (TIP) settings of the profile. |
| `previousAliasName` | string | no | length 0..256; pattern `^(?!.*//)([A-Za-z]([A-Za-z0-9_/-]*[A-Za-z0-9_-])?)?$` | The alias that the resource had before the update request. IAM Roles Anywhere returns this value only in the response to an update request that changed or removed an existing alias. It isn't returned when the alias was unchanged, when the resource had no alias before the request, or by other operations. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The resource could not be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ServiceUnavailableException

- Kind: structure (error, server, HTTP 503)
- The request has failed due to a temporary failure of the service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | The exception message. |
| `retryAfterSeconds` | integer | no |  | The recommended number of seconds after which the client should retry the request. |

### Source

- Kind: structure
- The trust anchor type and its related certificate data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sourceType` | string | no |  | The type of the trust anchor. |
| `sourceData` | [SourceData](shapes-1.md#sourcedata) | no |  | The data field of the trust anchor depending on its type. |

### SourceData

- Kind: union
- The data field of the trust anchor depending on its type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `x509CertificateData` | string | no | length 1..204800 | The PEM-encoded data for the certificate anchor. Included for trust anchors of type `CERTIFICATE_BUNDLE`. |
| `acmPcaArn` | string | no |  | The root certificate of the Private Certificate Authority specified by this ARN is used in trust validation for temporary credential requests. Included for trust anchors of type `AWS_ACM_PCA`. |

### SubjectDetail

- Kind: structure
- The state of the subject after a read or write operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `subjectArn` | string | no |  | The ARN of the resource. |
| `subjectId` | string | no | length 36..36; pattern `[a-f0-9]{8}-([a-z0-9]{4}-){3}[a-z0-9]{12}` | The id of the resource |
| `enabled` | boolean | no |  | The enabled status of the subject. |
| `x509Subject` | string | no |  | The x509 principal identifier of the authenticating certificate. |
| `lastSeenAt` | timestamp | no |  | The ISO-8601 timestamp of the last time this subject requested temporary session credentials. |
| `createdAt` | timestamp | no |  | The ISO-8601 timestamp when the subject was created. |
| `updatedAt` | timestamp | no |  | The ISO-8601 timestamp when the subject was last updated. |
| `credentials` | list<[CredentialSummary](shapes-1.md#credentialsummary)> | no |  | The temporary session credentials vended at the last authenticating call with this subject. |
| `instanceProperties` | list<[InstanceProperty](shapes-1.md#instanceproperty)> | no |  | The specified instance properties associated with the request. |

### SubjectSummary

- Kind: structure
- A summary representation of subjects.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `subjectArn` | string | no |  | The ARN of the resource. |
| `subjectId` | string | no | length 36..36; pattern `[a-f0-9]{8}-([a-z0-9]{4}-){3}[a-z0-9]{12}` | The id of the resource. |
| `enabled` | boolean | no |  | The enabled status of the subject. |
| `x509Subject` | string | no |  | The x509 principal identifier of the authenticating certificate. |
| `lastSeenAt` | timestamp | no |  | The ISO-8601 time stamp of when the certificate was last used in a temporary credential request. |
| `createdAt` | timestamp | no |  | The ISO-8601 time stamp of when the certificate was first used in a temporary credential request. |
| `updatedAt` | timestamp | no |  | The ISO-8601 timestamp when the subject was last updated. |

### Tag

- Kind: structure
- A label that consists of a key and value you define.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | length 1..128; pattern `^[ a-zA-Z0-9_.:/=+@-]*$`; sensitive | The tag key. |
| `value` | string | yes | length 0..256; pattern `^[ a-zA-Z0-9_.:/=+@-]*$`; sensitive | The tag value. |

### TipConfiguration

- Kind: structure
- The trusted identity propagation (TIP) settings of a profile. When you enable TIP, sessions from the profile include the identity from the certificate in `aws:OriginIdentity` condition keys, which callers can't set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | string | yes |  | Specifies whether you use trusted identity propagation (TIP) for the profile. This field supports the following values:<br>- `ENABLED` – Sessions from the profile include the `aws:OriginIdentity` condition keys.<br>- `DISABLED` – Sessions from the profile don't include these keys. |
| `subjectType` | string | no |  | Specifies whether the certificates for the profile identify workloads or people. This field supports the following values:<br>- `workload` – The certificates identify workloads.<br>- `user` – The certificates identify people.<br>Sessions include the value in `aws:OriginIdentity/SubjectType`. If you omit this field, sessions don't include that key. |
| `subjectSource` | string | no |  | The certificate field whose value becomes the subject, `aws:OriginIdentity/Subject`. This field supports the following values:<br>- `x509Subject/CN` (default) – The common name (CN) in the certificate's Subject.<br>- `x509SAN/URI` – The first URI in the certificate's Subject Alternative Name (SAN) extension.<br>The profile's attribute mappings must include a rule for this field, and the default attribute mappings include one for each value. If the certificate has no value for the field, `CreateSession` denies the request. |

### TooManyTagsException

- Kind: structure (error, client, HTTP 400)
- Too many tags.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### TrustAnchorDetail

- Kind: structure
- The state of the trust anchor after a read or write operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `trustAnchorId` | string | no | length 36..36; pattern `[a-f0-9]{8}-([a-z0-9]{4}-){3}[a-z0-9]{12}` | The unique identifier of the trust anchor. |
| `trustAnchorArn` | string | no | length 1..1011; pattern `^arn:aws(-[^:]+)?:rolesanywhere(:.*){2}(:trust-anchor/.*)$` | The ARN of the trust anchor. |
| `name` | string | no | length 1..255; pattern `^[ a-zA-Z0-9-_]*$` | The name of the trust anchor. |
| `source` | [Source](shapes-1.md#source) | no |  | The trust anchor type and its related certificate data. |
| `enabled` | boolean | no |  | Indicates whether the trust anchor is enabled. |
| `crlDpRevocationEnabled` | boolean | no |  | Specifies whether the trust anchor checks certificate revocation status against CRL distribution points. |
| `createdAt` | timestamp | no |  | The ISO-8601 timestamp when the trust anchor was created. |
| `updatedAt` | timestamp | no |  | The ISO-8601 timestamp when the trust anchor was last updated. |
| `notificationSettings` | list<[NotificationSettingDetail](shapes-1.md#notificationsettingdetail)> | no | length 0..50 | A list of notification settings to be associated to the trust anchor. |
| `aliasName` | string | no | length 0..256; pattern `^(?!.*//)([A-Za-z]([A-Za-z0-9_/-]*[A-Za-z0-9_-])?)?$` | The alias of the trust anchor. Present only if the trust anchor has an alias. |
| `aliasArn` | string | no | length 1..1011; pattern `^arn:aws(-[^:]+)?:rolesanywhere(:.*){2}(:alias/trust-anchor/.*)$` | The alias ARN of the trust anchor, in the form `arn:partition:rolesanywhere:region:account:alias/trust-anchor/alias-name`. Present only if the trust anchor has an alias.<br>You can use the alias ARN in place of the resource ID or ARN in the request parameters whose descriptions say that they accept an alias ARN. Don't use the alias ARN in Identity and Access Management (IAM) policies. A policy statement that names an alias ARN doesn't apply to the resource that holds the alias. Write policies with the ARN that contains the resource ID instead. |
| `previousAliasName` | string | no | length 0..256; pattern `^(?!.*//)([A-Za-z]([A-Za-z0-9_/-]*[A-Za-z0-9_-])?)?$` | The alias that the resource had before the update request. IAM Roles Anywhere returns this value only in the response to an update request that changed or removed an existing alias. It isn't returned when the alias was unchanged, when the resource had no alias before the request, or by other operations. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- Validation exception error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/rolesanywhere/service/2018-05-10/rolesanywhere-2018-05-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
