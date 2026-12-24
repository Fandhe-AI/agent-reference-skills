---
source: https://docs.aws.amazon.com/amplify/latest/userguide/add-IAM-roles.html
---

# Permissions for your app

## Signature / Usage

> [!NOTE]
> **Welcome to the new AWS Amplify**  
> Amplify now puts hosting, a Postgres database, and sign-in in one AWS account. Deploy from your terminal or from Git, check every change in a preview first, and roll back in one step if something breaks.  
> Looking for Amplify Hosting? See the [Amplify Hosting User Guide](https://docs.aws.amazon.com/amplify/hosting/userguide/welcome.html).

Each environment of your app has an execution role, an AWS Identity and Access Management (IAM) role that grants access to AWS resources during build and runtime. AWS Amplify assumes the role and passes its credentials to your app.

Two things determine what your app can do:

 **The role’s permissions**  
You control what the role allows through the policies that you attach to it.

 **The environment’s permission mode**  
In the default *scoped* mode, Amplify also limits your server code at runtime to what the environment’s integrations need. Your `deploy.install` and `deploy.build` commands run with all of the role’s permissions.

### The role that Amplify creates

When you create an app, Amplify creates an execution role for its `preview` and `production` environments. When you create an environment, Amplify creates a role for it too. Each role has the `PowerUserAccess` managed policy. Each role trusts the Amplify service only for your account and that environment, through the `aws:SourceAccount` and `aws:SourceArn` condition keys.

Your code calls AWS services with the default credentials of the AWS SDK. You don’t store access keys or assume a role in your code.

You can use your own role instead. For more information, see [Use your own role](https://docs.aws.amazon.com/amplify/latest/userguide/add-IAM-roles.html#add-IAM-roles-own).

### Permission modes

The following table describes the permission modes.

| Mode | What your app can do |
| --- | --- |
| Scoped (default) | Only what the role allows **and** what the environment needs. For each deployment, Amplify applies a session policy that limits your server code at runtime to the following:<br />\* Actions that each connected integration needs, on that integration’s resource. \* Database access, if your app has a backend: `amplifygen3:Connect` on the environment’s branches and `signin:CreateOAuth2Token`. \* Writing logs to CloudWatch Logs. \* Refreshing the cache for the deployment’s own environment.<br />Amplify denies anything else that the role allows. |
| Full | Everything that the role allows. Amplify applies no session policy. |

Use the scoped mode when possible. Use the full mode when your code calls AWS services that no first-party integration covers. Also use the full mode when you connect an integration that Amplify can’t scope. In the full mode, give the role only the permissions that your app needs.

If the session policy for a deployment is too large, the deployment fails.

Use the following AWS CLI command to show the session policy that a deployment runs with, replacing `<deployment-id>` with the deployment’s ID. The policy is in `SessionPolicy` in the JSON output. The text output doesn’t show it.

```bash
aws amplifygen3 deployment get --id <deployment-id> --output json
```

#### Change the permission mode

The new mode takes effect on the next deployment of the environment.

 **In the console**

To change the permission mode in the console, do the following:

1. Sign in to the Amplify console.

1. Choose an app.

1. In the left navigation pane, choose **Settings**.

1. Choose the environment.

1. Under **Permissions**, choose **Edit permissions**.

1. Select or clear **Allow full permissions**.

1. Choose **Save permissions**.

 **Using the CLI**

The following AWS CLI command sets the `production` environment to the full mode. To return to the scoped mode, pass `scoped`.

```bash
aws amplifygen3 env edit --env production --role-permissions-mode full
```

You can also set the mode when you create an app or an environment, with `--role-permissions-mode` on `aws amplifygen3 create` and `aws amplifygen3 env create`.

### Use your own role

To use a role of your own, the role must trust the Amplify service principal, `amplifygen3.amazonaws.com`. Attach the following trust policy to the role. Replace `111122223333` with your AWS account ID, `us-east-1` with your AWS Region, and `my-app` with your app’s name. The conditions let Amplify assume the role only for your account and app.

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

You need permission to pass the role to Amplify (`iam:PassRole`) to give a role to an environment, to switch an environment to the `full` mode, and to run `aws amplifygen3 create` and `aws amplifygen3 env create`.

 **In the console**

To give an environment your own role in the console, do the following:

1. Sign in to the Amplify console.

1. Choose an app.

1. In the left navigation pane, choose **Settings**.

1. Choose the environment.

1. Under **Permissions**, choose **Edit permissions**.

1. For **Role**, choose the role.

1. Choose **Save permissions**.

 **Using the CLI**

In the following example, replace `111122223333` with your AWS account ID and `my-app-production-role` with the role’s name:

```bash
aws amplifygen3 env edit --env production --role-arn arn:aws:iam::111122223333:role/my-app-production-role
```

The new role takes effect on the next deployment of the environment. Use a separate role for each environment. This way, a change to the `preview` role can’t affect `production`.

### Permissions for an app with a backend

Your backend has two kinds of callers. Browsers and mobile apps call it with the publishable key, the public key of a backend branch, and with a user’s session after sign-in. Those calls get the `anon` or `authenticated` database role, so the row level security (RLS) policies in your migrations decide what each one can read and change. Your app’s deployed server code is the other caller. It uses the environment’s execution role, the same IAM role that this page describes, and it can do more than any browser.

Server code reaches your backend in two ways, and RLS filters neither of them:
- **Signed requests** – `createServerAdmin`, and `createClient` with `awsCredentialsProvider`, sign each request with the role’s AWS credentials. A signed request from your own account, from a role that has the `amplifygen3:Connect` permission, gets the `service_role` database role, which bypasses RLS. The request needs no publishable key.

  For a signed request, `aws:SourceIp` isn’t the requester’s IP address. Don’t use `aws:SourceIp` conditions to limit signed requests.
- **Database connections** – `@aws-amplifygen3/db-js` connects to PostgreSQL through the branch’s database relay, the endpoint that carries PostgreSQL connections to the branch’s database. It uses the role to get an AWS Sign-In token, and the relay checks `amplifygen3:Connect` on the branch. It logs in as `amplify_admin`, the role that owns your tables.

Because RLS doesn’t filter these calls, your server code decides which rows each of your users may see or change. Keep both ways in server code, never in code that runs in the browser. Don’t put AWS access keys in your app’s environment variables, because the deployment already gives your code the role’s credentials.

With the environment’s permission mode, described in [Permission modes](https://docs.aws.amazon.com/amplify/latest/userguide/add-IAM-roles.html#add-IAM-roles-modes), you choose whether each deployment narrows the role. The following table shows how the mode affects these calls:

| Mode | Backend access from deployed code |
| --- | --- |
| Scoped (default) | Each deployment’s session policy allows `amplifygen3:Connect` only on the branches of the deployment’s own environment, in your own account, and `signin:CreateOAuth2Token` for the AWS Sign-In token. Both ways work with the role that Amplify creates. |
| Full | Everything that the role allows. A role that Amplify creates has the `PowerUserAccess` managed policy. A role of your own needs the two statements that follow, in either mode, because a session policy can only narrow what the role allows. |

If you use the role that Amplify creates, you don’t need to add anything. If you use your own role, it needs two permissions. `amplifygen3:Connect` lets the role reach the branches of your backend, and `signin:CreateOAuth2Token` lets it get the AWS Sign-In token that the database relay accepts in place of a password.

In the following policy, replace these values:
- `<region>` – Your app’s AWS Region
- `<account>` – Your AWS account ID
- `<app>` – Your app’s name
- `<env>` – The environment’s name

Add the following two statements to your role’s policy:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "BackendConnect",
      "Effect": "Allow",
      "Action": "amplifygen3:Connect",
      "Resource": "arn:aws:amplifygen3:<region>:<account>:app/<app>/environment/<env>/branch/*",
      "Condition": { "StringEquals": { "aws:ResourceAccount": "<account>" } }
    },
    {
      "Sid": "BackendDatabaseToken",
      "Effect": "Allow",
      "Action": "signin:CreateOAuth2Token",
      "Resource": "arn:aws:signin:*:*:service-principal/amplifygen3.amazonaws.com"
    }
  ]
}
```

The `BackendConnect` statement lets the role reach every branch of one environment. To allow one branch only, replace `*` with the branch’s name, as `aws amplifygen3 branch get` shows it in the branch ARN.

If `createServerAdmin` returns 403 from a deployed route but works from your computer, read the deployment’s `SessionPolicy`. Replace `<deployment-id>` with the deployment’s ID:

```bash
aws amplifygen3 deployment get --id <deployment-id> --output json
```

If it doesn’t allow `amplifygen3:Connect`, set the environment to the full mode. With the full mode, your code gets every permission on the role, so review the role first. To set the full mode, run the following command, and then deploy again:

```bash
aws amplifygen3 env edit --env production --role-permissions-mode full
```

To send your app’s own email, such as an order confirmation, through the Amazon SES API, the environment’s role needs `ses:SendEmail`, and the environment needs the full mode. SES SMTP credentials need neither.

For the publishable key and the `anon` and `authenticated` roles, see [API keys and roles](https://docs.aws.amazon.com/amplify/latest/userguide/backend-keys.html). For the permissions that you need to run the `db` commands, see [Connect to your database](https://docs.aws.amazon.com/amplify/latest/userguide/backend-database-connect.html).

### Give your app access to other AWS resources
- **Use a first-party integration where one exists** – For Amazon Aurora DSQL, Amazon Bedrock, and Amazon S3, connect an integration. With an integration, your app gets the actions that it needs on that resource in the scoped mode, and Amplify sets the environment variables for it. For more information, see [Integrations](https://docs.aws.amazon.com/amplify/latest/userguide/integrations.html).
- **Add permissions for any other AWS service** – Add the permissions to the environment’s role, and set the environment to the full mode. The scoped mode denies permissions that no integration needs.

### Related security topics

For more information about security in Amplify, see the following topics:
- [Security in AWS Amplify](https://docs.aws.amazon.com/amplify/latest/userguide/security.html)
- [Data protection in AWS Amplify](https://docs.aws.amazon.com/amplify/latest/userguide/data-protection.html)
- [Cross-service confused deputy prevention](https://docs.aws.amazon.com/amplify/latest/userguide/cross-service-confused-deputy-prevention.html)
- [Compliance validation for AWS Amplify](https://docs.aws.amazon.com/amplify/latest/userguide/Amplify-compliance.html)
- [Resilience in AWS Amplify](https://docs.aws.amazon.com/amplify/latest/userguide/disaster-recovery-resiliency.html)

### Coming from Amplify Hosting

The environment’s execution role replaces both the Amplify Hosting service role and the SSR compute role. To move an Amplify Hosting compute role, see [Migrate from Amplify Hosting](https://docs.aws.amazon.com/amplify/latest/userguide/migrate-from-amplify-hosting.html).

## Notes

- Source: https://docs.aws.amazon.com/amplify/latest/userguide/add-IAM-roles.html (Markdown twin https://docs.aws.amazon.com/amplify/latest/userguide/add-IAM-roles.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-08)
- Source inconsistency: this page passes `--output json` to `aws amplifygen3` commands; https://docs.aws.amazon.com/amplify/latest/userguide/environment-variables.html (retrieved 2026-12-24) says "Run `amplifygen3` directly, because the outer `aws` command doesn’t pass `--output`."
- Mechanical change: heading levels are shifted under the template sections; list markers `+` are written as `-` followed by one space; callouts are written as GitHub alerts; links are written as absolute URLs of the official pages; in-page links are written as absolute URLs of the source page; the wording is unchanged.

## Related

- [README](./README.md)
- [Connect to your database](../amplify-backend/backend-database-connect.md)
- [Migrate from Amplify Hosting](../getting-started/migrate-from-amplify-hosting.md)
