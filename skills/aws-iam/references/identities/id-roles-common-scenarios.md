---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_common-scenarios.html
---

# Common scenarios for IAM roles

## Signature / Usage

As with most AWS features, you generally have two ways to use a role: interactively in the IAM console, or programmatically with the AWS CLI, Tools for Windows PowerShell, or API.
- IAM users in your account using the IAM console can *switch to* a role to temporarily use the permissions of the role in the console. The users give up their original permissions and take on the permissions assigned to the role. When the users exit the role, their original permissions are restored.
- An application or a service offered by AWS (like Amazon EC2) can *assume* a role by requesting temporary security credentials for a role with which to make programmatic requests to AWS. You use a role this way so that you don't have to share or maintain long-term security credentials (for example, by creating an IAM user) for each entity that requires access to a resource.

> [!NOTE]
> This guide uses the phrases *switch to a role* and *assume a role* interchangeably.

The simplest way to use roles is to grant your IAM users permissions to switch to roles that you create within your own or another AWS account. They can switch roles easily using the IAM console to use permissions that you don't ordinarily want them to have, and then exit the role to surrender those permissions. This can help prevent *accidental* access to or modification of sensitive resources.

For more complex uses of roles, such as granting access to applications and services, or federated external users, you can call the `AssumeRole` API. This API call returns a set of temporary credentials that the application can use in subsequent API calls. Actions attempted with the temporary credentials have only the permissions granted by the associated role. An application doesn't have to "exit" the role the way a user in the console does; rather the application simply stops using the temporary credentials and resumes making calls with the original credentials.

Federated users sign in by using credentials from an identity provider (IdP). AWS then provides temporary credentials to the trusted IdP to pass on to the user for including in subsequent AWS resource requests. Those credentials provide the permissions granted to the assigned role.

Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_permissions-to-switch.html

```json
{
    "Version":"2012-10-17",
    "Statement": {
        "Effect": "Allow",
        "Action": "sts:AssumeRole",
        "Resource": "arn:aws:iam::{{111122223333}}:role/Test*"
    }
}
```

### Access for non-AWS workloads

An [IAM role](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles.html) is an object in AWS Identity and Access Management (IAM) that is assigned [permissions](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html). When you [assume that role](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_manage-assume.html) using an IAM identity or an identity from outside of AWS, it provides you with temporary security credentials for your role session. You might have workloads running in your data center or other infrastructure outside of AWS that must access your AWS resources. Instead of creating, distributing, and managing long-term access keys, you can use AWS Identity and Access Management Roles Anywhere (IAM Roles Anywhere) to authenticate your non-AWS workloads. IAM Roles Anywhere uses X.509 certificates from your certificate authority (CA) to authenticate identities and securely provide access to AWS services with the temporary credentials provided by an IAM role.

**To use IAM Roles Anywhere**

1. Set up a CA using [AWS Private Certificate Authority](https://docs.aws.amazon.com/privateca/latest/userguide/PcaWelcome.html) or use a CA from your own PKI infrastructure.

1. After you have set up a CA, you create an object in IAM Roles Anywhere called a *trust anchor*. This anchor establishes trust between IAM Roles Anywhere and your CA for authentication.

1. You can then configure your existing IAM roles, or create new roles that trust the IAM Roles Anywhere service.

1. Authenticate your non-AWS workloads with IAM Roles Anywhere using the trust anchor. AWS grants the non-AWS workload temporary credentials to the IAM role that has access to your AWS resources.

### Access to an AWS service

Many AWS services require that you use roles to control what that service can access. A role that a service assumes to perform actions on your behalf is called a [service role](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles.html#iam-term-service-role). When a role serves a specialized purpose for a service, it can be categorized as a [service-linked role](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles.html#iam-term-service-linked-role). See the [AWS documentation](https://docs.aws.amazon.com/) for each service to see if it uses roles and to learn how to assign a role for the service to use.

For details about creating a role to delegate access to a service offered by AWS, see [Create a role to delegate permissions to an AWS service](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_create_for-service.html).

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_common-scenarios.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_common-scenarios.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_common-scenarios_non-aws.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_common-scenarios_non-aws.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01): merged as "Access for non-AWS workloads" (decision 2026-12-02).
- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_common-scenarios_services.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_common-scenarios_services.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01): merged as "Access to an AWS service" (decision 2026-12-02).
- Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_permissions-to-switch.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; it is a policy that lets a user assume (switch to) a role, which is how the scenarios of this page are used.

## Related

- [identities](./README.md)
- [id-roles](./id-roles.md)
- [id-roles-manage-assume](./id-roles-manage-assume.md)
- [id-roles-create-for-service](./id-roles-create-for-service.md)
