---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_identity-sync.html
---

# AWS Identity Sync IAM actions, resources and condition keys (`identity-sync`)

## Signature / Usage

Use `identity-sync:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `identity-sync` from the Service Authorization Reference.

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `identity-sync:CreateSyncFilter` | Grants permission to create a sync filter on the sync profile | Write | SyncProfileResource\* | not listed |
| `identity-sync:CreateSyncProfile` | Grants permission to create a sync profile for the identity source | Write | not listed | not listed |
| `identity-sync:CreateSyncTarget` | Grants permission to create a sync target for the identity source | Write | SyncProfileResource\* | not listed |
| `identity-sync:DeleteSyncFilter` | Grants permission to delete a sync filter from the sync profile | Write | SyncProfileResource\* | not listed |
| `identity-sync:DeleteSyncProfile` | Grants permission to delete a sync profile from the source | Write | SyncProfileResource\* | not listed |
| `identity-sync:DeleteSyncTarget` | Grants permission to delete a sync target from the source | Write | SyncProfileResource\*, SyncTargetResource\* | not listed |
| `identity-sync:GetSyncProfile` | Grants permission to retrieve a sync profile by using a sync profile name | Read | SyncProfileResource\* | not listed |
| `identity-sync:GetSyncTarget` | Grants permission to retrieve a sync target from the sync profile | Read | SyncProfileResource\*, SyncTargetResource\* | not listed |
| `identity-sync:ListSyncFilters` | Grants permission to list the sync filters from the sync profile | List | SyncProfileResource\* | not listed |
| `identity-sync:StartSync` | Grants permission to start a sync process or to resume a sync process that was previously paused | Write | SyncProfileResource\* | not listed |
| `identity-sync:StopSync` | Grants permission to stop any planned sync process in the sync schedule from starting | Write | SyncProfileResource\* | not listed |
| `identity-sync:UpdateSyncTarget` | Grants permission to update a sync target on the sync profile | Write | SyncProfileResource\*, SyncTargetResource\* | not listed |
| `identity-sync:AllowVendedLogDeliveryForResource` | Grants permission to configure vended log delivery for a Sync Profile | Permissions management, Write | SyncProfileResource\* | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `SyncProfileResource` | `arn:${Partition}:identity-sync:${Region}:${Account}:profile/${SyncProfileName}` | not listed |
| `SyncTargetResource` | `arn:${Partition}:identity-sync:${Region}:${Account}:target/${SyncProfileName}/${SyncTargetName}` | not listed |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_identity-sync.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- No policy example: none of the searched AWS documentation pages (3 page(s) of the service's own guide and 655 pages of the IAM User Guide, Markdown twins retrieved 2026-12-01) contains a JSON policy example whose `Action` or `NotAction` names `identity-sync:`.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
