---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/integration/connect/custom.html
---

# custom

## Signature / Usage

### Description

Register an integration that holds the environment variables your app needs to use a resource, such as a queue URL or the URL and key of a third-party service, and connect it to an app environment. Pass `--arn` to record the AWS resource the variables refer to, or omit it for an integration with no AWS resource.

A custom integration gives your app no AWS permissions, and it can be connected only to environments whose role permissions mode is ‘full’. Set the mode with `aws amplifygen3 env edit --role-permissions-mode full`. In ‘full’ mode the app can use every permission of the environment’s IAM role; the role Amplify creates for an environment has the AWS managed PowerUserAccess policy. To limit what the app can do, give the environment your own role with `aws amplifygen3 env edit --role-arn`.

### Synopsis

```
  custom
--name <value>
[--env <value>]
[--app <value>]
[--config <value>]
[--arn <value>]
[--prefix <value>]
[--tags <value>]
[--integ-env-var <value>]
[--integ-secret-env-var <value>]
[--integ-secret-env-file <value>]
[--debug]
[--endpoint-url <value>]
[--no-verify-ssl]
[--no-paginate]
[--output <value>]
[--query <value>]
[--profile <value>]
[--region <value>]
[--version <value>]
[--color <value>]
[--no-sign-request]
[--ca-bundle <value>]
[--cli-read-timeout <value>]
[--cli-connect-timeout <value>]
[--cli-binary-format <value>]
[--no-cli-pager]
[--cli-auto-prompt]
[--no-cli-auto-prompt]
[--cli-error-format <value>]
[--help]
```

### Examples

**Example 1: To pass your own variables to an app**

The following `integration connect custom` example creates an integration
that holds the environment variables your app needs to reach something the
other integration types do not cover, such as a queue URL or a third-party
service.

A custom integration grants your app no AWS permissions.

```bash
aws amplifygen3 integration connect custom \
    --name payments-api \
    --integ-env-var PAYMENTS_URL=https://payments.example.com \
    --app my-app \
    --env preview
```

Output:

```
Created Custom integration 'payments-api'
Connected to preview
```

**Example 2: To pass a secret variable**

The following `integration connect custom` example stores a value as a
secret, so later reads mask it.

Adapted (not in the official docs): `--integ-secret-env-file` is added, because the value of the secret variable is read from that file. Before you run the command, put a `PAYMENTS_API_KEY=VALUE` line with your value in `secrets.env`, and keep the file out of version control.

```bash
aws amplifygen3 integration connect custom \
    --name payments-api \
    --integ-env-var PAYMENTS_URL=https://payments.example.com \
    --integ-secret-env-var PAYMENTS_API_KEY \
    --integ-secret-env-file secrets.env \
    --app my-app \
    --env preview
```

Output:

```
Created Custom integration 'payments-api'
Connected to preview
```

**Example 3: To record the AWS resource the variables refer to**

The following `integration connect custom` example passes `--arn` to
record which AWS resource the variables describe. Omit it for an integration
with no AWS resource.

```bash
aws amplifygen3 integration connect custom \
    --name order-queue \
    --arn arn:aws:sqs:us-west-2:123456789012:orders \
    --integ-env-var QUEUE_URL=https://sqs.us-west-2.amazonaws.com/123456789012/orders \
    --app my-app \
    --env preview
```

Output:

```
Created Custom integration 'order-queue'
Connected to preview
```

Connect an SQS queue with a plaintext variable and a secret whose value comes from a dotenv file:

```
$ aws amplifygen3 integ connect custom --name orders-queue \
    --arn arn:aws:sqs:us-east-1:123456789012:orders \
    --integ-env-var QUEUE_URL=https://sqs.us-east-1.amazonaws.com/123456789012/orders \
    --integ-secret-env-var API_KEY \
    --integ-secret-env-file secrets.env
```

Create an env-var-only integration (no AWS resource) for a third-party endpoint:

```
$ aws amplifygen3 integ connect custom --name payments-api \
    --integ-env-var PAYMENTS_URL=https://api.example.com \
    --integ-secret-env-var PAYMENTS_TOKEN \
    --integ-secret-env-file secrets.env
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `--name` | string, required | — | Name of the integration. Shorthand: -n. |
| `--env` | string | — | Environment to connect the integration to. Repeat the flag for several environments, for example -e preview -e production. Defaults to preview. Shorthand: -e. |
| `--app` | string | — | App name. If omitted, the name is read from the config file (amplify.jsonc by default, see `--config`), then package.json in the current directory, then the current directory name. Shorthand: -a. |
| `--config` | string | — | Path to the configuration file to read the app name from when `--app` is not passed. Defaults to amplify.jsonc in the current directory. Shorthand: -c. |
| `--arn` | string | — | ARN of the AWS resource the environment variables refer to. It is stored for reference only and does not give your app access to the resource. |
| `--prefix` | string | — | Prefix added to the name of every environment variable the integration passes to your app, so KEY is deployed as PREFIX_KEY. Start with an uppercase letter, then use uppercase letters, digits, and underscores. Two integrations connected to the same environment cannot pass a variable with the same name, so give one of them a prefix. |
| `--tags` | map | — | Tags to add to the integration, for example `--tags team=web,stage=qa`. You can give up to 50 tags. A key is 1 to 128 characters and a value is 0 to 256, using letters (a-z, A-Z), digits, spaces, and \_ . : / = + - @. A key cannot start with aws:. The resource itself is not tagged. Tags cannot be changed after the integration is created.<br>key -> (string)<br>value -> (string)<br>Shorthand Syntax:<br>`KeyName1=string,KeyName2=string`<br>JSON Syntax:<br>`{"string": "string" ...}` |
| `--integ-env-var` | string | — | Plaintext environment variable to pass to your app, as KEY=VALUE. VALUE cannot be empty. Repeat the flag for more. |
| `--integ-secret-env-var` | string | — | Name of a secret environment variable to pass to your app. Repeat the flag for more. The value is read from the file given with `--integ-secret-env-file`, so it never appears in your shell history, and it is never displayed after it is stored. |
| `--integ-secret-env-file` | string | — | Path to a dotenv file, one KEY=VALUE per line (the same format as `aws amplifygen3 var upload`). Only the keys named with `--integ-secret-env-var` are read; other keys are ignored, so you can pass your app’s .env file. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/integration/connect/custom.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/integration/connect/custom.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- The source page has 2 `Examples` sections; they are merged under one heading in source order.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.
- Example 2 is adapted: the official command passes `--integ-secret-env-var` without `--integ-secret-env-file`, although the option description says the value is read from that file. The adapted command was not run.

## Related

- [integration-connect-bedrock](./integration-connect-bedrock.md)
- [integration-connect-dsql](./integration-connect-dsql.md)
- [integration-connect-s3](./integration-connect-s3.md)
