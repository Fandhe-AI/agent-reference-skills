---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/iam-auth-access.html
---

# Identity and access management for IAM Identity Center

## Signature / Usage

Access to IAM Identity Center requires credentials that AWS can use to authenticate your requests. Those credentials must have permissions to access AWS resources, such as an AWS managed application.

Authentication to the AWS access portal is controlled by the directory that you have connected to IAM Identity Center. However, authorization to the AWS accounts that are available to users from within the AWS access portal is determined by two factors:

1. Who has been assigned access to those AWS accounts in the IAM Identity Center console. For more information, see [Single sign-on access to AWS accounts](https://docs.aws.amazon.com/singlesignon/latest/userguide/useraccess.html).

1. What level of permissions have been granted to the users in the IAM Identity Center console to allow them the appropriate access to those AWS accounts. For more information, see [Create, manage, and delete permission sets](https://docs.aws.amazon.com/singlesignon/latest/userguide/permissionsets.html).

The following sections explain how you as an administrator can control access to the IAM Identity Center console or can delegate administrative access for day-to-day tasks from the IAM Identity Center console.

### Authentication

Learn how to access AWS using [IAM identities](https://docs.aws.amazon.com/IAM/latest/UserGuide/id.html).

### Access control

You can have valid credentials to authenticate your requests, but unless you have permissions, you cannot create or access IAM Identity Center resources. For example, you must have permissions to create an IAM Identity Center connected directory.

> [!NOTE]
> If your IAM Identity Center instance is configured with a customer managed KMS key, your IAM Identity Center administrators and other actors who need access to the KMS key will need additional permissions. Refer to [Implementing customer managed KMS keys in AWS IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/identity-center-customer-managed-keys.html).

The following sections describe how to manage permissions for IAM Identity Center. We recommend that you read the overview first.

- [Overview of managing access permissions to your IAM Identity Center resources](https://docs.aws.amazon.com/singlesignon/latest/userguide/iam-auth-access-overview.html)
- [Identity-based policy examples for IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/iam-auth-access-using-id-policies.html)
- [Resource-based policy example for IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/iam-auth-access-using-resource-based-policies.html)
- [Using service-linked roles for IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/using-service-linked-roles.html)

Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/iam-auth-access-overview.html

```json
{
   "Version":"2012-10-17",
   "Statement":[
      {
         "Effect":"Allow",
         "Action":"sso:List*",
         "Resource":"*"
      }
   ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/iam-auth-access.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/iam-auth-access.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/iam-auth-access-overview.html (retrieved 2026-12-02): the page's "Access control" section says that permissions are needed to create or access IAM Identity Center resources, and the borrowed identity-based policy is a minimal example of such permissions (`sso:List*`).
- Caution: the example policy uses `"Resource": "*"` (all resources); it is an intentionally broad official example, so narrow the actions and resources to what you need before real use.

## Related

- [identity-center-security](./README.md)
- [Overview of managing access permissions to your IAM Identity Center resources](./iam-auth-access-overview.md)
