---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/id.html
---

# IAM Identities

## Signature / Usage

An IAM identity can be associated with one or more policies, which determine what actions an identity is authorized to perform, on which AWS resources, and under what conditions. IAM identities include IAM users, IAM groups, and IAM roles. An IAM entity is a type of identity that represents a human user or programmatic workload that can be authenticated and then authorized to perform actions in AWS accounts. IAM entities include IAM users and IAM roles. For definitions for commonly used terms, see [Terms](https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction_identity-management.html#intro-structure-terms).

You can federate existing identities from an external identity provider. These identities will assume IAM roles to access AWS resources. For more information, see [Identity providers and federation into AWS](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers.html).

You can also use AWS IAM Identity Center to create and manage identities and access to AWS resources. IAM Identity Center permission sets automatically create the IAM roles needed to provide access to resources. For more information, see [What is IAM Identity Center?](https://docs.aws.amazon.com/singlesignon/latest/userguide/what-is.html)

You can use [account access manager](https://docs.aws.amazon.com/IAM/latest/UserGuide/account-access-manager.html) — an IAM feature that lets you assign existing IAM roles with the full IAM role feature set to IAM Identity Center users and groups. You can use it alongside permission sets or on its own.

The AWS account root user is an AWS account principal that is created when your AWS account is established. The root user has access to all AWS services and resources in the account. For more information, see [IAM root user](https://docs.aws.amazon.com/IAM/latest/UserGuide/id.html#id_root).

> [!NOTE]
> Follow the [Security best practices in IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices-use-cases.html) when working with IAM identities.
> Follow the [root user best practices for your AWS account](https://docs.aws.amazon.com/IAM/latest/UserGuide/root-user-best-practices.html) when working with the root user.
> If you're having trouble signing in, see [Sign in to the AWS Management Console](https://docs.aws.amazon.com/signin/latest/userguide/console-sign-in-tutorials.html).

### IAM root user

When you first create an AWS account, you begin with one sign-in identity that has complete access to all AWS services and resources in the account. This identity is called the AWS account *root user*. For more information, see [AWS account root user.](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_root-user.html)

### IAM users

For more information, see [IAM users](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_users.html).

### IAM user groups

An *IAM user group* is an identity that specifies a collection of IAM users. For more information, see [User groups](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_groups.html).

### IAM roles

An *IAM role* is an identity within your AWS account that has specific permissions. It's similar to an IAM user, but isn't associated with a specific person. For more information, see [IAM roles](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles.html).

**Preview release**  
Agent and workload identity is in preview release for AWS Identity and Access Management (IAM) and is subject to change.

You can give each of your AI agents and other workloads, such as containers and microservices, its own verifiable identity with IAM. The AWS service that runs the workload reports facts about it to AWS Security Token Service (AWS STS). AWS STS checks them against your attestation policy and adds the identity to the workload's IAM role session. The role still determines what the workload can do. The agent or workload identity says which workload is doing it, so AWS CloudTrail and your policies can tell workloads apart even when they share a role. You refer to an agent or workload identity in the Condition element of a policy, with condition keys such as `aws:OriginIdentity/Subject`, and the IAM role carries its permissions. For more information, see [Agent and workload identity (Preview)](https://docs.aws.amazon.com/IAM/latest/UserGuide/agent-workload-identity.html).

Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_control-access_assumerole.html

```json
{
  "Version":"2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": "s3:ListBucket",
      "Resource": "arn:aws:s3:::productionapp"
    },
    {
      "Effect": "Allow",
      "Action": [
        "s3:GetObject",
        "s3:PutObject",
        "s3:DeleteObject"
      ],
      "Resource": "arn:aws:s3:::productionapp/*"
    }
  ]
}
```

### IAM for agents

**Preview release**  
Agent and workload identity is in preview release for AWS Identity and Access Management (IAM) and is subject to change.

Use AWS Identity and Access Management (IAM) to give your AI agents and other workloads their own verifiable identities and control what they can access, and to authorize AI agents to access AWS for your employees through your enterprise identity provider.

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/id.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/id.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/iam-for-agents.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/iam-for-agents.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01): merged as "IAM for agents" (decision 2026-12-02).
- Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_control-access_assumerole.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed because the "IAM roles" section describes what a role can do, and the borrowed policy is a permissions policy of a role from the page on permissions for AssumeRole API operations.
- Mechanical change (MD051): in-page fragment links were made absolute URLs of this page; the wording is unchanged.
- Omitted: the first sentence of "IAM users" (its emphasis markup in the Markdown twin fails MD037 and cannot be reproduced verbatim); see https://docs.aws.amazon.com/IAM/latest/UserGuide/id_users.html.
- Omitted: the Topics link list of "IAM for agents" (page navigation).
- Distance: this page describes IAM identities and IAM Identity Center only; for GitHub Actions OIDC federation see `github-docs`, and for organization administration of other vendors see `anthropic-admin-platform` and `openai-platform-ops`.

## Related

- [overview](./README.md)
- [What is IAM?](./introduction.md)
- [Access management for AWS resources](./access.md)
