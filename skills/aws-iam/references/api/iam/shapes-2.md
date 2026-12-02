---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/iam/service/2010-05-08/iam-2010-05-08.json
---

# AWS Identity and Access Management data types (iam) (part 2/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `iam`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/iam/service/2010-05-08/iam-2010-05-08.json#L21687-L21703 (shape `policyType`, lines 21687-21703 of the model file, verbatim):

```json
    "com.amazonaws.iam#policyType": {
      "type": "enum",
      "members": {
        "INLINE": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "INLINE"
          }
        },
        "MANAGED": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "MANAGED"
          }
        }
      }
    },
```

## Options / Props

### permissionCheckStatusType

- Kind: enum

| Value | Description |
|---|---|
| `COMPLETE` |  |
| `IN_PROGRESS` |  |
| `FAILED` |  |

### policyOwnerEntityType

- Kind: enum

| Value | Description |
|---|---|
| `USER` |  |
| `ROLE` |  |
| `GROUP` |  |

### policyScopeType

- Kind: enum

| Value | Description |
|---|---|
| `All` |  |
| `AWS` |  |
| `Local` |  |

### policyType

- Kind: enum

| Value | Description |
|---|---|
| `INLINE` |  |
| `MANAGED` |  |

### sortKeyType

- Kind: enum

| Value | Description |
|---|---|
| `SERVICE_NAMESPACE_ASCENDING` |  |
| `SERVICE_NAMESPACE_DESCENDING` |  |
| `LAST_AUTHENTICATED_TIME_ASCENDING` |  |
| `LAST_AUTHENTICATED_TIME_DESCENDING` |  |

### stateType

- Kind: enum

| Value | Description |
|---|---|
| `UNASSIGNED` |  |
| `ASSIGNED` |  |
| `PENDING_APPROVAL` |  |
| `FINALIZED` |  |
| `ACCEPTED` |  |
| `REJECTED` |  |
| `EXPIRED` |  |

### statusType

- Kind: enum

| Value | Description |
|---|---|
| `Active` |  |
| `Inactive` |  |
| `Expired` |  |

### summaryKeyType

- Kind: enum

| Value | Description |
|---|---|
| `Users` |  |
| `UsersQuota` |  |
| `Groups` |  |
| `GroupsQuota` |  |
| `ServerCertificates` |  |
| `ServerCertificatesQuota` |  |
| `UserPolicySizeQuota` |  |
| `GroupPolicySizeQuota` |  |
| `GroupsPerUserQuota` |  |
| `SigningCertificatesPerUserQuota` |  |
| `AccessKeysPerUserQuota` |  |
| `MFADevices` |  |
| `MFADevicesInUse` |  |
| `AccountMFAEnabled` |  |
| `AccountAccessKeysPresent` |  |
| `AccountPasswordPresent` |  |
| `AccountSigningCertificatesPresent` |  |
| `AttachedPoliciesPerGroupQuota` |  |
| `AttachedPoliciesPerRoleQuota` |  |
| `AttachedPoliciesPerUserQuota` |  |
| `Policies` |  |
| `PoliciesQuota` |  |
| `PolicySizeQuota` |  |
| `PolicyVersionsInUse` |  |
| `PolicyVersionsInUseQuota` |  |
| `VersionsPerPolicyQuota` |  |
| `GlobalEndpointTokenVersion` |  |
| `AssumeRolePolicySizeQuota` |  |
| `InstanceProfiles` |  |
| `InstanceProfilesQuota` |  |
| `Providers` |  |
| `RolePolicySizeQuota` |  |
| `Roles` |  |
| `RolesQuota` |  |

### summaryStateType

- Kind: enum

| Value | Description |
|---|---|
| `AVAILABLE` |  |
| `NOT_AVAILABLE` |  |
| `NOT_SUPPORTED` |  |
| `FAILED` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/iam/service/2010-05-08/iam-2010-05-08.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
