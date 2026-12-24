---
source: https://docs.aws.amazon.com/amplify/latest/userguide/integrations.html
---

# Integrations

## Signature / Usage

Integrations connect your Amplify application to AWS services such as databases and AI models. An integration exposes the resource’s connection details to your app as environment variables. There are no credentials to manage and no role to assume in your application code.

### How integrations work
- **You bring your own resource.** An integration points to an AWS resource that already exists in your account, such as an Aurora DSQL cluster. Amplify doesn’t create, change or delete the resource.
- **Integrations belong to your account.** You create an integration once and connect it to the environments of any app in the same account and Region.
- **Changes take effect on the next deployment.** When you connect or disconnect an integration, the environment variables and permissions change on the next deployment of that environment.
- **Permissions are scoped to the resource.** In the `scoped` mode, each deployment’s session policy limits your app to the actions that each connected first-party integration needs, on that resource. Amplify doesn’t add these actions to the environment’s AWS Identity and Access Management (IAM) role, so a role of your own must allow them. To see the permissions a deployment uses, run `aws amplifygen3 deployment get --id <deployment-id> --output json` and read `SessionPolicy`.
- **You can rename the variables.** Use `--prefix` when you create an integration to add a prefix to each variable name, for example to connect two databases to the same environment.

### Types of integrations
- [First-party integrations](https://docs.aws.amazon.com/amplify/latest/userguide/integrations-first-party.html) – Amplify knows the service. It sets the environment variables for you and grants your app only the permissions that it needs on the resource. Amplify supports Amazon S3, Amazon Aurora DSQL, and Amazon Bedrock.
- [Custom integrations](https://docs.aws.amazon.com/amplify/latest/userguide/integrations-custom.html) – For any other AWS resource or a third-party service. You define the environment variables yourself.

### Manage integrations with the CLI

Text taken from https://docs.aws.amazon.com/amplify/latest/userguide/integrations-amazon-s3.html

> Before you delete an integration, disconnect it from every environment, and then redeploy those environments so that they stop using it.

| Task | Command |
| --- | --- |
| Create an integration and connect it to an environment |  `aws amplifygen3 integration connect <type> --name <name> --env <environment>`  |
| Connect an existing integration to another environment |  `aws amplifygen3 integration connect --name <name> --env <environment>`  |
| Disconnect an integration from an environment |  `aws amplifygen3 integration disconnect --name <name> --env <environment>`  |
| View an integration and its environment variables |  `aws amplifygen3 integration get --name <name>`  |
| List your integrations |  `aws amplifygen3 integration list`  |
| Delete an integration |  `aws amplifygen3 integration delete --name <name>`  |

 `--env` defaults to `preview`. With `connect`, repeat it to connect several environments, for example `--env preview --env production`. `disconnect` takes exactly one `--env`.

To use an integration’s variables in local development, download your environment’s variables to a dotenv file. The file includes the variables that integrations provide.

Adapted (not in the official docs): the file is written to a folder outside your repository that only you can read, because it can contain sensitive values.

```bash
mkdir -p -m 700 "$HOME/amplify-env"
aws amplifygen3 var download "$HOME/amplify-env/.env.local" --env preview
```

## Notes

- Source: https://docs.aws.amazon.com/amplify/latest/userguide/integrations.html (Markdown twin https://docs.aws.amazon.com/amplify/latest/userguide/integrations.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-08)
- Adapted (not in the official docs): the variables are downloaded to `$HOME/amplify-env/.env.local`, a folder outside your repository, instead of the current directory. https://docs.aws.amazon.com/amplify/latest/userguide/environment-variables.html (retrieved 2026-12-24) says "Don’t commit `.env` files to version control."
- Text taken from https://docs.aws.amazon.com/amplify/latest/userguide/integrations-amazon-s3.html (retrieved 2026-12-24): the sentence about disconnecting before you delete an integration is added before the command table.
- Source inconsistency: this page passes `--output json` to `aws amplifygen3` commands; https://docs.aws.amazon.com/amplify/latest/userguide/environment-variables.html (retrieved 2026-12-24) says "Run `amplifygen3` directly, because the outer `aws` command doesn’t pass `--output`."
- Mechanical change: heading levels are shifted under the template sections; list markers `+` are written as `-` followed by one space; links, including in-page links, are written as absolute URLs of the official pages; the wording is unchanged.

## Related

- [README](./README.md)
- [First-party integrations](./integrations-first-party.md)
