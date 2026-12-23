---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/mailmanager/service/2023-10-17/mailmanager-2023-10-17.json
---

# MailManager operations (mailmanager) (part 1/2)

## Signature / Usage

Operations of `mailmanager` (sdkId `MailManager`, protocol `awsJson1_0`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `CreateAddonInstance`

- Creates an Add On instance for the subscription indicated in the request. The resulting Amazon Resource Name (ARN) can be used in a conditional statement for a rule set or traffic policy.
- HTTP: `POST /` with `X-Amz-Target: MailManagerSvc.CreateAddonInstance`
- CLI: `aws mailmanager create-addon-instance`
- boto3: `create_addon_instance` (client `mailmanager`)
- IAM actions: `ses:CreateAddonInstance`, `ses:TagResource`
- Idempotent

Request (`CreateAddonInstanceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientToken` | string | no | length 1..128 | A unique token that Amazon SES uses to recognize subsequent retries of the same request. |
| `AddonSubscriptionId` | string | yes | length 4..67; pattern `^as-[a-zA-Z0-9]{1,64}$` | The unique ID of a previously created subscription that an Add On instance is created for. You can only have one instance per subscription. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | The tags used to organize, track, or control access for the resource. For example, { "tags": {"key1":"value1", "key2":"value2"} }. |

Response (`CreateAddonInstanceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AddonInstanceId` | string | length 4..67; pattern `^ai-[a-zA-Z0-9]{1,64}$` | The unique ID of the Add On instance created by this API. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateAddonSubscription`

- Creates a subscription for an Add On representing the acceptance of its terms of use and additional pricing. The subscription can then be used to create an instance for use in rule sets or traffic policies.
- HTTP: `POST /` with `X-Amz-Target: MailManagerSvc.CreateAddonSubscription`
- CLI: `aws mailmanager create-addon-subscription`
- boto3: `create_addon_subscription` (client `mailmanager`)
- IAM actions: `ses:CreateAddonSubscription`, `ses:TagResource`
- Idempotent

Request (`CreateAddonSubscriptionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientToken` | string | no | length 1..128 | A unique token that Amazon SES uses to recognize subsequent retries of the same request. |
| `AddonName` | string | yes |  | The name of the Add On to subscribe to. You can only have one subscription for each Add On name. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | The tags used to organize, track, or control access for the resource. For example, { "tags": {"key1":"value1", "key2":"value2"} }. |

Response (`CreateAddonSubscriptionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AddonSubscriptionId` | string | length 4..67; pattern `^as-[a-zA-Z0-9]{1,64}$` | The unique ID of the Add On subscription created by this API. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateAddressList`

- Creates a new address list.
- HTTP: `POST /` with `X-Amz-Target: MailManagerSvc.CreateAddressList`
- CLI: `aws mailmanager create-address-list`
- boto3: `create_address_list` (client `mailmanager`)
- IAM actions: `ses:CreateAddressList`, `ses:TagResource`
- Idempotent

Request (`CreateAddressListRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientToken` | string | no | length 1..128 | A unique token that Amazon SES uses to recognize subsequent retries of the same request. |
| `AddressListName` | string | yes | length 1..255; pattern `^[a-zA-Z0-9_.-]+$` | A user-friendly name for the address list. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | The tags used to organize, track, or control access for the resource. For example, { "tags": {"key1":"value1", "key2":"value2"} }. |

Response (`CreateAddressListResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AddressListId` | string | length 1..255; pattern `^[a-zA-Z0-9-]+$` | The identifier of the created address list. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateAddressListImportJob`

- Creates an import job for an address list.
- HTTP: `POST /` with `X-Amz-Target: MailManagerSvc.CreateAddressListImportJob`
- CLI: `aws mailmanager create-address-list-import-job`
- boto3: `create_address_list_import_job` (client `mailmanager`)
- IAM actions: `ses:CreateAddressListImportJob`
- Idempotent

Request (`CreateAddressListImportJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientToken` | string | no | length 1..128 | A unique token that Amazon SES uses to recognize subsequent retries of the same request. |
| `AddressListId` | string | yes | length 1..255; pattern `^[a-zA-Z0-9-]+$` | The unique identifier of the address list for importing addresses to. |
| `Name` | string | yes | length 1..255; pattern `^[a-zA-Z0-9_.-]+$` | A user-friendly name for the import job. |
| `ImportDataFormat` | [ImportDataFormat](shapes-1.md#importdataformat) | yes |  | The format of the input for an import job. |

Response (`CreateAddressListImportJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobId` | string | length 1..255; pattern `^[a-zA-Z0-9-]+$` | The identifier of the created import job. |
| `PreSignedUrl` | string | sensitive | The pre-signed URL target for uploading the input file. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateArchive`

- Creates a new email archive resource for storing and retaining emails.
- HTTP: `POST /` with `X-Amz-Target: MailManagerSvc.CreateArchive`
- CLI: `aws mailmanager create-archive`
- boto3: `create_archive` (client `mailmanager`)
- IAM actions: `ses:CreateArchive`, `ses:TagResource`
- Idempotent

Request (`CreateArchiveRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientToken` | string | no | length 1..128 | A unique token Amazon SES uses to recognize retries of this request. |
| `ArchiveName` | string | yes | length 1..64; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*[a-zA-Z0-9]$` | A unique name for the new archive. |
| `Retention` | [ArchiveRetention](shapes-1.md#archiveretention) | no |  | The period for retaining emails in the archive before automatic deletion. |
| `KmsKeyArn` | string | no | pattern `^arn:aws(\|-cn\|-us-gov\|-eusc):kms:[a-z0-9-]{1,20}:[0-9]{12}:(key\|alias)/.+$` | The Amazon Resource Name (ARN) of the KMS key for encrypting emails in the archive. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | The tags used to organize, track, or control access for the resource. For example, { "tags": {"key1":"value1", "key2":"value2"} }. |

Response (`CreateArchiveResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ArchiveId` | string | length 1..66 | The unique identifier for the newly created archive. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateIngressPoint`

- Provision a new ingress endpoint resource.
- HTTP: `POST /` with `X-Amz-Target: MailManagerSvc.CreateIngressPoint`
- CLI: `aws mailmanager create-ingress-point`
- boto3: `create_ingress_point` (client `mailmanager`)
- IAM actions: `ses:CreateIngressPoint`, `ses:TagResource`
- Idempotent

Request (`CreateIngressPointRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientToken` | string | no | length 1..128 | A unique token that Amazon SES uses to recognize subsequent retries of the same request. |
| `IngressPointName` | string | yes | length 3..63; pattern `^[A-Za-z0-9_\-]+$` | A user friendly name for an ingress endpoint resource. |
| `Type` | [IngressPointType](shapes-1.md#ingresspointtype) | yes |  | The type of the ingress endpoint to create. |
| `RuleSetId` | string | yes | length 1..100 | The identifier of an existing rule set that you attach to an ingress endpoint resource. |
| `TrafficPolicyId` | string | yes | length 1..100 | The identifier of an existing traffic policy that you attach to an ingress endpoint resource. |
| `IngressPointConfiguration` | [IngressPointConfiguration](shapes-1.md#ingresspointconfiguration) | no |  | If you choose an Authenticated ingress endpoint, you must configure either an SMTP password or a secret ARN. |
| `NetworkConfiguration` | [NetworkConfiguration](shapes-1.md#networkconfiguration) | no |  | Specifies the network configuration for the ingress point. This allows you to create an IPv4-only, Dual-Stack, or PrivateLink type of ingress point. If not specified, the default network type is IPv4-only. |
| `TlsPolicy` | [TlsPolicy](shapes-1.md#tlspolicy) | no |  | The Transport Layer Security (TLS) policy for the ingress point. The FIPS value is only valid in US and Canada regions. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | The tags used to organize, track, or control access for the resource. For example, { "tags": {"key1":"value1", "key2":"value2"} }. |

Response (`CreateIngressPointResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IngressPointId` | string | length 1..100 | The unique identifier for a previously created ingress endpoint. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `CreateIngressPoint`, lines 1597-1614 of the model file, verbatim): Create Open IngressPoint

```json
          {
            "title": "Create Open IngressPoint",
            "input": {
              "IngressPointName": "ingressPointName",
              "Type": "OPEN",
              "RuleSetId": "rs-12345",
              "TrafficPolicyId": "tp-12345",
              "Tags": [
                {
                  "Key": "key",
                  "Value": "value"
                }
              ]
            },
            "output": {
              "IngressPointId": "inp-12345"
            }
          },
```

Example from the model (`smithy.api#examples` of `CreateIngressPoint`, lines 1636-1656 of the model file, verbatim): Create Auth IngressPoint with SecretsManager Secret

```json
          {
            "title": "Create Auth IngressPoint with SecretsManager Secret",
            "input": {
              "IngressPointName": "ingressPointName",
              "Type": "AUTH",
              "RuleSetId": "rs-12345",
              "TrafficPolicyId": "tp-12345",
              "IngressPointConfiguration": {
                "SecretArn": "arn:aws:secretsmanager:us-west-2:123456789012:secret:abcde"
              },
              "Tags": [
                {
                  "Key": "key",
                  "Value": "value"
                }
              ]
            },
            "output": {
              "IngressPointId": "inp-12345"
            }
          }
```

### `CreateRelay`

- Creates a relay resource which can be used in rules to relay incoming emails to defined relay destinations.
- HTTP: `POST /` with `X-Amz-Target: MailManagerSvc.CreateRelay`
- CLI: `aws mailmanager create-relay`
- boto3: `create_relay` (client `mailmanager`)
- IAM actions: `ses:CreateRelay`, `ses:TagResource`
- Idempotent

Request (`CreateRelayRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientToken` | string | no | length 1..128 | A unique token that Amazon SES uses to recognize subsequent retries of the same request. |
| `RelayName` | string | yes | length 1..100; pattern `^[a-zA-Z0-9-_]+$` | The unique name of the relay resource. |
| `ServerName` | string | yes | length 1..100; pattern `^[a-zA-Z0-9-\.]+$` | The destination relay server address. |
| `ServerPort` | integer | yes | range 1..65535 | The destination relay server port. |
| `Authentication` | [RelayAuthentication](shapes-1.md#relayauthentication) | yes |  | Authentication for the relay destination server—specify the secretARN where the SMTP credentials are stored. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | The tags used to organize, track, or control access for the resource. For example, { "tags": {"key1":"value1", "key2":"value2"} }. |

Response (`CreateRelayResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RelayId` | string | length 1..100; pattern `^[a-zA-Z0-9-]+$` | A unique identifier of the created relay resource. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateRuleSet`

- Provision a new rule set.
- HTTP: `POST /` with `X-Amz-Target: MailManagerSvc.CreateRuleSet`
- CLI: `aws mailmanager create-rule-set`
- boto3: `create_rule_set` (client `mailmanager`)
- IAM actions: `ses:CreateRuleSet`, `ses:TagResource`, `iam:PassRole`
- Idempotent

Request (`CreateRuleSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientToken` | string | no | length 1..128 | A unique token that Amazon SES uses to recognize subsequent retries of the same request. |
| `RuleSetName` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_.-]+$` | A user-friendly name for the rule set. |
| `Rules` | list<[Rule](shapes-1.md#rule)> | yes | length 0..40 | Conditional rules that are evaluated for determining actions on email. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | The tags used to organize, track, or control access for the resource. For example, { "tags": {"key1":"value1", "key2":"value2"} }. |

Response (`CreateRuleSetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RuleSetId` | string | length 1..100 | The identifier of the created rule set. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateTrafficPolicy`

- Provision a new traffic policy resource.
- HTTP: `POST /` with `X-Amz-Target: MailManagerSvc.CreateTrafficPolicy`
- CLI: `aws mailmanager create-traffic-policy`
- boto3: `create_traffic_policy` (client `mailmanager`)
- IAM actions: `ses:CreateTrafficPolicy`, `ses:TagResource`
- Idempotent

Request (`CreateTrafficPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientToken` | string | no | length 1..128 | A unique token that Amazon SES uses to recognize subsequent retries of the same request. |
| `TrafficPolicyName` | string | yes | length 3..63; pattern `^[A-Za-z0-9_\-]+$` | A user-friendly name for the traffic policy resource. |
| `PolicyStatements` | list<[PolicyStatement](shapes-1.md#policystatement)> | yes |  | Conditional statements for filtering email traffic. |
| `DefaultAction` | [AcceptAction](shapes-1.md#acceptaction) | yes |  | Default action instructs the traﬃc policy to either Allow or Deny (block) messages that fall outside of (or not addressed by) the conditions of your policy statements |
| `MaxMessageSizeBytes` | integer | no | range 1.. | The maximum message size in bytes of email which is allowed in by this traffic policy—anything larger will be blocked. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | The tags used to organize, track, or control access for the resource. For example, { "tags": {"key1":"value1", "key2":"value2"} }. |

Response (`CreateTrafficPolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TrafficPolicyId` | string | length 1..100 | The identifier of the traffic policy resource. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `CreateTrafficPolicy`, lines 1927-1954 of the model file, verbatim): Create TrafficPolicy

```json
          {
            "title": "Create TrafficPolicy",
            "input": {
              "TrafficPolicyName": "trafficPolicyName",
              "PolicyStatements": [
                {
                  "Conditions": [
                    {
                      "IpExpression": {
                        "Evaluate": {
                          "Attribute": "SENDER_IP"
                        },
                        "Operator": "CIDR_MATCHES",
                        "Values": [
                          "0.0.0.0/12"
                        ]
                      }
                    }
                  ],
                  "Action": "ALLOW"
                }
              ],
              "DefaultAction": "DENY"
            },
            "output": {
              "TrafficPolicyId": "tp-13245"
            }
          }
```

### `DeleteAddonInstance`

- Deletes an Add On instance.
- HTTP: `POST /` with `X-Amz-Target: MailManagerSvc.DeleteAddonInstance`
- CLI: `aws mailmanager delete-addon-instance`
- boto3: `delete_addon_instance` (client `mailmanager`)
- IAM actions: `ses:DeleteAddonInstance`
- Idempotent

Request (`DeleteAddonInstanceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AddonInstanceId` | string | yes | length 4..67; pattern `^ai-[a-zA-Z0-9]{1,64}$` | The Add On instance ID to delete. |

Response (`DeleteAddonInstanceResponse`):

(no members)

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteAddonSubscription`

- Deletes an Add On subscription.
- HTTP: `POST /` with `X-Amz-Target: MailManagerSvc.DeleteAddonSubscription`
- CLI: `aws mailmanager delete-addon-subscription`
- boto3: `delete_addon_subscription` (client `mailmanager`)
- IAM actions: `ses:DeleteAddonSubscription`
- Idempotent

Request (`DeleteAddonSubscriptionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AddonSubscriptionId` | string | yes | length 4..67; pattern `^as-[a-zA-Z0-9]{1,64}$` | The Add On subscription ID to delete. |

Response (`DeleteAddonSubscriptionResponse`):

(no members)

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteAddressList`

- Deletes an address list.
- HTTP: `POST /` with `X-Amz-Target: MailManagerSvc.DeleteAddressList`
- CLI: `aws mailmanager delete-address-list`
- boto3: `delete_address_list` (client `mailmanager`)
- IAM actions: `ses:DeleteAddressList`
- Idempotent

Request (`DeleteAddressListRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AddressListId` | string | yes | length 1..255; pattern `^[a-zA-Z0-9-]+$` | The identifier of an existing address list resource to delete. |

Response (`DeleteAddressListResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteArchive`

- Initiates deletion of an email archive. This changes the archive state to pending deletion. In this state, no new emails can be added, and existing archived emails become inaccessible (search, export, download). The archive and all of its contents will be permanently deleted 30 days after entering the pending deletion state, regardless of the configured retention period.
- HTTP: `POST /` with `X-Amz-Target: MailManagerSvc.DeleteArchive`
- CLI: `aws mailmanager delete-archive`
- boto3: `delete_archive` (client `mailmanager`)
- IAM actions: `ses:DeleteArchive`
- Idempotent

Request (`DeleteArchiveRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ArchiveId` | string | yes | length 1..66 | The identifier of the archive to delete. |

Response (`DeleteArchiveResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteIngressPoint`

- Delete an ingress endpoint resource.
- HTTP: `POST /` with `X-Amz-Target: MailManagerSvc.DeleteIngressPoint`
- CLI: `aws mailmanager delete-ingress-point`
- boto3: `delete_ingress_point` (client `mailmanager`)
- IAM actions: `ses:DeleteIngressPoint`
- Idempotent

Request (`DeleteIngressPointRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IngressPointId` | string | yes | length 1..100 | The identifier of the ingress endpoint resource that you want to delete. |

Response (`DeleteIngressPointResponse`):

(no members)

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `DeleteIngressPoint`, lines 2241-2247 of the model file, verbatim): Delete IngressPoint

```json
          {
            "title": "Delete IngressPoint",
            "input": {
              "IngressPointId": "inp-12345"
            },
            "output": {}
          }
```

### `DeleteRelay`

- Deletes an existing relay resource.
- HTTP: `POST /` with `X-Amz-Target: MailManagerSvc.DeleteRelay`
- CLI: `aws mailmanager delete-relay`
- boto3: `delete_relay` (client `mailmanager`)
- IAM actions: `ses:DeleteRelay`
- Idempotent

Request (`DeleteRelayRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RelayId` | string | yes | length 1..100; pattern `^[a-zA-Z0-9-]+$` | The unique relay identifier. |

Response (`DeleteRelayResponse`):

(no members)

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteRuleSet`

- Delete a rule set.
- HTTP: `POST /` with `X-Amz-Target: MailManagerSvc.DeleteRuleSet`
- CLI: `aws mailmanager delete-rule-set`
- boto3: `delete_rule_set` (client `mailmanager`)
- IAM actions: `ses:DeleteRuleSet`
- Idempotent

Request (`DeleteRuleSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleSetId` | string | yes | length 1..100 | The identifier of an existing rule set resource to delete. |

Response (`DeleteRuleSetResponse`):

(no members)

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteTrafficPolicy`

- Delete a traffic policy resource.
- HTTP: `POST /` with `X-Amz-Target: MailManagerSvc.DeleteTrafficPolicy`
- CLI: `aws mailmanager delete-traffic-policy`
- boto3: `delete_traffic_policy` (client `mailmanager`)
- IAM actions: `ses:DeleteTrafficPolicy`
- Idempotent

Request (`DeleteTrafficPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrafficPolicyId` | string | yes | length 1..100 | The identifier of the traffic policy that you want to delete. |

Response (`DeleteTrafficPolicyResponse`):

(no members)

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `DeleteTrafficPolicy`, lines 2385-2391 of the model file, verbatim): Delete TrafficPolicy

```json
          {
            "title": "Delete TrafficPolicy",
            "input": {
              "TrafficPolicyId": "tp-12345"
            },
            "output": {}
          }
```

### `DeregisterMemberFromAddressList`

- Removes a member from an address list.
- HTTP: `POST /` with `X-Amz-Target: MailManagerSvc.DeregisterMemberFromAddressList`
- CLI: `aws mailmanager deregister-member-from-address-list`
- boto3: `deregister_member_from_address_list` (client `mailmanager`)
- IAM actions: `ses:DeregisterMemberFromAddressList`
- Idempotent

Request (`DeregisterMemberFromAddressListRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AddressListId` | string | yes | length 1..255; pattern `^[a-zA-Z0-9-]+$` | The unique identifier of the address list to remove the address from. |
| `Address` | string | yes | length 3..320; sensitive | The address to be removed from the address list. |

Response (`DeregisterMemberFromAddressListResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetAddonInstance`

- Gets detailed information about an Add On instance.
- HTTP: `POST /` with `X-Amz-Target: MailManagerSvc.GetAddonInstance`
- CLI: `aws mailmanager get-addon-instance`
- boto3: `get_addon_instance` (client `mailmanager`)
- IAM actions: `ses:GetAddonInstance`
- Read-only

Request (`GetAddonInstanceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AddonInstanceId` | string | yes | length 4..67; pattern `^ai-[a-zA-Z0-9]{1,64}$` | The Add On instance ID to retrieve information for. |

Response (`GetAddonInstanceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AddonSubscriptionId` | string | length 4..67; pattern `^as-[a-zA-Z0-9]{1,64}$` | The subscription ID associated to the instance. |
| `AddonName` | string |  | The name of the Add On provider associated to the subscription of the instance. |
| `AddonInstanceArn` | string |  | The Amazon Resource Name (ARN) of the Add On instance. |
| `CreatedTimestamp` | timestamp |  | The timestamp of when the Add On instance was created. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetAddonSubscription`

- Gets detailed information about an Add On subscription.
- HTTP: `POST /` with `X-Amz-Target: MailManagerSvc.GetAddonSubscription`
- CLI: `aws mailmanager get-addon-subscription`
- boto3: `get_addon_subscription` (client `mailmanager`)
- IAM actions: `ses:GetAddonSubscription`
- Read-only

Request (`GetAddonSubscriptionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AddonSubscriptionId` | string | yes | length 4..67; pattern `^as-[a-zA-Z0-9]{1,64}$` | The Add On subscription ID to retrieve information for. |

Response (`GetAddonSubscriptionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AddonName` | string |  | The name of the Add On for the subscription. |
| `AddonSubscriptionArn` | string |  | Amazon Resource Name (ARN) for the subscription. |
| `CreatedTimestamp` | timestamp |  | The timestamp of when the Add On subscription was created. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetAddressList`

- Fetch attributes of an address list.
- HTTP: `POST /` with `X-Amz-Target: MailManagerSvc.GetAddressList`
- CLI: `aws mailmanager get-address-list`
- boto3: `get_address_list` (client `mailmanager`)
- IAM actions: `ses:GetAddressList`
- Read-only

Request (`GetAddressListRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AddressListId` | string | yes | length 1..255; pattern `^[a-zA-Z0-9-]+$` | The identifier of an existing address list resource to be retrieved. |

Response (`GetAddressListResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AddressListId` | string | length 1..255; pattern `^[a-zA-Z0-9-]+$` | The identifier of the address list resource. |
| `AddressListArn` | string |  | The Amazon Resource Name (ARN) of the address list resource. |
| `AddressListName` | string | length 1..255; pattern `^[a-zA-Z0-9_.-]+$` | A user-friendly name for the address list resource. |
| `CreatedTimestamp` | timestamp |  | The date of when then address list was created. |
| `LastUpdatedTimestamp` | timestamp |  | The date of when the address list was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetAddressListImportJob`

- Fetch attributes of an import job.
- HTTP: `POST /` with `X-Amz-Target: MailManagerSvc.GetAddressListImportJob`
- CLI: `aws mailmanager get-address-list-import-job`
- boto3: `get_address_list_import_job` (client `mailmanager`)
- IAM actions: `ses:GetAddressListImportJob`
- Read-only

Request (`GetAddressListImportJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | yes | length 1..255; pattern `^[a-zA-Z0-9-]+$` | The identifier of the import job that needs to be retrieved. |

Response (`GetAddressListImportJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobId` | string | length 1..255; pattern `^[a-zA-Z0-9-]+$` | The identifier of the import job. |
| `Name` | string | length 1..255; pattern `^[a-zA-Z0-9_.-]+$` | A user-friendly name for the import job. |
| `Status` | [ImportJobStatus](shapes-1.md#importjobstatus) |  | The status of the import job. |
| `PreSignedUrl` | string | sensitive | The pre-signed URL target for uploading the input file. |
| `ImportedItemsCount` | integer |  | The number of input addresses successfully imported into the address list. |
| `FailedItemsCount` | integer |  | The number of input addresses that failed to be imported into the address list. |
| `ImportDataFormat` | [ImportDataFormat](shapes-1.md#importdataformat) |  | The format of the input for an import job. |
| `AddressListId` | string | length 1..255; pattern `^[a-zA-Z0-9-]+$` | The unique identifier of the address list the import job was created for. |
| `CreatedTimestamp` | timestamp |  | The timestamp of when the import job was created. |
| `StartTimestamp` | timestamp |  | The timestamp of when the import job was started. |
| `CompletedTimestamp` | timestamp |  | The timestamp of when the import job was completed. |
| `Error` | string |  | The reason for failure of an import job. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetArchive`

- Retrieves the full details and current state of a specified email archive.
- HTTP: `POST /` with `X-Amz-Target: MailManagerSvc.GetArchive`
- CLI: `aws mailmanager get-archive`
- boto3: `get_archive` (client `mailmanager`)
- IAM actions: `ses:GetArchive`
- Read-only

Request (`GetArchiveRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ArchiveId` | string | yes | length 1..66 | The identifier of the archive to retrieve. |

Response (`GetArchiveResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ArchiveId` | string | length 1..66 | The unique identifier of the archive. |
| `ArchiveName` | string | length 1..64; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*[a-zA-Z0-9]$` | The unique name assigned to the archive. |
| `ArchiveArn` | string |  | The Amazon Resource Name (ARN) of the archive. |
| `ArchiveState` | [ArchiveState](shapes-1.md#archivestate) |  | The current state of the archive:<br>- `ACTIVE` – The archive is ready and available for use.<br>- `PENDING_DELETION` – The archive has been marked for deletion and will be permanently deleted in 30 days. No further modifications can be made in this state. |
| `Retention` | [ArchiveRetention](shapes-1.md#archiveretention) |  | The retention period for emails in this archive. |
| `CreatedTimestamp` | timestamp |  | The timestamp of when the archive was created. |
| `LastUpdatedTimestamp` | timestamp |  | The timestamp of when the archive was modified. |
| `KmsKeyArn` | string | pattern `^arn:aws(\|-cn\|-us-gov\|-eusc):kms:[a-z0-9-]{1,20}:[0-9]{12}:(key\|alias)/.+$` | The Amazon Resource Name (ARN) of the KMS key used to encrypt the archive. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetArchiveExport`

- Retrieves the details and current status of a specific email archive export job.
- HTTP: `POST /` with `X-Amz-Target: MailManagerSvc.GetArchiveExport`
- CLI: `aws mailmanager get-archive-export`
- boto3: `get_archive_export` (client `mailmanager`)
- IAM actions: `ses:GetArchiveExport`

Request (`GetArchiveExportRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExportId` | string | yes | length 1..64 | The identifier of the export job to get details for. |

Response (`GetArchiveExportResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ArchiveId` | string | length 3..66; pattern `^a-[\w]{1,64}$` | The identifier of the archive the email export was performed from. |
| `Filters` | [ArchiveFilters](shapes-1.md#archivefilters) |  | The criteria used to filter emails included in the export. |
| `FromTimestamp` | timestamp |  | The start of the timestamp range the exported emails cover. |
| `ToTimestamp` | timestamp |  | The end of the date range the exported emails cover. |
| `MaxResults` | integer |  | The maximum number of email items included in the export. |
| `ExportDestinationConfiguration` | [ExportDestinationConfiguration](shapes-1.md#exportdestinationconfiguration) |  | Where the exported emails are being delivered. |
| `Status` | [ExportStatus](shapes-1.md#exportstatus) |  | The current status of the export job. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetArchiveMessage`

- Returns a pre-signed URL that provides temporary download access to the specific email message stored in the archive.
- HTTP: `POST /` with `X-Amz-Target: MailManagerSvc.GetArchiveMessage`
- CLI: `aws mailmanager get-archive-message`
- boto3: `get_archive_message` (client `mailmanager`)
- IAM actions: `ses:GetArchiveMessage`
- Read-only

Request (`GetArchiveMessageRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ArchivedMessageId` | string | yes |  | The unique identifier of the archived email message. |

Response (`GetArchiveMessageResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MessageDownloadLink` | string |  | A pre-signed URL to temporarily download the full message content. |
| `Metadata` | [Metadata](shapes-1.md#metadata) |  | The metadata about the email. |
| `Envelope` | [Envelope](shapes-1.md#envelope) |  | The SMTP envelope information of the email. |
| `Thread` | [ArchiveMessageThread](shapes-2.md#archivemessagethread) |  | The conversation of the message in this archive. This member is absent when the message has no conversation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetArchiveMessageContent`

- Returns the textual content of a specific email message stored in the archive. Attachments are not included.
- HTTP: `POST /` with `X-Amz-Target: MailManagerSvc.GetArchiveMessageContent`
- CLI: `aws mailmanager get-archive-message-content`
- boto3: `get_archive_message_content` (client `mailmanager`)
- IAM actions: `ses:GetArchiveMessageContent`

Request (`GetArchiveMessageContentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ArchivedMessageId` | string | yes |  | The unique identifier of the archived email message. |

Response (`GetArchiveMessageContentResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Body` | [MessageBody](shapes-1.md#messagebody) |  | The textual body content of the email message. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetArchiveSearch`

- Retrieves the details and current status of a specific email archive search job.
- HTTP: `POST /` with `X-Amz-Target: MailManagerSvc.GetArchiveSearch`
- CLI: `aws mailmanager get-archive-search`
- boto3: `get_archive_search` (client `mailmanager`)
- IAM actions: `ses:GetArchiveSearch`
- Read-only

Request (`GetArchiveSearchRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SearchId` | string | yes | length 1..64 | The identifier of the search job to get details for. |

Response (`GetArchiveSearchResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ArchiveId` | string | length 3..66; pattern `^a-[\w]{1,64}$` | The identifier of the archive the email search was performed in. |
| `Filters` | [ArchiveFilters](shapes-1.md#archivefilters) |  | The criteria used to filter emails included in the search. |
| `FromTimestamp` | timestamp |  | The start timestamp of the range the searched emails cover. |
| `ToTimestamp` | timestamp |  | The end timestamp of the range the searched emails cover. |
| `MaxResults` | integer | range 0..1000 | The maximum number of search results to return. |
| `Status` | [SearchStatus](shapes-1.md#searchstatus) |  | The current status of the search job. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetArchiveSearchResults`

- Returns the results of a completed email archive search job.
- HTTP: `POST /` with `X-Amz-Target: MailManagerSvc.GetArchiveSearchResults`
- CLI: `aws mailmanager get-archive-search-results`
- boto3: `get_archive_search_results` (client `mailmanager`)
- IAM actions: `ses:GetArchiveSearchResults`
- Read-only

Request (`GetArchiveSearchResultsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SearchId` | string | yes | length 1..64 | The identifier of the completed search job. |

Response (`GetArchiveSearchResultsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Rows` | list<[Row](shapes-1.md#row)> |  | The list of email result objects matching the search criteria. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetIngressPoint`

- Fetch ingress endpoint resource attributes.
- HTTP: `POST /` with `X-Amz-Target: MailManagerSvc.GetIngressPoint`
- CLI: `aws mailmanager get-ingress-point`
- boto3: `get_ingress_point` (client `mailmanager`)
- IAM actions: `ses:GetIngressPoint`
- Read-only

Request (`GetIngressPointRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IngressPointId` | string | yes | length 1..100 | The identifier of an ingress endpoint. |
| `IncludeTrustStoreContents` | [TrustStoreResponseOption](shapes-2.md#truststoreresponseoption) | no |  | Whether to include the trust store contents in the response. Use INCLUDE to retrieve trust store certificate and CRL contents. |

Response (`GetIngressPointResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IngressPointId` | string | length 1..100 | The identifier of an ingress endpoint resource. |
| `IngressPointName` | string | length 3..63; pattern `^[A-Za-z0-9_\-]+$` | A user friendly name for the ingress endpoint. |
| `IngressPointArn` | string |  | The Amazon Resource Name (ARN) of the ingress endpoint resource. |
| `Status` | [IngressPointStatus](shapes-1.md#ingresspointstatus) |  | The status of the ingress endpoint resource. |
| `Type` | [IngressPointType](shapes-1.md#ingresspointtype) |  | The type of ingress endpoint. |
| `ARecord` | string |  | The DNS A Record that identifies your ingress endpoint. Configure your DNS Mail Exchange (MX) record with this value to route emails to Mail Manager. |
| `RuleSetId` | string | length 1..100 | The identifier of a rule set resource associated with the ingress endpoint. |
| `TrafficPolicyId` | string | length 1..100 | The identifier of the traffic policy resource associated with the ingress endpoint. |
| `IngressPointAuthConfiguration` | [IngressPointAuthConfiguration](shapes-1.md#ingresspointauthconfiguration) |  | The authentication configuration of the ingress endpoint resource. |
| `NetworkConfiguration` | [NetworkConfiguration](shapes-1.md#networkconfiguration) |  | The network configuration for the ingress point. |
| `TlsPolicy` | [TlsPolicy](shapes-1.md#tlspolicy) |  | The selected Transport Layer Security (TLS) policy of the ingress point. |
| `CreatedTimestamp` | timestamp |  | The timestamp of when the ingress endpoint was created. |
| `LastUpdatedTimestamp` | timestamp |  | The timestamp of when the ingress endpoint was last updated. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `GetIngressPoint`, lines 3579-3592 of the model file, verbatim): Get Open IngressPoint

```json
          {
            "title": "Get Open IngressPoint",
            "input": {
              "IngressPointId": "inp-12345"
            },
            "output": {
              "IngressPointId": "inp-12345",
              "IngressPointName": "ingressPointName",
              "IngressPointArn": "arn:aws:ses:us-east-1:123456789012:mailmanager-ingress-point/inp-12345",
              "Status": "ACTIVE",
              "Type": "OPEN",
              "ARecord": "abcde123.prod.us-east-1.email-border.ses.aws.a2z.com"
            }
          },
```

Example from the model (`smithy.api#examples` of `GetIngressPoint`, lines 3593-3609 of the model file, verbatim): Get Auth IngressPoint

```json
          {
            "title": "Get Auth IngressPoint",
            "input": {
              "IngressPointId": "inp-12345"
            },
            "output": {
              "IngressPointId": "inp-12345",
              "IngressPointName": "ingressPointName",
              "IngressPointArn": "arn:aws:ses:us-east-1:123456789012:mailmanager-ingress-point/inp-12345",
              "Status": "ACTIVE",
              "IngressPointAuthConfiguration": {
                "SecretArn": "arn:aws:secretsmanager:us-west-2:123456789012:secret:abcde"
              },
              "Type": "AUTH",
              "ARecord": "abcde123.prod.us-east-1.email-border.ses.aws.a2z.com"
            }
          }
```

### `GetMemberOfAddressList`

- Fetch attributes of a member in an address list.
- HTTP: `POST /` with `X-Amz-Target: MailManagerSvc.GetMemberOfAddressList`
- CLI: `aws mailmanager get-member-of-address-list`
- boto3: `get_member_of_address_list` (client `mailmanager`)
- IAM actions: `ses:GetMemberOfAddressList`
- Read-only

Request (`GetMemberOfAddressListRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AddressListId` | string | yes | length 1..255; pattern `^[a-zA-Z0-9-]+$` | The unique identifier of the address list to retrieve the address from. |
| `Address` | string | yes | length 3..320; sensitive | The address to be retrieved from the address list. |

Response (`GetMemberOfAddressListResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Address` | string | length 3..320; sensitive | The address retrieved from the address list. |
| `CreatedTimestamp` | timestamp |  | The timestamp of when the address was created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetRelay`

- Fetch the relay resource and it's attributes.
- HTTP: `POST /` with `X-Amz-Target: MailManagerSvc.GetRelay`
- CLI: `aws mailmanager get-relay`
- boto3: `get_relay` (client `mailmanager`)
- IAM actions: `ses:GetRelay`
- Read-only

Request (`GetRelayRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RelayId` | string | yes | length 1..100; pattern `^[a-zA-Z0-9-]+$` | A unique relay identifier. |

Response (`GetRelayResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RelayId` | string | length 1..100; pattern `^[a-zA-Z0-9-]+$` | The unique relay identifier. |
| `RelayArn` | string |  | The Amazon Resource Name (ARN) of the relay. |
| `RelayName` | string | length 1..100; pattern `^[a-zA-Z0-9-_]+$` | The unique name of the relay. |
| `ServerName` | string | length 1..100; pattern `^[a-zA-Z0-9-\.]+$` | The destination relay server address. |
| `ServerPort` | integer | range 1..65535 | The destination relay server port. |
| `Authentication` | [RelayAuthentication](shapes-1.md#relayauthentication) |  | The authentication attribute—contains the secret ARN where the customer relay server credentials are stored. |
| `CreatedTimestamp` | timestamp |  | The timestamp of when the relay was created. |
| `LastModifiedTimestamp` | timestamp |  | The timestamp of when relay was last updated. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetRuleSet`

- Fetch attributes of a rule set.
- HTTP: `POST /` with `X-Amz-Target: MailManagerSvc.GetRuleSet`
- CLI: `aws mailmanager get-rule-set`
- boto3: `get_rule_set` (client `mailmanager`)
- IAM actions: `ses:GetRuleSet`
- Read-only

Request (`GetRuleSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleSetId` | string | yes | length 1..100 | The identifier of an existing rule set to be retrieved. |

Response (`GetRuleSetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RuleSetId` | string | length 1..100 | The identifier of the rule set resource. |
| `RuleSetArn` | string |  | The Amazon Resource Name (ARN) of the rule set resource. |
| `RuleSetName` | string | length 1..100; pattern `^[a-zA-Z0-9_.-]+$` | A user-friendly name for the rule set resource. |
| `CreatedDate` | timestamp |  | The date of when then rule set was created. |
| `LastModificationDate` | timestamp |  | The date of when the rule set was last modified. |
| `Rules` | list<[Rule](shapes-1.md#rule)> | length 0..40 | The rules contained in the rule set. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetTrafficPolicy`

- Fetch attributes of a traffic policy resource.
- HTTP: `POST /` with `X-Amz-Target: MailManagerSvc.GetTrafficPolicy`
- CLI: `aws mailmanager get-traffic-policy`
- boto3: `get_traffic_policy` (client `mailmanager`)
- IAM actions: `ses:GetTrafficPolicy`
- Read-only

Request (`GetTrafficPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrafficPolicyId` | string | yes | length 1..100 | The identifier of the traffic policy resource. |

Response (`GetTrafficPolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TrafficPolicyName` | string | length 3..63; pattern `^[A-Za-z0-9_\-]+$` | A user-friendly name for the traffic policy resource. |
| `TrafficPolicyId` | string | length 1..100 | The identifier of the traffic policy resource. |
| `TrafficPolicyArn` | string |  | The Amazon Resource Name (ARN) of the traffic policy resource. |
| `PolicyStatements` | list<[PolicyStatement](shapes-1.md#policystatement)> |  | The list of conditions which are in the traffic policy resource. |
| `MaxMessageSizeBytes` | integer | range 1.. | The maximum message size in bytes of email which is allowed in by this traffic policy—anything larger will be blocked. |
| `DefaultAction` | [AcceptAction](shapes-1.md#acceptaction) |  | The default action of the traffic policy. |
| `CreatedTimestamp` | timestamp |  | The timestamp of when the traffic policy was created. |
| `LastUpdatedTimestamp` | timestamp |  | The timestamp of when the traffic policy was last updated. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `GetTrafficPolicy`, lines 3992-4023 of the model file, verbatim): Get TrafficPolicy

```json
          {
            "title": "Get TrafficPolicy",
            "input": {
              "TrafficPolicyId": "tp-12345"
            },
            "output": {
              "TrafficPolicyName": "trafficPolicyName",
              "TrafficPolicyId": "tp-12345",
              "TrafficPolicyArn": "arn:aws:ses:us-east-1:123456789012:mailmanager-traffic-policy/tp-12345",
              "PolicyStatements": [
                {
                  "Conditions": [
                    {
                      "StringExpression": {
                        "Evaluate": {
                          "Attribute": "RECIPIENT"
                        },
                        "Operator": "EQUALS",
                        "Values": [
                          "example@amazon.com",
                          "example@gmail.com"
                        ]
                      }
                    }
                  ],
                  "Action": "ALLOW"
                }
              ],
              "DefaultAction": "DENY",
              "MaxMessageSizeBytes": 1000
            }
          }
```

### `ListAddonInstances`

- Lists all Add On instances in your account.
- HTTP: `POST /` with `X-Amz-Target: MailManagerSvc.ListAddonInstances`
- CLI: `aws mailmanager list-addon-instances`
- boto3: `list_addon_instances` (client `mailmanager`)
- IAM actions: `ses:ListAddonInstances`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `AddonInstances`, pageSize `PageSize`
- Read-only

Request (`ListAddonInstancesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 1..2048 | If you received a pagination token from a previous call to this API, you can provide it here to continue paginating through the next page of results. |
| `PageSize` | integer | no | range 1..50 | The maximum number of ingress endpoint resources that are returned per call. You can use NextToken to obtain further ingress endpoints. |

Response (`ListAddonInstancesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AddonInstances` | list<[AddonInstance](shapes-1.md#addoninstance)> |  | The list of ingress endpoints. |
| `NextToken` | string | length 1..2048 | If NextToken is returned, there are more results available. The value of NextToken is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. |

Errors: [`ValidationException`](shapes-2.md#validationexception)

### `ListAddonSubscriptions`

- Lists all Add On subscriptions in your account.
- HTTP: `POST /` with `X-Amz-Target: MailManagerSvc.ListAddonSubscriptions`
- CLI: `aws mailmanager list-addon-subscriptions`
- boto3: `list_addon_subscriptions` (client `mailmanager`)
- IAM actions: `ses:ListAddonSubscriptions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `AddonSubscriptions`, pageSize `PageSize`
- Read-only

Request (`ListAddonSubscriptionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 1..2048 | If you received a pagination token from a previous call to this API, you can provide it here to continue paginating through the next page of results. |
| `PageSize` | integer | no | range 1..50 | The maximum number of ingress endpoint resources that are returned per call. You can use NextToken to obtain further ingress endpoints. |

Response (`ListAddonSubscriptionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AddonSubscriptions` | list<[AddonSubscription](shapes-1.md#addonsubscription)> |  | The list of ingress endpoints. |
| `NextToken` | string | length 1..2048 | If NextToken is returned, there are more results available. The value of NextToken is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. |

Errors: [`ValidationException`](shapes-2.md#validationexception)

### `ListAddressListImportJobs`

- Lists jobs for an address list.
- HTTP: `POST /` with `X-Amz-Target: MailManagerSvc.ListAddressListImportJobs`
- CLI: `aws mailmanager list-address-list-import-jobs`
- boto3: `list_address_list_import_jobs` (client `mailmanager`)
- IAM actions: `ses:ListAddressListImportJobs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ImportJobs`, pageSize `PageSize`
- Read-only

Request (`ListAddressListImportJobsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AddressListId` | string | yes | length 1..255; pattern `^[a-zA-Z0-9-]+$` | The unique identifier of the address list for listing import jobs. |
| `NextToken` | string | no | length 1..2048 | If you received a pagination token from a previous call to this API, you can provide it here to continue paginating through the next page of results. |
| `PageSize` | integer | no | range 1..50 | The maximum number of import jobs that are returned per call. You can use NextToken to retrieve the next page of jobs. |

Response (`ListAddressListImportJobsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ImportJobs` | list<[ImportJob](shapes-1.md#importjob)> |  | The list of import jobs. |
| `NextToken` | string | length 1..2048 | If NextToken is returned, there are more results available. The value of NextToken is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListAddressLists`

- Lists address lists for this account.
- HTTP: `POST /` with `X-Amz-Target: MailManagerSvc.ListAddressLists`
- CLI: `aws mailmanager list-address-lists`
- boto3: `list_address_lists` (client `mailmanager`)
- IAM actions: `ses:ListAddressLists`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `AddressLists`, pageSize `PageSize`
- Read-only

Request (`ListAddressListsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 1..2048 | If you received a pagination token from a previous call to this API, you can provide it here to continue paginating through the next page of results. |
| `PageSize` | integer | no | range 1..50 | The maximum number of address list resources that are returned per call. You can use NextToken to retrieve the next page of address lists. |

Response (`ListAddressListsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AddressLists` | list<[AddressList](shapes-1.md#addresslist)> |  | The list of address lists. |
| `NextToken` | string | length 1..2048 | If NextToken is returned, there are more results available. The value of NextToken is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListArchiveExports`

- Returns a list of email archive export jobs.
- HTTP: `POST /` with `X-Amz-Target: MailManagerSvc.ListArchiveExports`
- CLI: `aws mailmanager list-archive-exports`
- boto3: `list_archive_exports` (client `mailmanager`)
- IAM actions: `ses:ListArchiveExports`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `PageSize`, items `Exports`
- Read-only

Request (`ListArchiveExportsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ArchiveId` | string | yes | length 3..66; pattern `^a-[\w]{1,64}$` | The identifier of the archive. |
| `NextToken` | string | no | length 1..2048 | If NextToken is returned, there are more results available. The value of NextToken is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. |
| `PageSize` | integer | no | range 1..50 | The maximum number of archive export jobs that are returned per call. You can use NextToken to obtain further pages of archives. |

Response (`ListArchiveExportsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Exports` | list<[ExportSummary](shapes-1.md#exportsummary)> |  | The list of export job identifiers and statuses. |
| `NextToken` | string | length 1..2048 | If present, use to retrieve the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListArchiveSearches`

- Returns a list of email archive search jobs.
- HTTP: `POST /` with `X-Amz-Target: MailManagerSvc.ListArchiveSearches`
- CLI: `aws mailmanager list-archive-searches`
- boto3: `list_archive_searches` (client `mailmanager`)
- IAM actions: `ses:ListArchiveSearches`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `PageSize`, items `Searches`
- Read-only

Request (`ListArchiveSearchesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ArchiveId` | string | yes | length 3..66; pattern `^a-[\w]{1,64}$` | The identifier of the archive. |
| `NextToken` | string | no | length 1..2048 | If NextToken is returned, there are more results available. The value of NextToken is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. |
| `PageSize` | integer | no | range 1..50 | The maximum number of archive search jobs that are returned per call. You can use NextToken to obtain further pages of archives. |

Response (`ListArchiveSearchesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Searches` | list<[SearchSummary](shapes-1.md#searchsummary)> |  | The list of search job identifiers and statuses. |
| `NextToken` | string | length 1..2048 | If present, use to retrieve the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListArchives`

- Returns a list of all email archives in your account.
- HTTP: `POST /` with `X-Amz-Target: MailManagerSvc.ListArchives`
- CLI: `aws mailmanager list-archives`
- boto3: `list_archives` (client `mailmanager`)
- IAM actions: `ses:ListArchives`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `PageSize`, items `Archives`
- Read-only

Request (`ListArchivesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 1..2048 | If NextToken is returned, there are more results available. The value of NextToken is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. |
| `PageSize` | integer | no | range 1..50 | The maximum number of archives that are returned per call. You can use NextToken to obtain further pages of archives. |

Response (`ListArchivesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Archives` | list<[Archive](shapes-1.md#archive)> |  | The list of archive details. |
| `NextToken` | string | length 1..2048 | If present, use to retrieve the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListIngressPoints`

- List all ingress endpoint resources.
- HTTP: `POST /` with `X-Amz-Target: MailManagerSvc.ListIngressPoints`
- CLI: `aws mailmanager list-ingress-points`
- boto3: `list_ingress_points` (client `mailmanager`)
- IAM actions: `ses:ListIngressPoints`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `PageSize`, items `IngressPoints`
- Read-only

Request (`ListIngressPointsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PageSize` | integer | no | range 1..50 | The maximum number of ingress endpoint resources that are returned per call. You can use NextToken to obtain further ingress endpoints. |
| `NextToken` | string | no | length 1..2048 | If you received a pagination token from a previous call to this API, you can provide it here to continue paginating through the next page of results. |

Response (`ListIngressPointsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IngressPoints` | list<[IngressPoint](shapes-1.md#ingresspoint)> |  | The list of ingress endpoints. |
| `NextToken` | string | length 1..2048 | If NextToken is returned, there are more results available. The value of NextToken is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. |

Errors: [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `ListIngressPoints`, lines 5739-5755 of the model file, verbatim): List IngressPoints

```json
          {
            "title": "List IngressPoints",
            "input": {},
            "output": {
              "IngressPoints": [
                {
                  "IngressPointId": "inp-12345",
                  "IngressPointName": "ingressPointName",
                  "Status": "ACTIVE",
                  "Type": "OPEN",
                  "ARecord": "abcde123.prod.us-east-1.email-border.ses.aws.a2z.com",
                  "RuleSetId": "rs-12345",
                  "TrafficPolicyId": "tp-12345"
                }
              ]
            }
          },
```

Example from the model (`smithy.api#examples` of `ListIngressPoints`, lines 5756-5774 of the model file, verbatim): List IngressPoints with PageSize

```json
          {
            "title": "List IngressPoints with PageSize",
            "input": {
              "PageSize": 10
            },
            "output": {
              "IngressPoints": [
                {
                  "IngressPointId": "inp-12345",
                  "IngressPointName": "ingressPointName",
                  "Status": "ACTIVE",
                  "Type": "OPEN",
                  "ARecord": "abcde123.prod.us-east-1.email-border.ses.aws.a2z.com",
                  "RuleSetId": "rs-12345",
                  "TrafficPolicyId": "tp-12345"
                }
              ]
            }
          },
```

### `ListMembersOfAddressList`

- Lists members of an address list.
- HTTP: `POST /` with `X-Amz-Target: MailManagerSvc.ListMembersOfAddressList`
- CLI: `aws mailmanager list-members-of-address-list`
- boto3: `list_members_of_address_list` (client `mailmanager`)
- IAM actions: `ses:ListMembersOfAddressList`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Addresses`, pageSize `PageSize`
- Read-only

Request (`ListMembersOfAddressListRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AddressListId` | string | yes | length 1..255; pattern `^[a-zA-Z0-9-]+$` | The unique identifier of the address list to list the addresses from. |
| `Filter` | [AddressFilter](shapes-1.md#addressfilter) | no |  | Filter to be used to limit the results. |
| `NextToken` | string | no | length 1..2048 | If you received a pagination token from a previous call to this API, you can provide it here to continue paginating through the next page of results. |
| `PageSize` | integer | no | range 1..1000 | The maximum number of address list members that are returned per call. You can use NextToken to retrieve the next page of members. |

Response (`ListMembersOfAddressListResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Addresses` | list<[SavedAddress](shapes-1.md#savedaddress)> |  | The list of addresses. |
| `NextToken` | string | length 1..2048 | If NextToken is returned, there are more results available. The value of NextToken is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListRelays`

- Lists all the existing relay resources.
- HTTP: `POST /` with `X-Amz-Target: MailManagerSvc.ListRelays`
- CLI: `aws mailmanager list-relays`
- boto3: `list_relays` (client `mailmanager`)
- IAM actions: `ses:ListRelays`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `PageSize`, items `Relays`
- Read-only

Request (`ListRelaysRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PageSize` | integer | no |  | The number of relays to be returned in one request. |
| `NextToken` | string | no | length 1..2048 | If you received a pagination token from a previous call to this API, you can provide it here to continue paginating through the next page of results. |

Response (`ListRelaysResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Relays` | list<[Relay](shapes-1.md#relay)> |  | The list of returned relays. |
| `NextToken` | string | length 1..2048 | If NextToken is returned, there are more results available. The value of NextToken is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. |

Errors: [`ValidationException`](shapes-2.md#validationexception)

### `ListRuleSets`

- List rule sets for this account.
- HTTP: `POST /` with `X-Amz-Target: MailManagerSvc.ListRuleSets`
- CLI: `aws mailmanager list-rule-sets`
- boto3: `list_rule_sets` (client `mailmanager`)
- IAM actions: `ses:ListRuleSets`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `RuleSets`, pageSize `PageSize`
- Read-only

Request (`ListRuleSetsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filter` | map<[RuleSetFilterKey](shapes-2.md#rulesetfilterkey), string> | no |  | The filters to apply to the list. Each key is a filter name and each value is a filter value. The only supported key is `CONTAINS_ACTION_TYPE`. For example, the key `CONTAINS_ACTION_TYPE` with the value `REPLY` returns only the rule sets that contain at least one Reply action. |
| `NextToken` | string | no | length 1..2048 | If you received a pagination token from a previous call to this API, you can provide it here to continue paginating through the next page of results. |
| `PageSize` | integer | no | range 1..50 | The maximum number of rule set resources that are returned per call. You can use NextToken to obtain further rule sets. |

Response (`ListRuleSetsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RuleSets` | list<[RuleSet](shapes-1.md#ruleset)> |  | The list of rule sets. |
| `NextToken` | string | length 1..2048 | If NextToken is returned, there are more results available. The value of NextToken is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. |

Errors: [`ValidationException`](shapes-2.md#validationexception)

### `ListTagsForResource`

- Retrieves the list of tags (keys and values) assigned to the resource.
- HTTP: `POST /` with `X-Amz-Target: MailManagerSvc.ListTagsForResource`
- CLI: `aws mailmanager list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `mailmanager`)
- IAM actions: `ses:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 20..1011; pattern `^arn:aws(\|-cn\|-us-gov\|-eusc):ses:[a-z0-9-]{1,20}:[0-9]{12}:(mailmanager-\|addon-).+$` | The Amazon Resource Name (ARN) of the resource to retrieve tags from. |

Response (`ListTagsForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tags` | list<[Tag](shapes-1.md#tag)> | length 0..200 | The tags used to organize, track, or control access for the resource. For example, { "tags": {"key1":"value1", "key2":"value2"} }. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListTrafficPolicies`

- List traffic policy resources.
- HTTP: `POST /` with `X-Amz-Target: MailManagerSvc.ListTrafficPolicies`
- CLI: `aws mailmanager list-traffic-policies`
- boto3: `list_traffic_policies` (client `mailmanager`)
- IAM actions: `ses:ListTrafficPolicies`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `PageSize`, items `TrafficPolicies`
- Read-only

Request (`ListTrafficPoliciesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PageSize` | integer | no | range 1..50 | The maximum number of traffic policy resources that are returned per call. You can use NextToken to obtain further traffic policies. |
| `NextToken` | string | no | length 1..2048 | If you received a pagination token from a previous call to this API, you can provide it here to continue paginating through the next page of results. |

Response (`ListTrafficPoliciesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TrafficPolicies` | list<[TrafficPolicy](shapes-1.md#trafficpolicy)> |  | The list of traffic policies. |
| `NextToken` | string | length 1..2048 | If NextToken is returned, there are more results available. The value of NextToken is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. |

Errors: [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `ListTrafficPolicies`, lines 6134-6146 of the model file, verbatim): List TrafficPolicies

```json
          {
            "title": "List TrafficPolicies",
            "input": {},
            "output": {
              "TrafficPolicies": [
                {
                  "TrafficPolicyId": "tp-12345",
                  "TrafficPolicyName": "trafficPolicyName",
                  "DefaultAction": "DENY"
                }
              ]
            }
          },
```

Example from the model (`smithy.api#examples` of `ListTrafficPolicies`, lines 6147-6161 of the model file, verbatim): List TrafficPolicies with PageSize

```json
          {
            "title": "List TrafficPolicies with PageSize",
            "input": {
              "PageSize": 10
            },
            "output": {
              "TrafficPolicies": [
                {
                  "TrafficPolicyId": "tp-12345",
                  "TrafficPolicyName": "trafficPolicyName",
                  "DefaultAction": "DENY"
                }
              ]
            }
          },
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/mailmanager/service/2023-10-17/mailmanager-2023-10-17.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_pinpoint-email.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_ses.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_mailmanager.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_sesv2.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/mailmanager/2023-10-17/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- 3 official example(s) of the operations on this page are not shown: the secret-pattern gate matched a value that is neither one of the documented AWS example credentials on its allowlist nor a value containing the uppercase placeholder marker `EXAMPLE`.
- Source: https://docs.aws.amazon.com/cli/latest/reference/mailmanager/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
