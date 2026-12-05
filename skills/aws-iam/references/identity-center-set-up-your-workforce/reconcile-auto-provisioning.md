---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/reconcile-auto-provisioning.html
---

# Audit and reconcile auto-provisioned resources

## Signature / Usage

SCIM enables you to automatically provision users, groups, and group memberships from your identity source to IAM Identity Center. This guide helps you verify and reconcile these resources to maintain accurate synchronization.

### Why audit your resources?

Regular auditing helps ensure your access controls remain accurate and your identity provider (IdP) stays properly synchronized with IAM Identity Center. This is particularly important for security compliance and access management.

Resources you can audit:
- Users
- Groups
- Group memberships

You can use AWS Identity Store [APIs](https://docs.aws.amazon.com/singlesignon/latest/IdentityStoreAPIReference/welcome.html) or [CLI commands](https://docs.aws.amazon.com/cli/latest/reference/identitystore/) to conduct the audit and reconciliation. The following examples use AWS CLI commands.

### How to audit resources

Here are examples for how to audit these resources using AWS CLI commands.

Before you begin, ensure you have:
- Administrator access to IAM Identity Center.
- AWS CLI installed and configured. For information, see the [*AWS Command Line Interface User Guide*](https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-welcome.html).
- Required IAM permissions for Identity Store commands.

#### Step 1: List current resources

You can view your current resources using the AWS CLI.

> [!NOTE]
> When using the AWS CLI, pagination is handled automatically unless you specify `--no-paginate`. If you’re calling the API directly (for example, with an SDK or a custom script), handle the `NextToken` in the response. This ensures you retrieve all results across multiple pages.

**Example for users**

```
aws identitystore list-users \
  --region {{REGION}} \
  --identity-store-id {{IDENTITY_STORE_ID}}
```

**Example for groups**

```
aws identitystore list-groups \
  --region {{REGION}} \
  --identity-store-id {{IDENTITY_STORE_ID}}
```

**Example for group memberships**

Adapted (not in the official docs): added the missing line continuation (" \") after {{IDENTITY_STORE_ID}} so that --group-id is part of the same command.

```
aws identitystore list-group-memberships \
  --region {{REGION}} \
  --identity-store-id {{IDENTITY_STORE_ID}} \
  --group-id {{GROUP_ID}}
```

#### Step 2: Compare with your identity source

Compare the listed resources with your identity source to identify any discrepancies, such as:
- Missing resources that should be provisioned in IAM Identity Center.
- Extra resources that should be removed from IAM Identity Center.

**Example for users**

```
# Create missing users
aws identitystore create-user \
  --identity-store-id {{IDENTITY_STORE_ID }}\
  --user-name {{USERNAME}} \
  --display-name {{DISPLAY_NAME}} \
  --name GivenName={{FIRST_NAME}},FamilyName={{LAST_NAME}} \
  --emails Value={{EMAIL}},Primary=true

# Delete extra users
aws identitystore delete-user \
  --identity-store-id {{IDENTITY_STORE_ID}} \
  --user-id {{USER_ID}}
```

**Example for groups**

```
# Create missing groups
aws identitystore create-group \
  --identity-store-id {{IDENTITY_STORE_ID}} \
  {{[group attributes]}}
  
# Delete extra groups
aws identitystore delete-group \
  --identity-store-id {{IDENTITY_STORE_ID }}\
  --group-id {{GROUP_ID}}
```

**Example for group memberships**

```
# Add missing members
aws identitystore create-group-membership \
  --identity-store-id {{IDENTITY_STORE_ID}} \
  --group-id {{GROUP_ID}} \
  --member-id '{"UserId": "{{USER_ID}}"}'
  
# Remove extra members
aws identitystore delete-group-membership \
  --identity-store-id {{IDENTITY_STORE_ID}} \
  --membership-id {{MEMBERSHIP_ID}}
```

### Considerations
- Commands are subject to [service quotas and API throttling](https://docs.aws.amazon.com/singlesignon/latest/userguide/limits.html#ssothrottlelimits).
- When you find many differences during reconciliation, make small, gradual changes to AWS Identity Store. This helps you avoid mistakes that affect multiple users.
- SCIM synchronization can override your manual changes. Check your IdP settings to understand this behavior.

## Notes

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/reconcile-auto-provisioning.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/reconcile-auto-provisioning.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Omitted: the last sentence of the introduction (the pointer to the corresponding operations in the Identity Store API reference), because the source writes its emphasis markers with a space inside, which fails the repository markdown lint.
- Adapted (not in the official docs): the list-group-memberships example in "Step 1: List current resources" lacks a line continuation before --group-id; GroupId is required for ListGroupMemberships (Smithy model aws/api-models-aws commit 5f67801665323ce243c208079783ed895324e99a, see references/api/identitystore/operations-1.md), so " \" was added.
- Caution: {{...}} marks placeholders of the source; replace them with your own values before running the commands.
- Caution: the delete-user, delete-group and delete-group-membership commands delete resources; run them only against verified IDs, and note that SCIM synchronization can override manual changes.
- Caution: {{IDENTITY_STORE_ID }} and {{[group attributes]}} are placeholders as written in the source; replace the whole placeholder, and see references/api/identitystore/ for the optional create-group parameters such as DisplayName and Description.

## Related

- [identity-center-set-up-your-workforce](./README.md)
- [Enable automatic provisioning](./how-to-with-scim.md)
- [Microsoft AD directory](./manage-your-identity-source-ad.md)
