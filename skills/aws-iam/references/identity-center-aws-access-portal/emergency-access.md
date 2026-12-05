---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/emergency-access.html
---

# Set up emergency access to the AWS Management Console

## Signature / Usage

IAM Identity Center is built from highly available AWS infrastructure and uses an Availability Zone architecture to eliminate single points of failure. For an extra layer of protection in the unlikely event of an IAM Identity Center or AWS Region disruption, we recommend that you set up a configuration that you can use to provide temporary access to the AWS Management Console.

AWS enables you to:

- [Connect your third-party IdP to IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-your-identity-source-idp.html).
- Connect your third-party IdP to individual AWS accounts by using [SAML 2.0-based federation](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_saml.html).

If you use IAM Identity Center, you can use these capabilities to create the emergency access configuration described in the following sections. This configuration enables you to use IAM Identity Center as the mechanism for AWS account access. If IAM Identity Center is disrupted, your emergency operations users can sign in to the AWS Management Console through direct federation, by using the same credentials that they use to access their accounts. This configuration works when IAM Identity Center is unavailable, but the IAM data plane and your external identity provider (IdP) are available . If you prefer to not depend on the external IdP, consider setting up [AWS break-glass access](https://docs.aws.amazon.com/wellarchitected/latest/devops-guidance/ag.sad.5-implement-break-glass-procedures.html)

> [!IMPORTANT]
> We recommend that you deploy this configuration before a disruption occurs because you cannot create the configuration if your access to create the required IAM roles is also disrupted. Also, test this configuration periodically to ensure that your team understands what to do if IAM Identity Center is disrupted.

### Summary of emergency access configuration

To configure emergency access, you must complete the following tasks:

1. [Create an emergency operations account in your organization in AWS Organizations](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_accounts_create.html). This account will become your emergency operations account.

1. Connect your IdP to the emergency operations account by using [SAML 2.0-based federation](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_saml.html).

1. In the emergency operations account, [create a role for third-party identity provider federation](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_create_for-idp.html). Also, create an emergency operations role in each of your workload accounts, with your required permissions.

1. [Delegate access to your workload accounts for the IAM role](https://docs.aws.amazon.com/IAM/latest/UserGuide/tutorial_cross-account-with-roles.html) that you created in the emergency operations account. To authorize access to your emergency operations account , create an emergency operations group in your IdP, with no members.

1. Enable the emergency operations group in your IdP to use the emergency operations role by creating a rule in your IdP that [enables SAML 2.0 federated access to the AWS Management Console](https://docs.aws.amazon.com/IAM/latest/UserGuide/tutorial_cross-account-with-roles.html).

During normal operations, no one has access to the emergency operations account because the emergency operations group in your IdP has no members. In the event of an IAM Identity Center disruption, use your IdP to add trusted users to the emergency operations group in your IdP. These users can then sign in to your IdP, navigate to the AWS Management Console, and assume the emergency operations role in the emergency operations account. From there, these users can [switch roles](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_switch-role-console.html) to the emergency access role in your workload accounts where they need to perform operations work.

### How to design your critical operations roles

With this design, you configure a single AWS account in which you federate through IAM, so that users can assume critical operations roles. The critical operations roles have a trust policy that enables users to assume a corresponding role in your workload accounts. The roles in the workload accounts provide the permissions that users require to perform essential work.

The following diagram provides a design overview.

### How to plan your access model

Before you configure emergency access, create a plan for how the access model will work. Use the following process to create this plan.

1. Identify the AWS accounts where emergency operator access is essential during a disruption to IAM Identity Center. For example, your production accounts are probably essential, but your development and test accounts might not be.

1. For that collection of accounts, identify the specific critical roles that you need in your accounts. Across these accounts, be consistent in defining what the roles can do. This simplifies work in your emergency access account where you create cross-account roles. We recommend that you start with two distinct roles in these accounts: Read Only (RO) and Operations (Ops). If required, you can create more roles and map these roles to a more distinct group of emergency access users in your setup.

1. Identify and create emergency access groups in your IdP. The group members are the users to whom you are delegating access to emergency access roles.

1. Define which roles these groups can assume in the emergency access account. To do this, define rules in your IdP that generate claims that list which roles the group can access. These groups can then assume your Read Only or Operations roles in emergency access account. From those roles, they can assume corresponding roles in your workload accounts.

### How to design emergency role, account, and group mapping

The following diagram shows how to map your emergency access groups to roles in your emergency access account. The diagram also shows the cross-account role trust relationships that enable emergency access account roles to access corresponding roles in your workload accounts. We recommend that your emergency plan design use these mappings as a starting point.

### How to create your emergency access configuration

Use the following mapping table to create your emergency access configuration. This table reflects a plan that includes two roles in the workload accounts: Read Only (RO) and Operations (Ops) , with corresponding trust policies and permissions policies. The trust policies enable the emergency access account roles to access the individual workload account roles. The individual workload account roles also have permissions policies for what the role can do in the account. The permissions policies can be [AWS managed policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_managed-vs-inline.html#aws-managed-policies) or [customer managed policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_managed-vs-inline.html#customer-managed-policies).

In this mapping plan, the emergency access account contains two read-only roles and two operations roles. These roles trust your IdP to authenticate and authorize your selected groups to access the roles by passing the names of the roles in assertions. There are corresponding read-only and operations roles in workload Account 1 and Account 2. For workload Account 1, the `EmergencyAccess_RO` role trusts the `EmergencyAccess_Role1_RO` role that resides in the emergency access account. The table specifies similar trust patterns between the workload account read-only and operations roles and the corresponding emergency access roles.

### Emergency preparation tasks

To prepare your emergency access configuration, we recommend that you perform the following tasks before an emergency occurs.

1. Set up a direct IAM federation application in your IdP. If you are using Okta or other external IdPs as your identity source, see [One-time setup of a direct IAM federation application in Okta](https://docs.aws.amazon.com/singlesignon/latest/userguide/emergency-access-one-time-setup-direct-IAM-federation-application-in-idp.html). If you are using Active Directory as your identity source, see [One-time setup of a direct IAM federation application with ADFS](https://docs.aws.amazon.com/singlesignon/latest/userguide/emergency-access-one-time-setup-direct-IAM-federation-application-in-adfs.html).

1. Create an IdP connection in the emergency access account that can be accessed during the event.

1. Create emergency access roles in the emergency access accounts as described in the mapping table above.

1. Create temporary operations roles with trust and permission policies in each of the workload accounts.

1. Create temporary operations groups in your IdP. The group names will depend on the names of the temporary operations roles.

1. Test direct IAM federation.

1. Disable the IdP federation application in your IdP to prevent regular usage.

### Emergency failover process

When an IAM Identity Center instance isn't available and you determine that you must provide emergency access to the AWS Management Console, we recommend the following failover process.

1. The IdP administrator enables the direct IAM federation application in your IdP.

1. Users request access to the temporary operations group through your existing mechanism, such as an email request, Slack channel, or other form of communication.

1. Users that you add to your emergency access groups sign in to the IdP, select the emergency access account, and, users choose a role to use in the emergency access account. From these roles, they can assume roles in corresponding workload accounts that have cross-account trust with the emergency account role.

Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/emergency-access-one-time-setup-direct-IAM-federation-application-in-idp.html

```json
{
    "Version":"2012-10-17",
    "Statement": [
      {
         "Effect":"Allow",
         "Principal":{
            "Federated":"arn:aws:iam::123456789012:saml-provider/[SAML PROVIDER NAME]"
         },
         "Action":[
            "sts:AssumeRoleWithSAML",
            "sts:TagSession"
         ],
         "Condition":{
            "StringEquals":{
               "SAML:aud": [
                        "https://signin.aws.amazon.com/saml",
                        "https://us-west-2.signin.aws.amazon.com/saml",
                        "https://us-west-1.signin.aws.amazon.com/saml",
                        "https://us-east-2.signin.aws.amazon.com/saml"
               ]
            }
         }
      },
      {
         "Effect":"Allow",
         "Principal":{
         "Federated":"arn:aws:iam::123456789012:saml-provider/Okta"
         },
         "Action":"sts:SetSourceIdentity"
       }
   ]
}
```

## Options / Props

### How to create your emergency access configuration

| Account | Roles to create | Trust policy | Permissions policy |
| --- | --- | --- | --- |
| Account 1 | EmergencyAccess\_RO | EmergencyAccess\_Role1\_RO | arn:aws:iam::aws:policy/ReadOnlyAccess |
| Account 1 | EmergencyAccess\_Ops | EmergencyAccess\_Role1\_Ops | arn:aws:iam::aws:policy/job-function/SystemAdministrator |
| Account 2 | EmergencyAccess\_RO | EmergencyAccess\_Role2\_RO | arn:aws:iam::aws:policy/ReadOnlyAccess |
| Account 2 | EmergencyAccess\_Ops | EmergencyAccess\_Role2\_Ops | arn:aws:iam::aws:policy/job-function/SystemAdministrator |
| Emergency access account | EmergencyAccess\_Role1\_RO<br />EmergencyAccess\_Role1\_Ops<br />EmergencyAccess\_Role2\_RO<br />EmergencyAccess\_Role2\_Ops | IdP | AssumeRole for role resource in account |

## Notes

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/emergency-access.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/emergency-access.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/emergency-access-implementation.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/emergency-access-implementation.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13): merged as "Summary of emergency access configuration" (decision 2026-12-02).
- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/emergency-access-implementation-design.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/emergency-access-implementation-design.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13): merged as "How to design your critical operations roles" (decision 2026-12-02).
- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/emergency-access-planning.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/emergency-access-planning.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13): merged as "How to plan your access model" (decision 2026-12-02).
- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/emergency-access-mapping-design.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/emergency-access-mapping-design.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13): merged as "How to design emergency role, account, and group mapping" (decision 2026-12-02).
- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/emergency-access-role-idp-group-creation-mapping-plan.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/emergency-access-role-idp-group-creation-mapping-plan.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13): merged as "How to create your emergency access configuration" (decision 2026-12-02).
- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/emergency-access-prepare-configuration.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/emergency-access-prepare-configuration.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13): merged as "Emergency preparation tasks" (decision 2026-12-02).
- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/emergency-access-failover-steps.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/emergency-access-failover-steps.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13): merged as "Emergency failover process" (decision 2026-12-02).
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/emergency-access-one-time-setup-direct-IAM-federation-application-in-idp.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; it is the trust policy of the emergency access role for SAML federation from the IdP.
- The borrowed trust policy uses the placeholder account ID `123456789012` and the placeholder `[SAML PROVIDER NAME]`; the second statement names an Okta provider (`saml-provider/Okta`), so replace the provider names and account ID with the values of your own environment before real use.
- The diagrams of "How to design your critical operations roles" and "How to design emergency role, account, and group mapping" are images in the source and are not reproduced; the sentences that refer to them are kept verbatim. The mapping table of "How to create your emergency access configuration" is placed under Options / Props.
- The "Topics" link list of the source is not reproduced.
- Distance: this page covers SAML 2.0 direct IAM federation from an external IdP into AWS accounts; GitHub Actions OIDC federation is covered by the `github-docs` skill, and other vendors' organization administration by the `anthropic-admin-platform` / `openai-platform-ops` skills.

## Related

- [identity-center-aws-access-portal](./README.md)
- [Resiliency design and Regional behavior](./resiliency-regional-behavior.md)
- [Failover to an additional Region for AWS account access](./multi-region-failover.md)
- [One-time setup of a direct IAM federation application in Okta](./emergency-access-one-time-setup-direct-iam-federation-application-in-idp.md)
- [One-time setup of a direct IAM federation application with ADFS](./emergency-access-one-time-setup-direct-iam-federation-application-in-adfs.md)
