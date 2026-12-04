---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/aam-view-assignments.html
---

# View or search account assignments

## Signature / Usage

You can view account assignments in several ways.

### Console

For all procedures in this section, sign in to the management account (or delegated admin account), select the Region where account access manager is enabled, and navigate to Account access manager in the IAM console.

#### Accounts tab

**View user or group access from the Accounts tab**

1. Choose the **Accounts** tab.

1. By default, you see the Hierarchy view. You can switch to the List view if desired. You can search accounts by their name, ID, email, and OU ID. When you find the desired account, choose its name.

1. On the account page, you can see the account assignments in the **Account access assignments** section. You can filter them further by username, user ID, group name, group ID, and IAM role ARN.

#### Users tab

**View user access from the Users tab**

1. Choose the **Users** tab.

1. Search for the user by name or user ID. When you find the desired user, choose the username.

1. On the user page, you can see the user's account assignments. You can filter them further by account ID, account name, and IAM role ARN.

#### Groups tab

**View group access from the Groups tab**

1. Choose the **Groups** tab.

1. Search for the group by name or group ID. When you find the desired group, choose the group name.

1. On the group page, you can see the group's account assignments. You can filter them further by account ID, account name, and IAM role ARN.

### AWS CLI

The following commands illustrate how to retrieve account assignments using different filters. The CLI refers to assignments as entitlements.

**Retrieve first 100 assignments (entitlements) for a specific account**

```bash
aws account-access list-entitlements \
    --region <Region> \
    --application-arn "<Account_access_manager_ARN>" \
    --filter '{
      "principalRole": {
        "account": "<ACCOUNT_ID>"
      }
    }' \
    --max-results 100
```

**Retrieve all assignments (entitlements) for a specific user**

Adapted (not in the official docs): the filter is nested as `principalRole` > `principal` > `identityCenter` > `userId`, which is the structure of `EntitlementFilter` in the API reference; the source page shows a top-level `principal` with `type` and `id`.

```bash
aws account-access list-entitlements \
    --region <Region> \
    --application-arn "<Account_access_manager_ARN>" \
    --filter '{
      "principalRole": {
        "principal": {
          "identityCenter": {
            "userId": "<USER_ID>"
          }
        }
      }
    }'
```

**Retrieve all assignments (entitlements) for a specific group**

Adapted (not in the official docs): the filter is nested as `principalRole` > `principal` > `identityCenter` > `groupId`, which is the structure of `EntitlementFilter` in the API reference; the source page shows a top-level `principal` with `type` and `id`.

```bash
aws account-access list-entitlements \
    --region <Region> \
    --application-arn "<Account_access_manager_ARN>" \
    --filter '{
      "principalRole": {
        "principal": {
          "identityCenter": {
            "groupId": "<GROUP_ID>"
          }
        }
      }
    }'
```

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/aam-view-assignments.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/aam-view-assignments.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Adapted from the official docs: the user and group filter examples of the source page (top-level `principal` with `type` / `id`) do not match the `EntitlementFilter` structure (`principalRole` > `principal` > `identityCenter` > `userId` / `groupId`) of the API reference, so the examples use the API structure.

## Related

- [account-access-manager](./README.md)
- [Assign and remove access](./aam-assign-remove-access.md)
- [Sessions and access control](./aam-sessions-access-control.md)
- [Getting started with account access manager](./account-access-manager-getting-started.md)
