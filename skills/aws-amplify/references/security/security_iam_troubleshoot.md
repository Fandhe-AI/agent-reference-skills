---
source: https://docs.aws.amazon.com/amplify/latest/userguide/security_iam_troubleshoot.html
---

# Troubleshooting AWS Amplify identity and access

## Signature / Usage

Use the following information to help you diagnose and fix common issues that you might encounter when working with AWS Amplify and IAM.

### I am not authorized to perform an action in AWS Amplify

If you receive an error that you’re not authorized to perform an action, your policies must be updated to allow you to perform the action.

The following example error occurs when the `mateojackson` IAM user tries to use the console to view details about a fictional `my-example-widget` resource but does not have the fictional `amplifygen3:GetWidget` permissions.

```
User: arn:aws:iam::123456789012:user/mateojackson is not authorized to perform: amplifygen3:GetWidget on resource: my-example-widget
```

In this case, the policy for the `mateojackson` user must be updated to allow access to the `my-example-widget` resource by using the `amplifygen3:GetWidget` action.

If you need help, contact your AWS administrator. Your administrator is the person who provided you with your sign-in credentials.

### I am not authorized to perform iam:PassRole

If you receive an error that you’re not authorized to perform the `iam:PassRole` action, then you must contact your administrator for assistance. Your administrator is the person that provided you with your user name and password. Ask that person to update your policies to allow you to pass a role to AWS Amplify.

Some AWS services allow you to pass an existing role to that service, instead of creating a new service role or service-linked role. To do this, you must have permissions to pass the role to the service.

The following example error occurs when an IAM user named `marymajor` tries to use the console to perform an action in AWS Amplify. However, the action requires the service to have permissions granted by a service role. Mary does not have permissions to pass the role to the service.

```
User: arn:aws:iam::123456789012:user/marymajor is not authorized to perform: iam:PassRole
```

In this case, Mary asks her administrator to update her policies to allow her to perform the `iam:PassRole` action.

### I want to allow people outside of my AWS account to access my AWS Amplify resources

You can create a role that users in other accounts or people outside of your organization can use to access your resources. You can specify who is trusted to assume the role. For services that support resource-based policies or access control lists (ACLs), you can use those policies to grant people access to your resources.

To learn more, consult the following:
- To learn whether AWS Amplify supports these features, see [How AWS Amplify works with IAM](https://docs.aws.amazon.com/amplify/latest/userguide/security_iam_service-with-iam.html).
- To learn how to provide access to your resources across AWS accounts that you own, see [Providing access to an IAM user in another AWS account that you own](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_common-scenarios_aws-accounts.html) in the *IAM User Guide*.
- To learn how to provide access to your resources to third-party AWS accounts, see [Providing access to AWS accounts owned by third parties](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_common-scenarios_third-party.html) in the *IAM User Guide*.
- To learn how to provide access through identity federation, see [Providing Access to Externally Authenticated Users (Identity Federation)](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_common-scenarios_federated-users.html) in the *IAM User Guide*.
- To learn the difference between using roles and resource-based policies for cross-account access, see [How IAM roles differ from resource-based policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_compare-resource-policies.html) in the *IAM User Guide*.

## Notes

- Source: https://docs.aws.amazon.com/amplify/latest/userguide/security_iam_troubleshoot.html (Markdown twin https://docs.aws.amazon.com/amplify/latest/userguide/security_iam_troubleshoot.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-08)
- Omitted: the **Topics** link list of the source page.
- Mechanical change: heading levels are shifted under the template sections; list markers `+` are written as `-` followed by one space; links are written as absolute URLs of the official pages; the wording is unchanged.

## Related

- [README](./README.md)
- [Identity and access management for AWS Amplify](./security-iam.md)
- [How AWS Amplify works with IAM](./security_iam_service-with-iam.md)
