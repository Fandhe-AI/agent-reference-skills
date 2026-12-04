---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/aam-get-started-with-aam-portal.html
---

# Getting started with the account access portal

## Signature / Usage

### Finding the account access portal URL

To find the account access portal URL, choose the **Settings** tab in the account access manager console. Look up the **Application URL** in the **Instance details** section. The URL follows the pattern `https://[Tenant-ID].account-access.[Region].app.aws`. Tenant-ID is a unique random identifier associated with account access manager.

If you use the AWS CLI, you can find the tenant ID by running the following CLI command in your organization's management or delegated administrator account.

```bash
aws account-access list-applications
```

The response contains information about account access manager including the application ARN and the tenant ID. Use the tenant ID and the Region code of account access manager to construct the application URL. Follow the pattern provided earlier in this section.

```json
{
    "applications": [
        {
            "applicationArn": "arn:aws:account-access:us-west-2:123456789012:application/1234567890abcdef",
            "tenantId": "aa-gyxmap389",
            "createdAt": "2026-03-27T18:31:19+00:00",
            "updatedAt": "2026-03-27T18:31:19+00:00"
        }
    ]
}
```

### Setting up a vanity portal URL

For instructions on implementing custom vanity domains, see [Regional routing for AWS access portals: Implementing custom vanity domains for IAM Identity Center](https://aws.amazon.com/blogs/security/regional-routing-for-aws-access-portals-implementing-custom-vanity-domains-for-iam-identity-center/) on the AWS Security Blog. You can adapt these instructions to the URL pattern of the account access portal.

### Communicating with your users

Communicate the following to your workforce users:

- The account access portal URL.
- The account access portal is available to your users also as an application in the **Applications** tab in the AWS access portal.
- If you enabled launching the account access portal from an external identity provider portal or another portal outside AWS, include this information in the communication.

### Workforce access

Account access manager enables you to assign AWS account access to your workforce users and groups in IAM Identity Center by mapping them to IAM roles in your AWS accounts. If you are new to IAM Identity Center, see [Set up workforce access to AWS resources](https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-your-workforce-access.html) in the *AWS IAM Identity Center User Guide* for information about authentication sessions, user access management, password management, and multi-factor authentication.

#### User portals

To access the AWS accounts assigned to them, your workforce users can navigate directly to the account access portal using a bookmark, or launch it from within the AWS access portal.

Your users might interact with two user portals:

**Account access portal**  
This is a portal (URL) that allows workforce users to access the AWS accounts assigned to them using account access manager. This portal (URL) can be bookmarked for direct access and is also available in the AWS access portal as an AWS managed application.

**AWS access portal**  
This is the main entry point into AWS for IAM Identity Center users. This portal displays all AWS applications that users have access to, including the account access portal.

> [!TIP]
> We recommend bookmarking both portals for faster navigation. If you use an external identity provider, you can also create bookmark apps for both portals there.

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/aam-get-started-with-aam-portal.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/aam-get-started-with-aam-portal.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/aam-workforce-access.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/aam-workforce-access.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01): merged as "Workforce access" (decision 2026-12-02).
- IAM Identity Center configuration itself (identity sources, the AWS access portal, authentication sessions) is documented in the AWS IAM Identity Center User Guide, not in this skill.

## Related

- [account-access-manager](./README.md)
- [Sessions and access control](./aam-sessions-access-control.md)
- [User access to AWS accounts](./aam-user-access-to-aws-accounts.md)
- [Getting started with account access manager](./account-access-manager-getting-started.md)
