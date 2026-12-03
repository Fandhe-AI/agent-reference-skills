---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/rolesanywhere/service/2018-05-10/rolesanywhere-2018-05-10.json
---

# IAM Roles Anywhere operations (rolesanywhere)

## Signature / Usage

Operations of `rolesanywhere` (sdkId `RolesAnywhere`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `CreateProfile`

- Creates a profile, a list of the roles that Roles Anywhere service is trusted to assume. You use profiles to intersect permissions with IAM managed policies.<br>Required permissions: `rolesanywhere:CreateProfile`.
- HTTP: `POST /profiles` (success 201)
- CLI: `aws rolesanywhere create-profile`
- boto3: `create_profile` (client `rolesanywhere`)
- IAM actions: `rolesanywhere:CreateProfile`, `rolesanywhere:TagResource`, `iam:PassRole`

Request (`CreateProfileRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 1..255; pattern `^[ a-zA-Z0-9-_]*$` | The name of the profile. |
| `requireInstanceProperties` | boolean | body | no |  | Unused, saved for future use. Will likely specify whether instance properties are required in temporary credential requests with this profile. |
| `sessionPolicy` | string | body | no |  | A session policy that applies to the trust boundary of the vended session credentials. |
| `roleArns` | list<string> | body | yes | length 0..250 | A list of IAM roles that this profile can assume in a temporary credential request. |
| `managedPolicyArns` | list<string> | body | no | length 0..50 | A list of managed policy ARNs that apply to the vended session credentials. |
| `durationSeconds` | integer | body | no | range 900..43200 | Used to determine how long sessions vended using this profile are valid for. See the `Expiration` section of the [CreateSession API documentation](https://docs.aws.amazon.com/rolesanywhere/latest/userguide/authentication-create-session.html#credentials-object) page for more details. In requests, if this value is not provided, the default value will be 3600. |
| `enabled` | boolean | body | no |  | Specifies whether the profile is enabled. |
| `tags` | list<[Tag](shapes-1.md#tag)> | body | no | length 0..200 | The tags to attach to the profile. |
| `acceptRoleSessionName` | boolean | body | no |  | Used to determine if a custom role session name will be accepted in a temporary credential request. |
| `aliasName` | string | body | no | length 0..256; pattern `^(?!.*//)([A-Za-z]([A-Za-z0-9_/-]*[A-Za-z0-9_-])?)?$` | An alias for the profile. When you set an alias, the response includes the alias ARN of the profile in `aliasArn`.<br>An alias name contains 1 to 256 characters. It must begin with a letter (A-Z or a-z). It can contain only letters (A-Z and a-z), numbers (0-9), underscores (\_), hyphens (-), and forward slashes (/). A forward slash can appear only between two other characters, so an alias name can't end with a forward slash or contain two in a row. Alias names that begin with `aws/`, in any combination of uppercase and lowercase letters, are reserved. Alias names are case sensitive.<br>The alias name must be unique among resources of the same type in your account and Region. If another resource of the same type already has the alias, the request fails with a `ValidationException`. An invalid or reserved alias name also causes a `ValidationException`.<br>If you omit this parameter or specify an empty string, the resource is created without an alias. |
| `tipConfiguration` | [TipConfiguration](shapes-1.md#tipconfiguration) | body | no |  | The trusted identity propagation (TIP) settings for the profile. When you enable TIP, sessions from the profile include the identity from the certificate in `aws:OriginIdentity` condition keys.<br>If you omit this parameter, the profile doesn't use TIP. |

Response (`ProfileDetailResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `profile` | [ProfileDetail](shapes-1.md#profiledetail) | body |  | The state of the profile after a read or write operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateTrustAnchor`

- Creates a trust anchor to establish trust between IAM Roles Anywhere and your certificate authority (CA). You can define a trust anchor as a reference to an Private Certificate Authority (Private CA) or by uploading a CA certificate. Your Amazon Web Services workloads can authenticate with the trust anchor using certificates issued by the CA in exchange for temporary Amazon Web Services credentials.<br>Required permissions: `rolesanywhere:CreateTrustAnchor`.
- HTTP: `POST /trustanchors` (success 201)
- CLI: `aws rolesanywhere create-trust-anchor`
- boto3: `create_trust_anchor` (client `rolesanywhere`)
- IAM actions: `rolesanywhere:CreateTrustAnchor`, `rolesanywhere:TagResource`

Request (`CreateTrustAnchorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 1..255; pattern `^[ a-zA-Z0-9-_]*$` | The name of the trust anchor. |
| `source` | [Source](shapes-1.md#source) | body | yes |  | The trust anchor type and its related certificate data. |
| `enabled` | boolean | body | no |  | Specifies whether the trust anchor is enabled. |
| `crlDpRevocationEnabled` | boolean | body | no |  | Specifies whether the trust anchor checks certificate revocation status against CRL distribution points. |
| `tags` | list<[Tag](shapes-1.md#tag)> | body | no | length 0..200 | The tags to attach to the trust anchor. |
| `notificationSettings` | list<[NotificationSetting](shapes-1.md#notificationsetting)> | body | no | length 0..50 | A list of notification settings to be associated to the trust anchor. |
| `aliasName` | string | body | no | length 0..256; pattern `^(?!.*//)([A-Za-z]([A-Za-z0-9_/-]*[A-Za-z0-9_-])?)?$` | An alias for the trust anchor. When you set an alias, the response includes the alias ARN of the trust anchor in `aliasArn`.<br>An alias name contains 1 to 256 characters. It must begin with a letter (A-Z or a-z). It can contain only letters (A-Z and a-z), numbers (0-9), underscores (\_), hyphens (-), and forward slashes (/). A forward slash can appear only between two other characters, so an alias name can't end with a forward slash or contain two in a row. Alias names that begin with `aws/`, in any combination of uppercase and lowercase letters, are reserved. Alias names are case sensitive.<br>The alias name must be unique among resources of the same type in your account and Region. If another resource of the same type already has the alias, the request fails with a `ValidationException`. An invalid or reserved alias name also causes a `ValidationException`.<br>If you omit this parameter or specify an empty string, the resource is created without an alias. |

Response (`TrustAnchorDetailResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `trustAnchor` | [TrustAnchorDetail](shapes-1.md#trustanchordetail) | body |  | The state of the trust anchor after a read or write operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteAttributeMapping`

- Delete an entry from the attribute mapping rules enforced by a given profile.
- HTTP: `DELETE /profiles/{profileId}/mappings`
- CLI: `aws rolesanywhere delete-attribute-mapping`
- boto3: `delete_attribute_mapping` (client `rolesanywhere`)
- IAM actions: `rolesanywhere:DeleteAttributeMapping`
- Idempotent

Request (`DeleteAttributeMappingRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `profileId` | string | uri | yes | length 1..1011; pattern `^([a-f0-9]{8}-([a-z0-9]{4}-){3}[a-z0-9]{12}\|arn:aws(-[^:]+)?:rolesanywhere(:.*){2}:(profile\|alias/profile)/.*)$` | The profile to act on. You can specify one of the following:<br>- The profile ID.<br>- The profile ARN.<br>- The alias ARN of the profile.<br>An ARN must be for a profile in your account and Region. |
| `certificateField` | string | query `certificateField` | yes |  | Fields (x509Subject, x509Issuer and x509SAN) within X.509 certificates. |
| `specifiers` | list<string> | query `specifiers` | no |  | A list of specifiers of a certificate field; for example, CN, OU, UID from a Subject. |

Response (`DeleteAttributeMappingResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `profile` | [ProfileDetail](shapes-1.md#profiledetail) | body |  | The state of the profile after a read or write operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `DeleteAttributeMapping`, lines 494-532 of the model file, verbatim): DeleteAttributeMapping - Deletes a custom attribute mapping rule

```json
          {
            "title": "DeleteAttributeMapping - Deletes a custom attribute mapping rule",
            "input": {
              "profileId": "00000000-0000-0000-0000-000000000000",
              "specifiers": [
                "OU"
              ],
              "certificateField": "x509Subject"
            },
            "output": {
              "profile": {
                "acceptRoleSessionName": false,
                "attributeMappings": [
                  {
                    "mappingRules": [
                      {
                        "specifier": "CN"
                      }
                    ],
                    "certificateField": "x509Subject"
                  }
                ],
                "createdAt": "2021-07-19T15:55:25.986591Z",
                "createdBy": "arn:aws:sts::123456789012:assumed-role/Admin/DummyRole",
                "durationSeconds": 3600,
                "enabled": true,
                "managedPolicyArns": [],
                "name": "Dummy Profile",
                "profileArn": "arn:aws:rolesanywhere:us-east-1:123456789012:profile/00000000-0000-0000-0000-000000000000",
                "profileId": "00000000-0000-0000-0000-000000000000",
                "requireInstanceProperties": false,
                "roleArns": [
                  "arn:aws:iam::123456789012:role/DummyRole"
                ],
                "sessionPolicy": "",
                "updatedAt": "2021-07-19T15:55:25.986591Z"
              }
            }
          }
```

### `DeleteCrl`

- Deletes a certificate revocation list (CRL).<br>Required permissions: `rolesanywhere:DeleteCrl`.
- HTTP: `DELETE /crl/{crlId}`
- CLI: `aws rolesanywhere delete-crl`
- boto3: `delete_crl` (client `rolesanywhere`)
- IAM actions: `rolesanywhere:DeleteCrl`
- Idempotent

Request (`ScalarCrlRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `crlId` | string | uri | yes | length 1..1011; pattern `^([a-f0-9]{8}-([a-z0-9]{4}-){3}[a-z0-9]{12}\|arn:aws(-[^:]+)?:rolesanywhere(:.*){2}:(crl\|alias/crl)/.*)$` | The certificate revocation list (CRL) to act on. You can specify one of the following:<br>- The CRL ID.<br>- The CRL ARN.<br>- The alias ARN of the CRL.<br>An ARN must be for a CRL in your account and Region. |

Response (`CrlDetailResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `crl` | [CrlDetail](shapes-1.md#crldetail) | body |  | The state of the certificate revocation list (CRL) after a read or write operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `DeleteProfile`

- Deletes a profile.<br>Required permissions: `rolesanywhere:DeleteProfile`.
- HTTP: `DELETE /profile/{profileId}`
- CLI: `aws rolesanywhere delete-profile`
- boto3: `delete_profile` (client `rolesanywhere`)
- IAM actions: `rolesanywhere:DeleteProfile`
- Idempotent

Request (`ScalarProfileRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `profileId` | string | uri | yes | length 1..1011; pattern `^([a-f0-9]{8}-([a-z0-9]{4}-){3}[a-z0-9]{12}\|arn:aws(-[^:]+)?:rolesanywhere(:.*){2}:(profile\|alias/profile)/.*)$` | The profile to act on. You can specify one of the following:<br>- The profile ID.<br>- The profile ARN.<br>- The alias ARN of the profile.<br>An ARN must be for a profile in your account and Region. |

Response (`ProfileDetailResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `profile` | [ProfileDetail](shapes-1.md#profiledetail) | body |  | The state of the profile after a read or write operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `DeleteTrustAnchor`

- Deletes a trust anchor.<br>Required permissions: `rolesanywhere:DeleteTrustAnchor`.
- HTTP: `DELETE /trustanchor/{trustAnchorId}`
- CLI: `aws rolesanywhere delete-trust-anchor`
- boto3: `delete_trust_anchor` (client `rolesanywhere`)
- IAM actions: `rolesanywhere:DeleteTrustAnchor`
- Idempotent

Request (`ScalarTrustAnchorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `trustAnchorId` | string | uri | yes | length 1..1011; pattern `^([a-f0-9]{8}-([a-z0-9]{4}-){3}[a-z0-9]{12}\|arn:aws(-[^:]+)?:rolesanywhere(:.*){2}:(trust-anchor\|alias/trust-anchor)/.*)$` | The trust anchor to act on. You can specify one of the following:<br>- The trust anchor ID.<br>- The trust anchor ARN.<br>- The alias ARN of the trust anchor.<br>An ARN must be for a trust anchor in your account and Region. |

Response (`TrustAnchorDetailResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `trustAnchor` | [TrustAnchorDetail](shapes-1.md#trustanchordetail) | body |  | The state of the trust anchor after a read or write operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `DisableCrl`

- Disables a certificate revocation list (CRL).<br>Required permissions: `rolesanywhere:DisableCrl`.
- HTTP: `POST /crl/{crlId}/disable`
- CLI: `aws rolesanywhere disable-crl`
- boto3: `disable_crl` (client `rolesanywhere`)
- IAM actions: `rolesanywhere:DisableCrl`

Request (`ScalarCrlRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `crlId` | string | uri | yes | length 1..1011; pattern `^([a-f0-9]{8}-([a-z0-9]{4}-){3}[a-z0-9]{12}\|arn:aws(-[^:]+)?:rolesanywhere(:.*){2}:(crl\|alias/crl)/.*)$` | The certificate revocation list (CRL) to act on. You can specify one of the following:<br>- The CRL ID.<br>- The CRL ARN.<br>- The alias ARN of the CRL.<br>An ARN must be for a CRL in your account and Region. |

Response (`CrlDetailResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `crl` | [CrlDetail](shapes-1.md#crldetail) | body |  | The state of the certificate revocation list (CRL) after a read or write operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `DisableProfile`

- Disables a profile. When disabled, temporary credential requests with this profile fail.<br>Required permissions: `rolesanywhere:DisableProfile`.
- HTTP: `POST /profile/{profileId}/disable`
- CLI: `aws rolesanywhere disable-profile`
- boto3: `disable_profile` (client `rolesanywhere`)
- IAM actions: `rolesanywhere:DisableProfile`

Request (`ScalarProfileRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `profileId` | string | uri | yes | length 1..1011; pattern `^([a-f0-9]{8}-([a-z0-9]{4}-){3}[a-z0-9]{12}\|arn:aws(-[^:]+)?:rolesanywhere(:.*){2}:(profile\|alias/profile)/.*)$` | The profile to act on. You can specify one of the following:<br>- The profile ID.<br>- The profile ARN.<br>- The alias ARN of the profile.<br>An ARN must be for a profile in your account and Region. |

Response (`ProfileDetailResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `profile` | [ProfileDetail](shapes-1.md#profiledetail) | body |  | The state of the profile after a read or write operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `DisableTrustAnchor`

- Disables a trust anchor. When disabled, temporary credential requests specifying this trust anchor are unauthorized.<br>Required permissions: `rolesanywhere:DisableTrustAnchor`.
- HTTP: `POST /trustanchor/{trustAnchorId}/disable`
- CLI: `aws rolesanywhere disable-trust-anchor`
- boto3: `disable_trust_anchor` (client `rolesanywhere`)
- IAM actions: `rolesanywhere:DisableTrustAnchor`

Request (`ScalarTrustAnchorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `trustAnchorId` | string | uri | yes | length 1..1011; pattern `^([a-f0-9]{8}-([a-z0-9]{4}-){3}[a-z0-9]{12}\|arn:aws(-[^:]+)?:rolesanywhere(:.*){2}:(trust-anchor\|alias/trust-anchor)/.*)$` | The trust anchor to act on. You can specify one of the following:<br>- The trust anchor ID.<br>- The trust anchor ARN.<br>- The alias ARN of the trust anchor.<br>An ARN must be for a trust anchor in your account and Region. |

Response (`TrustAnchorDetailResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `trustAnchor` | [TrustAnchorDetail](shapes-1.md#trustanchordetail) | body |  | The state of the trust anchor after a read or write operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `EnableCrl`

- Enables a certificate revocation list (CRL). When enabled, certificates stored in the CRL are unauthorized to receive session credentials.<br>Required permissions: `rolesanywhere:EnableCrl`.
- HTTP: `POST /crl/{crlId}/enable`
- CLI: `aws rolesanywhere enable-crl`
- boto3: `enable_crl` (client `rolesanywhere`)
- IAM actions: `rolesanywhere:EnableCrl`

Request (`ScalarCrlRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `crlId` | string | uri | yes | length 1..1011; pattern `^([a-f0-9]{8}-([a-z0-9]{4}-){3}[a-z0-9]{12}\|arn:aws(-[^:]+)?:rolesanywhere(:.*){2}:(crl\|alias/crl)/.*)$` | The certificate revocation list (CRL) to act on. You can specify one of the following:<br>- The CRL ID.<br>- The CRL ARN.<br>- The alias ARN of the CRL.<br>An ARN must be for a CRL in your account and Region. |

Response (`CrlDetailResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `crl` | [CrlDetail](shapes-1.md#crldetail) | body |  | The state of the certificate revocation list (CRL) after a read or write operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `EnableProfile`

- Enables temporary credential requests for a profile.<br>Required permissions: `rolesanywhere:EnableProfile`.
- HTTP: `POST /profile/{profileId}/enable`
- CLI: `aws rolesanywhere enable-profile`
- boto3: `enable_profile` (client `rolesanywhere`)
- IAM actions: `rolesanywhere:EnableProfile`, `iam:PassRole`

Request (`ScalarProfileRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `profileId` | string | uri | yes | length 1..1011; pattern `^([a-f0-9]{8}-([a-z0-9]{4}-){3}[a-z0-9]{12}\|arn:aws(-[^:]+)?:rolesanywhere(:.*){2}:(profile\|alias/profile)/.*)$` | The profile to act on. You can specify one of the following:<br>- The profile ID.<br>- The profile ARN.<br>- The alias ARN of the profile.<br>An ARN must be for a profile in your account and Region. |

Response (`ProfileDetailResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `profile` | [ProfileDetail](shapes-1.md#profiledetail) | body |  | The state of the profile after a read or write operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `EnableTrustAnchor`

- Enables a trust anchor. When enabled, certificates in the trust anchor chain are authorized for trust validation.<br>Required permissions: `rolesanywhere:EnableTrustAnchor`.
- HTTP: `POST /trustanchor/{trustAnchorId}/enable`
- CLI: `aws rolesanywhere enable-trust-anchor`
- boto3: `enable_trust_anchor` (client `rolesanywhere`)
- IAM actions: `rolesanywhere:EnableTrustAnchor`

Request (`ScalarTrustAnchorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `trustAnchorId` | string | uri | yes | length 1..1011; pattern `^([a-f0-9]{8}-([a-z0-9]{4}-){3}[a-z0-9]{12}\|arn:aws(-[^:]+)?:rolesanywhere(:.*){2}:(trust-anchor\|alias/trust-anchor)/.*)$` | The trust anchor to act on. You can specify one of the following:<br>- The trust anchor ID.<br>- The trust anchor ARN.<br>- The alias ARN of the trust anchor.<br>An ARN must be for a trust anchor in your account and Region. |

Response (`TrustAnchorDetailResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `trustAnchor` | [TrustAnchorDetail](shapes-1.md#trustanchordetail) | body |  | The state of the trust anchor after a read or write operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `GetCrl`

- Gets a certificate revocation list (CRL).<br>Required permissions: `rolesanywhere:GetCrl`.
- HTTP: `GET /crl/{crlId}`
- CLI: `aws rolesanywhere get-crl`
- boto3: `get_crl` (client `rolesanywhere`)
- IAM actions: `rolesanywhere:GetCrl`
- Read-only

Request (`ScalarCrlRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `crlId` | string | uri | yes | length 1..1011; pattern `^([a-f0-9]{8}-([a-z0-9]{4}-){3}[a-z0-9]{12}\|arn:aws(-[^:]+)?:rolesanywhere(:.*){2}:(crl\|alias/crl)/.*)$` | The certificate revocation list (CRL) to act on. You can specify one of the following:<br>- The CRL ID.<br>- The CRL ARN.<br>- The alias ARN of the CRL.<br>An ARN must be for a CRL in your account and Region. |

Response (`CrlDetailResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `crl` | [CrlDetail](shapes-1.md#crldetail) | body |  | The state of the certificate revocation list (CRL) after a read or write operation. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `GetProfile`

- Gets a profile.<br>Required permissions: `rolesanywhere:GetProfile`.
- HTTP: `GET /profile/{profileId}`
- CLI: `aws rolesanywhere get-profile`
- boto3: `get_profile` (client `rolesanywhere`)
- IAM actions: `rolesanywhere:GetProfile`
- Read-only

Request (`ScalarProfileRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `profileId` | string | uri | yes | length 1..1011; pattern `^([a-f0-9]{8}-([a-z0-9]{4}-){3}[a-z0-9]{12}\|arn:aws(-[^:]+)?:rolesanywhere(:.*){2}:(profile\|alias/profile)/.*)$` | The profile to act on. You can specify one of the following:<br>- The profile ID.<br>- The profile ARN.<br>- The alias ARN of the profile.<br>An ARN must be for a profile in your account and Region. |

Response (`ProfileDetailResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `profile` | [ProfileDetail](shapes-1.md#profiledetail) | body |  | The state of the profile after a read or write operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `GetSubject`

- Gets a subject, which associates a certificate identity with authentication attempts. The subject stores auditing information such as the status of the last authentication attempt, the certificate data used in the attempt, and the last time the associated identity attempted authentication.<br>Required permissions: `rolesanywhere:GetSubject`.
- HTTP: `GET /subject/{subjectId}`
- CLI: `aws rolesanywhere get-subject`
- boto3: `get_subject` (client `rolesanywhere`)
- IAM actions: `rolesanywhere:GetSubject`
- Read-only

Request (`ScalarSubjectRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `subjectId` | string | uri | yes | length 36..36; pattern `[a-f0-9]{8}-([a-z0-9]{4}-){3}[a-z0-9]{12}` | The unique identifier of the subject. |

Response (`SubjectDetailResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `subject` | [SubjectDetail](shapes-1.md#subjectdetail) | body |  | The state of the subject after a read or write operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception)

### `GetTrustAnchor`

- Gets a trust anchor.<br>Required permissions: `rolesanywhere:GetTrustAnchor`.
- HTTP: `GET /trustanchor/{trustAnchorId}`
- CLI: `aws rolesanywhere get-trust-anchor`
- boto3: `get_trust_anchor` (client `rolesanywhere`)
- IAM actions: `rolesanywhere:GetTrustAnchor`
- Read-only

Request (`ScalarTrustAnchorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `trustAnchorId` | string | uri | yes | length 1..1011; pattern `^([a-f0-9]{8}-([a-z0-9]{4}-){3}[a-z0-9]{12}\|arn:aws(-[^:]+)?:rolesanywhere(:.*){2}:(trust-anchor\|alias/trust-anchor)/.*)$` | The trust anchor to act on. You can specify one of the following:<br>- The trust anchor ID.<br>- The trust anchor ARN.<br>- The alias ARN of the trust anchor.<br>An ARN must be for a trust anchor in your account and Region. |

Response (`TrustAnchorDetailResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `trustAnchor` | [TrustAnchorDetail](shapes-1.md#trustanchordetail) | body |  | The state of the trust anchor after a read or write operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ValidationException`](shapes-1.md#validationexception)

### `ImportCrl`

- Imports the certificate revocation list (CRL). A CRL is a list of certificates that have been revoked by the issuing certificate Authority (CA).In order to be properly imported, a CRL must be in PEM format. IAM Roles Anywhere validates against the CRL before issuing credentials.<br>Required permissions: `rolesanywhere:ImportCrl`.
- HTTP: `POST /crls` (success 201)
- CLI: `aws rolesanywhere import-crl`
- boto3: `import_crl` (client `rolesanywhere`)
- IAM actions: `rolesanywhere:ImportCrl`, `rolesanywhere:TagResource`

Request (`ImportCrlRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 1..255; pattern `^[ a-zA-Z0-9-_]*$` | The name of the certificate revocation list (CRL). |
| `crlData` | blob | body | yes | length 1..300000 | The x509 v3 specified certificate revocation list (CRL). |
| `enabled` | boolean | body | no |  | Specifies whether the certificate revocation list (CRL) is enabled. |
| `tags` | list<[Tag](shapes-1.md#tag)> | body | no | length 0..200 | A list of tags to attach to the certificate revocation list (CRL). |
| `trustAnchorArn` | string | body | yes | length 1..1011; pattern `^arn:aws(-[^:]+)?:rolesanywhere(:.*){2}(:trust-anchor.*\|:alias/trust-anchor/.*)$` | The ARN of the trust anchor that the certificate revocation list (CRL) provides revocation for. Specify the trust anchor ARN that contains the trust anchor ID. This parameter doesn't support alias ARNs. If you specify an alias ARN, the request fails with `ResourceNotFoundException`. |
| `aliasName` | string | body | no | length 0..256; pattern `^(?!.*//)([A-Za-z]([A-Za-z0-9_/-]*[A-Za-z0-9_-])?)?$` | An alias for the certificate revocation list (CRL). When you set an alias, the response includes the alias ARN of the CRL in `aliasArn`.<br>An alias name contains 1 to 256 characters. It must begin with a letter (A-Z or a-z). It can contain only letters (A-Z and a-z), numbers (0-9), underscores (\_), hyphens (-), and forward slashes (/). A forward slash can appear only between two other characters, so an alias name can't end with a forward slash or contain two in a row. Alias names that begin with `aws/`, in any combination of uppercase and lowercase letters, are reserved. Alias names are case sensitive.<br>The alias name must be unique among resources of the same type in your account and Region. If another resource of the same type already has the alias, the request fails with a `ValidationException`. An invalid or reserved alias name also causes a `ValidationException`.<br>If you omit this parameter or specify an empty string, the resource is created without an alias. |

Response (`CrlDetailResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `crl` | [CrlDetail](shapes-1.md#crldetail) | body |  | The state of the certificate revocation list (CRL) after a read or write operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListCrls`

- Lists all certificate revocation lists (CRL) in the authenticated account and Amazon Web Services Region.<br>Required permissions: `rolesanywhere:ListCrls`.
- HTTP: `GET /crls`
- CLI: `aws rolesanywhere list-crls`
- boto3: `list_crls` (client `rolesanywhere`)
- IAM actions: `rolesanywhere:ListCrls`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `crls`
- Read-only

Request (`ListRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length 1..10000 | A token that indicates where the output should continue from, if a previous request did not show all results. To get the next results, make the request again with this value. |
| `pageSize` | integer | query `pageSize` | no |  | The number of resources in the paginated list. |

Response (`ListCrlsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body |  | A token that indicates where the output should continue from, if a previous request did not show all results. To get the next results, make the request again with this value. |
| `crls` | list<[CrlDetail](shapes-1.md#crldetail)> | body |  | A list of certificate revocation lists (CRL). |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListProfiles`

- Lists all profiles in the authenticated account and Amazon Web Services Region.<br>Required permissions: `rolesanywhere:ListProfiles`.
- HTTP: `GET /profiles`
- CLI: `aws rolesanywhere list-profiles`
- boto3: `list_profiles` (client `rolesanywhere`)
- IAM actions: `rolesanywhere:ListProfiles`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `profiles`
- Read-only

Request (`ListRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length 1..10000 | A token that indicates where the output should continue from, if a previous request did not show all results. To get the next results, make the request again with this value. |
| `pageSize` | integer | query `pageSize` | no |  | The number of resources in the paginated list. |

Response (`ListProfilesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body |  | A token that indicates where the output should continue from, if a previous request did not show all results. To get the next results, make the request again with this value. |
| `profiles` | list<[ProfileDetail](shapes-1.md#profiledetail)> | body |  | A list of profiles. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListSubjects`

- Lists the subjects in the authenticated account and Amazon Web Services Region.<br>Required permissions: `rolesanywhere:ListSubjects`.
- HTTP: `GET /subjects`
- CLI: `aws rolesanywhere list-subjects`
- boto3: `list_subjects` (client `rolesanywhere`)
- IAM actions: `rolesanywhere:ListSubjects`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `subjects`
- Read-only

Request (`ListRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length 1..10000 | A token that indicates where the output should continue from, if a previous request did not show all results. To get the next results, make the request again with this value. |
| `pageSize` | integer | query `pageSize` | no |  | The number of resources in the paginated list. |

Response (`ListSubjectsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `subjects` | list<[SubjectSummary](shapes-1.md#subjectsummary)> | body |  | A list of subjects. |
| `nextToken` | string | body |  | A token that indicates where the output should continue from, if a previous request did not show all results. To get the next results, make the request again with this value. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- Lists the tags attached to the resource.<br>Required permissions: `rolesanywhere:ListTagsForResource`.
- HTTP: `GET /ListTagsForResource`
- CLI: `aws rolesanywhere list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `rolesanywhere`)
- IAM actions: `rolesanywhere:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | query `resourceArn` | yes | length 1..1011 | The ARN of the resource. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tags` | list<[Tag](shapes-1.md#tag)> | body | length 0..200 | A list of tags attached to the resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTrustAnchors`

- Lists the trust anchors in the authenticated account and Amazon Web Services Region.<br>Required permissions: `rolesanywhere:ListTrustAnchors`.
- HTTP: `GET /trustanchors`
- CLI: `aws rolesanywhere list-trust-anchors`
- boto3: `list_trust_anchors` (client `rolesanywhere`)
- IAM actions: `rolesanywhere:ListTrustAnchors`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `trustAnchors`
- Read-only

Request (`ListRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length 1..10000 | A token that indicates where the output should continue from, if a previous request did not show all results. To get the next results, make the request again with this value. |
| `pageSize` | integer | query `pageSize` | no |  | The number of resources in the paginated list. |

Response (`ListTrustAnchorsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body |  | A token that indicates where the output should continue from, if a previous request did not show all results. To get the next results, make the request again with this value. |
| `trustAnchors` | list<[TrustAnchorDetail](shapes-1.md#trustanchordetail)> | body |  | A list of trust anchors. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ValidationException`](shapes-1.md#validationexception)

### `PutAttributeMapping`

- Put an entry in the attribute mapping rules that will be enforced by a given profile. A mapping specifies a certificate field and one or more specifiers that have contextual meanings.
- HTTP: `PUT /profiles/{profileId}/mappings`
- CLI: `aws rolesanywhere put-attribute-mapping`
- boto3: `put_attribute_mapping` (client `rolesanywhere`)
- IAM actions: `rolesanywhere:PutAttributeMapping`
- Idempotent

Request (`PutAttributeMappingRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `profileId` | string | uri | yes | length 1..1011; pattern `^([a-f0-9]{8}-([a-z0-9]{4}-){3}[a-z0-9]{12}\|arn:aws(-[^:]+)?:rolesanywhere(:.*){2}:(profile\|alias/profile)/.*)$` | The profile to act on. You can specify one of the following:<br>- The profile ID.<br>- The profile ARN.<br>- The alias ARN of the profile.<br>An ARN must be for a profile in your account and Region. |
| `certificateField` | string | body | yes |  | Fields (x509Subject, x509Issuer and x509SAN) within X.509 certificates. |
| `mappingRules` | list<[MappingRule](shapes-1.md#mappingrule)> | body | yes |  | A list of mapping entries for every supported specifier or sub-field. |

Response (`PutAttributeMappingResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `profile` | [ProfileDetail](shapes-1.md#profiledetail) | body |  | The state of the profile after a read or write operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `PutAttributeMapping`, lines 1800-1840 of the model file, verbatim): PutAttributeMapping - Adds a custom attribute mapping rule

```json
          {
            "title": "PutAttributeMapping - Adds a custom attribute mapping rule",
            "input": {
              "profileId": "00000000-0000-0000-0000-000000000000",
              "mappingRules": [
                {
                  "specifier": "CN"
                }
              ],
              "certificateField": "x509Subject"
            },
            "output": {
              "profile": {
                "acceptRoleSessionName": false,
                "attributeMappings": [
                  {
                    "mappingRules": [
                      {
                        "specifier": "CN"
                      }
                    ],
                    "certificateField": "x509Subject"
                  }
                ],
                "createdAt": "2021-07-19T15:55:25.986591Z",
                "createdBy": "arn:aws:sts::123456789012:assumed-role/Admin/DummyRole",
                "durationSeconds": 3600,
                "enabled": true,
                "managedPolicyArns": [],
                "name": "Dummy Profile",
                "profileArn": "arn:aws:rolesanywhere:us-east-1:123456789012:profile/00000000-0000-0000-0000-000000000000",
                "profileId": "00000000-0000-0000-0000-000000000000",
                "requireInstanceProperties": false,
                "roleArns": [
                  "arn:aws:iam::123456789012:role/DummyRole"
                ],
                "sessionPolicy": "",
                "updatedAt": "2021-07-19T15:55:25.986591Z"
              }
            }
          }
```

### `PutNotificationSettings`

- Attaches a list of notification settings to a trust anchor.<br>A notification setting includes information such as event name, threshold, status of the notification setting, and the channel to notify.<br>Required permissions: `rolesanywhere:PutNotificationSettings`.
- HTTP: `PATCH /put-notifications-settings`
- CLI: `aws rolesanywhere put-notification-settings`
- boto3: `put_notification_settings` (client `rolesanywhere`)
- IAM actions: `rolesanywhere:PutNotificationSettings`

Request (`PutNotificationSettingsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `trustAnchorId` | string | body | yes | length 36..36; pattern `[a-f0-9]{8}-([a-z0-9]{4}-){3}[a-z0-9]{12}` | The unique identifier of the trust anchor. |
| `notificationSettings` | list<[NotificationSetting](shapes-1.md#notificationsetting)> | body | yes | length 0..50 | A list of notification settings to be associated to the trust anchor. |

Response (`PutNotificationSettingsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `trustAnchor` | [TrustAnchorDetail](shapes-1.md#trustanchordetail) | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `PutNotificationSettings`, lines 1919-1963 of the model file, verbatim): PutNotificationSettings - Adds custom notification settings

```json
          {
            "title": "PutNotificationSettings - Adds custom notification settings",
            "input": {
              "trustAnchorId": "c2505e61-2fc1-4a18-9fcf-94e18a22928b",
              "notificationSettings": [
                {
                  "event": "END_ENTITY_CERTIFICATE_EXPIRY",
                  "enabled": true,
                  "threshold": 10
                }
              ]
            },
            "output": {
              "trustAnchor": {
                "trustAnchorId": "c2505e61-2fc1-4a18-9fcf-94e18a22928b",
                "trustAnchorArn": "arn:aws:rolesanywhere:us-west-2:123456789012:trust-anchor/c2505e61-2fc1-4a18-9fcf-94e18a22928b",
                "name": "PutNotificationSettings - TA with PCA - example",
                "enabled": true,
                "notificationSettings": [
                  {
                    "event": "CA_CERTIFICATE_EXPIRY",
                    "channel": "ALL",
                    "configuredBy": "rolesanywhere.amazonaws.com",
                    "enabled": true,
                    "threshold": 45
                  },
                  {
                    "event": "END_ENTITY_CERTIFICATE_EXPIRY",
                    "channel": "ALL",
                    "configuredBy": "123456789012",
                    "enabled": true,
                    "threshold": 10
                  }
                ],
                "source": {
                  "sourceType": "AWS_ACM_PCA",
                  "sourceData": {
                    "acmPcaArn": "arn:aws:acm-pca:us-west-2:123456789012:certificate-authority/123abc00-1233-12b3-1a33-54cb9c1ce2f3"
                  }
                },
                "updatedAt": "2021-07-19T15:55:25.986591Z",
                "createdAt": "2021-07-19T15:55:25.986591Z"
              }
            }
          }
```

### `ResetNotificationSettings`

- Resets the custom notification setting to IAM Roles Anywhere default setting.<br>Required permissions: `rolesanywhere:ResetNotificationSettings`.
- HTTP: `PATCH /reset-notifications-settings`
- CLI: `aws rolesanywhere reset-notification-settings`
- boto3: `reset_notification_settings` (client `rolesanywhere`)
- IAM actions: `rolesanywhere:ResetNotificationSettings`

Request (`ResetNotificationSettingsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `trustAnchorId` | string | body | yes | length 36..36; pattern `[a-f0-9]{8}-([a-z0-9]{4}-){3}[a-z0-9]{12}` | The unique identifier of the trust anchor. |
| `notificationSettingKeys` | list<[NotificationSettingKey](shapes-1.md#notificationsettingkey)> | body | yes | length 0..50 | A list of notification setting keys to reset. A notification setting key includes the event and the channel. |

Response (`ResetNotificationSettingsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `trustAnchor` | [TrustAnchorDetail](shapes-1.md#trustanchordetail) | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `ResetNotificationSettings`, lines 2032-2074 of the model file, verbatim): ResetNotificationSettings - Resets to IAM Roles Anywhere defined default notification settings

```json
          {
            "title": "ResetNotificationSettings - Resets to IAM Roles Anywhere defined default notification settings",
            "input": {
              "trustAnchorId": "c2505e61-2fc1-4a18-9fcf-94e18a22928b",
              "notificationSettingKeys": [
                {
                  "event": "END_ENTITY_CERTIFICATE_EXPIRY"
                }
              ]
            },
            "output": {
              "trustAnchor": {
                "trustAnchorId": "c2505e61-2fc1-4a18-9fcf-94e18a22928b",
                "trustAnchorArn": "arn:aws:rolesanywhere:us-west-2:123456789012:trust-anchor/c2505e61-2fc1-4a18-9fcf-94e18a22928b",
                "name": "ResetNotificationSettings - TA with PCA - example",
                "enabled": true,
                "notificationSettings": [
                  {
                    "event": "CA_CERTIFICATE_EXPIRY",
                    "channel": "ALL",
                    "configuredBy": "rolesanywhere.amazonaws.com",
                    "enabled": true,
                    "threshold": 45
                  },
                  {
                    "event": "END_ENTITY_CERTIFICATE_EXPIRY",
                    "channel": "ALL",
                    "configuredBy": "123456789012",
                    "enabled": true,
                    "threshold": 45
                  }
                ],
                "source": {
                  "sourceType": "AWS_ACM_PCA",
                  "sourceData": {
                    "acmPcaArn": "arn:aws:acm-pca:us-west-2:123456789012:certificate-authority/123abc00-1233-12b3-1a33-54cb9c1ce2f3"
                  }
                },
                "updatedAt": "2021-07-19T15:55:25.986591Z",
                "createdAt": "2021-07-19T15:55:25.986591Z"
              }
            }
          }
```

### `TagResource`

- Attaches tags to a resource.<br>Required permissions: `rolesanywhere:TagResource`.
- HTTP: `POST /TagResource` (success 201)
- CLI: `aws rolesanywhere tag-resource`
- boto3: `tag_resource` (client `rolesanywhere`)
- IAM actions: `rolesanywhere:TagResource`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | body | yes | length 1..1011 | The ARN of the resource. |
| `tags` | list<[Tag](shapes-1.md#tag)> | body | yes | length 0..200 | The tags to attach to the resource. |

Response (`TagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyTagsException`](shapes-1.md#toomanytagsexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Removes tags from the resource.<br>Required permissions: `rolesanywhere:UntagResource`.
- HTTP: `POST /UntagResource` (success 200)
- CLI: `aws rolesanywhere untag-resource`
- boto3: `untag_resource` (client `rolesanywhere`)
- IAM actions: `rolesanywhere:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | body | yes | length 1..1011 | The ARN of the resource. |
| `tagKeys` | list<string> | body | yes | length 0..200 | A list of keys. Tag keys are the unique identifiers of tags. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateCrl`

- Updates the certificate revocation list (CRL). A CRL is a list of certificates that have been revoked by the issuing certificate authority (CA). IAM Roles Anywhere validates against the CRL before issuing credentials.<br>Required permissions: `rolesanywhere:UpdateCrl`.
- HTTP: `PATCH /crl/{crlId}`
- CLI: `aws rolesanywhere update-crl`
- boto3: `update_crl` (client `rolesanywhere`)
- IAM actions: `rolesanywhere:UpdateCrl`

Request (`UpdateCrlRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `crlId` | string | uri | yes | length 1..1011; pattern `^([a-f0-9]{8}-([a-z0-9]{4}-){3}[a-z0-9]{12}\|arn:aws(-[^:]+)?:rolesanywhere(:.*){2}:(crl\|alias/crl)/.*)$` | The certificate revocation list (CRL) to act on. You can specify one of the following:<br>- The CRL ID.<br>- The CRL ARN.<br>- The alias ARN of the CRL.<br>An ARN must be for a CRL in your account and Region. |
| `name` | string | body | no | length 1..255; pattern `^[ a-zA-Z0-9-_]*$` | The name of the Crl. |
| `crlData` | blob | body | no | length 1..300000 | The x509 v3 specified certificate revocation list (CRL). |
| `aliasName` | string | body | no | length 0..256; pattern `^(?!.*//)([A-Za-z]([A-Za-z0-9_/-]*[A-Za-z0-9_-])?)?$` | The alias for the certificate revocation list (CRL).<br>You can use this parameter in the following ways:<br>- To set or change the alias, specify the new alias name. After the change, the previous alias ARN no longer identifies the resource. You can then assign the previous alias to another resource of the same type. A change can take a short time to take effect for requests that use an alias ARN.<br>- To remove the alias, specify an empty string.<br>- To keep the current alias, omit this parameter.<br>An alias name contains 1 to 256 characters. It must begin with a letter (A-Z or a-z). It can contain only letters (A-Z and a-z), numbers (0-9), underscores (\_), hyphens (-), and forward slashes (/). A forward slash can appear only between two other characters, so an alias name can't end with a forward slash or contain two in a row. Alias names that begin with `aws/`, in any combination of uppercase and lowercase letters, are reserved. Alias names are case sensitive.<br>The alias name must be unique among resources of the same type in your account and Region. If another resource of the same type already has the alias, the request fails with a `ValidationException`. An invalid or reserved alias name also causes a `ValidationException`. |

Response (`CrlDetailResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `crl` | [CrlDetail](shapes-1.md#crldetail) | body |  | The state of the certificate revocation list (CRL) after a read or write operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateProfile`

- Updates a profile, a list of the roles that IAM Roles Anywhere service is trusted to assume. You use profiles to intersect permissions with IAM managed policies.<br>Required permissions: `rolesanywhere:UpdateProfile`.
- HTTP: `PATCH /profile/{profileId}`
- CLI: `aws rolesanywhere update-profile`
- boto3: `update_profile` (client `rolesanywhere`)
- IAM actions: `rolesanywhere:UpdateProfile`, `iam:PassRole`
- Idempotent

Request (`UpdateProfileRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `profileId` | string | uri | yes | length 1..1011; pattern `^([a-f0-9]{8}-([a-z0-9]{4}-){3}[a-z0-9]{12}\|arn:aws(-[^:]+)?:rolesanywhere(:.*){2}:(profile\|alias/profile)/.*)$` | The profile to act on. You can specify one of the following:<br>- The profile ID.<br>- The profile ARN.<br>- The alias ARN of the profile.<br>An ARN must be for a profile in your account and Region. |
| `name` | string | body | no | length 1..255; pattern `^[ a-zA-Z0-9-_]*$` | The name of the profile. |
| `sessionPolicy` | string | body | no | length 1..100000 | A session policy that applies to the trust boundary of the vended session credentials. |
| `roleArns` | list<string> | body | no | length 0..250 | A list of IAM roles that this profile can assume in a temporary credential request. |
| `managedPolicyArns` | list<string> | body | no | length 0..50 | A list of managed policy ARNs that apply to the vended session credentials. |
| `durationSeconds` | integer | body | no | range 900..43200 | Used to determine how long sessions vended using this profile are valid for. See the `Expiration` section of the [CreateSession API documentation](https://docs.aws.amazon.com/rolesanywhere/latest/userguide/authentication-create-session.html#credentials-object) page for more details. In requests, if this value is not provided, the default value will be 3600. |
| `acceptRoleSessionName` | boolean | body | no |  | Used to determine if a custom role session name will be accepted in a temporary credential request. |
| `aliasName` | string | body | no | length 0..256; pattern `^(?!.*//)([A-Za-z]([A-Za-z0-9_/-]*[A-Za-z0-9_-])?)?$` | The alias for the profile.<br>You can use this parameter in the following ways:<br>- To set or change the alias, specify the new alias name. After the change, the previous alias ARN no longer identifies the resource. You can then assign the previous alias to another resource of the same type. A change can take a short time to take effect for requests that use an alias ARN.<br>- To remove the alias, specify an empty string.<br>- To keep the current alias, omit this parameter.<br>An alias name contains 1 to 256 characters. It must begin with a letter (A-Z or a-z). It can contain only letters (A-Z and a-z), numbers (0-9), underscores (\_), hyphens (-), and forward slashes (/). A forward slash can appear only between two other characters, so an alias name can't end with a forward slash or contain two in a row. Alias names that begin with `aws/`, in any combination of uppercase and lowercase letters, are reserved. Alias names are case sensitive.<br>The alias name must be unique among resources of the same type in your account and Region. If another resource of the same type already has the alias, the request fails with a `ValidationException`. An invalid or reserved alias name also causes a `ValidationException`. |
| `tipConfiguration` | [TipConfiguration](shapes-1.md#tipconfiguration) | body | no |  | The trusted identity propagation (TIP) settings for the profile. The settings that you specify replace the current settings, and a field that you omit returns to its default. If you omit this parameter, the TIP settings don't change. |

Response (`ProfileDetailResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `profile` | [ProfileDetail](shapes-1.md#profiledetail) | body |  | The state of the profile after a read or write operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateTrustAnchor`

- Updates a trust anchor. You establish trust between IAM Roles Anywhere and your certificate authority (CA) by configuring a trust anchor. You can define a trust anchor as a reference to an Private Certificate Authority (Private CA) or by uploading a CA certificate. Your Amazon Web Services workloads can authenticate with the trust anchor using certificates issued by the CA in exchange for temporary Amazon Web Services credentials.<br>Required permissions: `rolesanywhere:UpdateTrustAnchor`.
- HTTP: `PATCH /trustanchor/{trustAnchorId}`
- CLI: `aws rolesanywhere update-trust-anchor`
- boto3: `update_trust_anchor` (client `rolesanywhere`)
- IAM actions: `rolesanywhere:UpdateTrustAnchor`
- Idempotent

Request (`UpdateTrustAnchorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `trustAnchorId` | string | uri | yes | length 1..1011; pattern `^([a-f0-9]{8}-([a-z0-9]{4}-){3}[a-z0-9]{12}\|arn:aws(-[^:]+)?:rolesanywhere(:.*){2}:(trust-anchor\|alias/trust-anchor)/.*)$` | The trust anchor to act on. You can specify one of the following:<br>- The trust anchor ID.<br>- The trust anchor ARN.<br>- The alias ARN of the trust anchor.<br>An ARN must be for a trust anchor in your account and Region. |
| `name` | string | body | no | length 1..255; pattern `^[ a-zA-Z0-9-_]*$` | The name of the trust anchor. |
| `source` | [Source](shapes-1.md#source) | body | no |  | The trust anchor type and its related certificate data. |
| `crlDpRevocationEnabled` | boolean | body | no |  | Specifies whether the trust anchor checks certificate revocation status against CRL distribution points. |
| `aliasName` | string | body | no | length 0..256; pattern `^(?!.*//)([A-Za-z]([A-Za-z0-9_/-]*[A-Za-z0-9_-])?)?$` | The alias for the trust anchor.<br>You can use this parameter in the following ways:<br>- To set or change the alias, specify the new alias name. After the change, the previous alias ARN no longer identifies the resource. You can then assign the previous alias to another resource of the same type. A change can take a short time to take effect for requests that use an alias ARN.<br>- To remove the alias, specify an empty string.<br>- To keep the current alias, omit this parameter.<br>An alias name contains 1 to 256 characters. It must begin with a letter (A-Z or a-z). It can contain only letters (A-Z and a-z), numbers (0-9), underscores (\_), hyphens (-), and forward slashes (/). A forward slash can appear only between two other characters, so an alias name can't end with a forward slash or contain two in a row. Alias names that begin with `aws/`, in any combination of uppercase and lowercase letters, are reserved. Alias names are case sensitive.<br>The alias name must be unique among resources of the same type in your account and Region. If another resource of the same type already has the alias, the request fails with a `ValidationException`. An invalid or reserved alias name also causes a `ValidationException`. |

Response (`TrustAnchorDetailResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `trustAnchor` | [TrustAnchorDetail](shapes-1.md#trustanchordetail) | body |  | The state of the trust anchor after a read or write operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/rolesanywhere/service/2018-05-10/rolesanywhere-2018-05-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_rolesanywhere.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/rolesanywhere/2018-05-10/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/rolesanywhere/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
