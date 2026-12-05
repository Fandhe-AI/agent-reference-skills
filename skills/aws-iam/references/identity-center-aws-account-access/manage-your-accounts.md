---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-your-accounts.html
---

# Configure access to AWS accounts

## Signature / Usage

Organization instances of IAM Identity Center are integrated with AWS Organizations. This enables you to centrally manage permissions across multiple AWS accounts without configuring access individually to each account.

The following table compares the account access management options that you should consider:

### AWS account types

There are two types of AWS accounts in AWS Organizations:
- **Management account** - The AWS account that is used to create the organization.
- **Member accounts** - The rest of the AWS accounts that belong to an organization.

For more information about AWS account types, see [AWS Organizations Terminology and Concepts](http://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html) in the *AWS Organizations User Guide*.

You can also choose to register a member account as a *delegated administrator* for IAM Identity Center. Users in this account can perform most IAM Identity Center administrative tasks. For more information, see [Delegated administration](https://docs.aws.amazon.com/singlesignon/latest/userguide/delegated-admin.html).

For each task and account type, the following table indicates whether the IAM Identity Center administrative task can be performed by users in the account.

\*Refer to the best practices for delegated administration regarding user and group assignments to the management account.

### Assigning AWS account access

You can use *permission sets* to simplify how you assign users and groups in your organization access to AWS accounts. Permission sets are stored in IAM Identity Center and define the level of access that users and groups have to an AWS account. You can create a single permission set and assign it to multiple AWS accounts within your organization. You can also assign multiple permission sets to the same user.

You can also use [account access manager](https://docs.aws.amazon.com/IAM/latest/UserGuide/account-access-manager.html) — an IAM feature — to assign existing IAM roles to IAM Identity Center users and groups in your organization's accounts. You can use account access manager on its own, or together with permission sets. Account access manager gives you access to the full IAM role feature set, including custom trust policies, role tags for ABAC, and configurable role paths.

For more information about permission sets, see [Create, manage, and delete permission sets](https://docs.aws.amazon.com/singlesignon/latest/userguide/permissionsets.html).

> [!NOTE]
> You can also assign your users single sign-on access to applications. For information, see [Configure access to applications](https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-your-applications.html).

### End-user experience

The *AWS access portal* provides IAM Identity Center users with single sign-on access to all their assigned AWS accounts and applications through a web portal. The AWS access portal is different from the [AWS Management Console](https://docs.aws.amazon.com/awsconsolehelpdocs/latest/gsg/learn-whats-new.html), which is a collection of service consoles for managing AWS resources.

When you create a permission set, the name that you specify for the permission set appears in the AWS access portal as an available role. Users sign in to the AWS access portal, choose an AWS account, and then choose the role. After they choose the role, they can access AWS services by using the AWS Management Console or retrieve temporary credentials to access AWS services programmatically.

To open the AWS Management Console or retrieve temporary credentials to access AWS programmatically, users complete the following steps:

1. Users open a browser window and use the sign-in URL that you provide to navigate to the AWS access portal.

1. Using their directory credentials, they sign in to the AWS access portal.

1. After authentication, on the AWS access portal page, they choose the **Accounts** tab to display the list of AWS accounts to which they have access.

1. Users then choose the AWS account that they want to use.

1. Below the name of the AWS account, any permission sets to which users are assigned appear as available roles. For example, if you assigned user `john_stiles` to the `PowerUser` permission set, the role displays in the AWS access portal as `PowerUser/john_stiles`. Users who are assigned multiple permission sets choose which role to use. Users can choose their role to access the AWS Management Console.

1. In addition to the role, AWS access portal users can retrieve temporary credentials for command line or programmatic access by choosing **Access keys**.

For step-by-step guidance that you can provide to your workforce users, see [Setting up and using the AWS access portal](https://docs.aws.amazon.com/singlesignon/latest/userguide/using-the-portal.html) and [Getting IAM Identity Center user credentials for the AWS CLI or AWS SDKs](https://docs.aws.amazon.com/singlesignon/latest/userguide/howtogetcredentials.html).

### Enforcing and limiting access

When you enable IAM Identity Center, IAM Identity Center creates a service-linked role. You can also use service control policies (SCPs).

#### Delegating and enforcing access

A *service-linked role* is a type of IAM role that is linked directly to an AWS service. After you enable IAM Identity Center, IAM Identity Center can create a service-linked role in each AWS account in your organization. This role provides predefined permissions that allow IAM Identity Center to delegate and enforce which users have single sign-on access to specific AWS accounts in your organization in AWS Organizations. You need to assign one or more users with access to an account, to use this role. For more information, see [Understanding service-linked roles in IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/slrconcept.html) and [Using service-linked roles for IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/using-service-linked-roles.html).

#### Limiting access to the identity store from member accounts

For the identity store service used by IAM Identity Center, users who have access to a member account can use API actions that require **Read** permissions. Member accounts have access to **Read** actions on both the **sso-directory** and **identitystore** namespaces. For more information, see [Actions, resources, and condition keys for AWS IAM Identity Center directory](https://docs.aws.amazon.com/service-authorization/latest/reference/list_awsiamidentitycenterdirectory.html) and [Actions, resources, and condition keys for AWS Identity Store](https://docs.aws.amazon.com/service-authorization/latest/reference/list_awsidentitystore.html) in the *Service Authorization Reference*.

To prevent users in member accounts from using API operations in the identity store, you can [attach a service control policy (SCP)](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps_attach.html). An SCP is a type of organization policy that you can use to manage permissions in your organization. The following example SCP prevents users in member accounts from accessing any API operation in the identity store.

```json
        {
            "Sid": "ExplicitlyBlockIdentityStoreAccess",
            "Effect": "Deny",
            "Action": ["identitystore:*", "sso-directory:*"],
            "Resource": "*"
        }
```

> [!NOTE]
> To ensure your AWS managed applications function well with your IAM Identity Center you should avoid applying this SCP to the AWS accounts where you deployed those applications. Also, if you use delegated administration, you should avoid applying this SCP to the delegated administration account. For more information, see [Best practices](https://docs.aws.amazon.com/singlesignon/latest/userguide/delegated-admin.html#delegated-admin-best-practices).

For more information, see [Service control policies (SCPs)](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps.html) in the *AWS Organizations User Guide*.

### Temporary elevated access for AWS accounts

All access to your AWS account involves some level of privilege. Sensitive operations, such as changing the configuration for a production environment, require special treatment due to scope and potential impact. Temporary elevated access (also known as just-in-time access) is a way to request, approve, and track the use of a permission to perform a specific task during a specified time. Temporary elevated access supplements other forms of access control, such as permission sets and multi-factor authentication.

> [!NOTE]
> To ensure business continuity, we recommend that you [set up emergency access to the AWS Management Console](https://docs.aws.amazon.com/singlesignon/latest/userguide/emergency-access.html).

To address a range of customers' needs, AWS IAM Identity Center integrates with the solutions from AWS Security Competency partners. AWS validates that these solutions address a common set of temporary elevated access requirements. We recommend that you review each partner solution carefully so that you can choose one that best fits your unique needs and preferences, including your business, the architecture of your cloud environment, and your budget.

Validated solutions include [Apono Access Management Platform](https://www.apono.io/), [CyberArk Secure Cloud Access](https://www.cyberark.com/products/secure-cloud-access/), [Okta Access Requests](https://help.okta.com/en-us/Content/Topics/identity-governance/access-requests/ar-overview.htm), and [Tenable](https://ermetic.com/solution/just-in-time/) (previously Ermetic).

Partners can nominate solutions using the AWS Security Competency application in Partner Center. For more information, see [AWS Security Competency Partners](https://aws.amazon.com/security/partner-solutions/).

> [!NOTE]
> If you are using resource-based, Amazon Elastic Kubernetes Service or AWS Key Management Service, see [Referencing permission sets in resource policies, Amazon EKS Cluster config maps, and AWS KMS key policies](https://docs.aws.amazon.com/singlesignon/latest/userguide/referencingpermissionsets.html) before you choose your just-in-time solution.

## Options / Props

### Configure access to AWS accounts

|   | IAM roles with account access manager | IAM Identity Center permission sets | IAM roles with direct IAM federation |
| --- | --- | --- | --- |
| Best for | Workforce users and groups with custom IAM roles that vary across accounts. Decentralized role creation and provisioning with centralized role assignment to users. | Uniform baseline workforce access such as read-only and admin. Centralized role creation and provisioning. | Workloads |
| Scope | Multiple accounts in an AWS organization | Multiple accounts in an AWS organization | Per account |
| IAM role provisioning | + Infrastructure as code (IaC)<br />+ Manual provisioning through the AWS IAM console | Automatically provisioned | + Infrastructure as code (IaC)<br />+ Manual provisioning through the AWS IAM console or external IdP consoles |
| Role-to-identity mapping resides in | Account access manager | IAM Identity Center | External IdP |
| End user experience | Users access AWS accounts through the account access portal URL. Requires IAM Identity Center authentication. | Users access AWS accounts through the AWS access portal URL. | Users access AWS accounts through account-specific SAML applications (icons) in their IdP portal. |
| AWS CLI user experience | User signs into AWS and accesses an AWS account with a specific role in a web browser. User types aws login on the command line to retrieve the IAM role session credentials from the browser. For the duration of the IAM role session, the user can work with the AWS CLI without re-authenticating. | User configures a profile including the desired account and role pair by typing aws configure sso. User types aws sso login to initiate a new session using a profile. If there is no active IAM Identity Center session, the user authenticates in a browser. See the AWS IAM Identity Center User Guide for more details. | Custom integrations using AWS SDK credential providers |

### AWS account types

| IAM Identity Center administrative tasks | Member account | Delegated administrator account | Management account |
| --- | --- | --- | --- |
| Read users or groups (reading the group itself and the group's membership) | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/icon-yes.png) Yes |
| Add, edit, or delete users or groups | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/icon-yes.png) Yes\* | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/icon-yes.png) Yes |
| Enable or disable user access | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/icon-yes.png) Yes |
| Enable, disable, or manage incoming attributes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/icon-yes.png) Yes |
| Change or manage identity sources | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/icon-yes.png) Yes |
| Create, edit, or delete customer managed applications | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/icon-yes.png) Yes |
| Create, edit, or delete AWS managed applications | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/icon-yes.png) Yes |
| Configure MFA | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/icon-yes.png) Yes |
| Manage permission sets not provisioned in the management account | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/icon-yes.png) Yes | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/icon-yes.png) Yes |
| Manage permission sets provisioned in the management account | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/icon-yes.png) Yes |
| Enable IAM Identity Center | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/icon-yes.png) Yes |
| Delete IAM Identity Center configuration | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/icon-yes.png) Yes |
| Enable or disable user access in the management account | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/icon-yes.png) Yes |
| Register or deregister a member account as a delegated administrator | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/icon-no.png) No | ![](https://docs.aws.amazon.com/singlesignon/latest/userguide/images/icon-yes.png) Yes |

## Notes

<!-- markdownlint-disable-file MD045 -->

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-your-accounts.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-your-accounts.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/temporary-elevated-access.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/temporary-elevated-access.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13): merged as "Temporary elevated access for AWS accounts" (decision 2026-12-02).
- Caution: the SCP in the page denies `identitystore:*` and `sso-directory:*` on `"Resource": "*"`; it is an intentionally broad official example, and the page itself says to avoid applying it to accounts that host AWS managed applications or the delegated administration account.

## Related

- [identity-center-aws-account-access](./README.md)
- [Delegated administration](./delegated-admin.md)
- [Assign user or group access to AWS accounts](./assignusers.md)
- [Create, manage, and delete permission sets](./permissionsets.md)
