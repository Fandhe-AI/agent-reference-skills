---
source: https://docs.aws.amazon.com/amplify/latest/userguide/cross-service-confused-deputy-prevention.html
---

# Cross-service confused deputy prevention

## Signature / Usage

> [!NOTE]
> **Welcome to the new AWS Amplify**  
> Amplify now puts hosting, a Postgres database, and sign-in in one AWS account. Deploy from your terminal or from Git, check every change in a preview first, and roll back in one step if something breaks.  
> Looking for Amplify Hosting? See the [Amplify Hosting User Guide](https://docs.aws.amazon.com/amplify/hosting/userguide/welcome.html).

The *confused deputy* problem is a security issue in which an entity that doesn’t have permission to perform an action can coerce a more-privileged entity to perform the action. In AWS, cross-service impersonation can result in a confused deputy problem.

Amplify takes an IAM role from you in two places: the environment role that you give to `CreateEnvironment` or `UpdateEnvironment` (`aws amplifygen3 env edit --role-arn`), and the operator role that you give to `CreateNetworkConnector` (`aws amplifygen3 network create`). Amplify accepts only a role in the account of the caller, and checks that the caller has `iam:PassRole` on it. Amplify assumes your environment’s role to run your app and to write a deployment’s migration output to that app’s deployment log. Each request that assumes the role carries the `aws:SourceAccount` and `aws:SourceArn` global condition keys, set to your AWS account and the environment the deployment is for, so a trust policy that conditions on them admits Amplify only for that environment. In `scoped` role permissions mode, Amplify also applies a session policy that limits the session to what the environment’s integrations need. In `full` mode, there is no session policy.

Snippet taken from https://docs.aws.amazon.com/amplify/latest/userguide/add-IAM-roles.html

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Principal": {
        "Service": "amplifygen3.amazonaws.com"
      },
      "Action": "sts:AssumeRole",
      "Condition": {
        "StringEquals": {
          "aws:SourceAccount": "111122223333"
        },
        "ArnLike": {
          "aws:SourceArn": "arn:aws:amplifygen3:us-east-1:111122223333:app/my-app/environment/*"
        }
      }
    }
  ]
}
```

Put differently trusted workloads in **different AWS accounts**, because the account is the boundary Amplify enforces for backend data access.

## Notes

- Source: https://docs.aws.amazon.com/amplify/latest/userguide/cross-service-confused-deputy-prevention.html (Markdown twin https://docs.aws.amazon.com/amplify/latest/userguide/cross-service-confused-deputy-prevention.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-08)
- Snippet taken from https://docs.aws.amazon.com/amplify/latest/userguide/add-IAM-roles.html (retrieved 2026-12-24): the source page has no code, so the trust policy that conditions on `aws:SourceAccount` and `aws:SourceArn` is borrowed.
- Mechanical change: heading levels are shifted under the template sections; callouts are written as GitHub alerts; spaces just inside emphasis markers (`** text **`) are removed; the wording is unchanged.

## Related

- [README](./README.md)
- [Identity and access management for AWS Amplify](./security-iam.md)
- [Permissions for your app](../customize-your-app/add-IAM-roles.md)
- [Connect your app to private resources](../customize-your-app/customize-your-app-vpc.md)
