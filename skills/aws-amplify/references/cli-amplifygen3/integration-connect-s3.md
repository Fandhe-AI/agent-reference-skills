---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/integration/connect/s3.html
---

# s3

## Signature / Usage

### Description

Register an existing S3 bucket as an integration and connect it to an app environment. Identify the bucket with `--id` (its name) or `--arn`; one of them is required. Your app gets BUCKET_NAME and BUCKET_REGION, and its IAM role is allowed to read, write, delete, and list the objects in the bucket.

### Synopsis

```
  s3
--name <value>
[--env <value>]
[--app <value>]
[--config <value>]
[--id <value>]
[--arn <value>]
[--prefix <value>]
[--tags <value>]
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

**Example 1: To connect an S3 bucket to an environment**

The following `integration connect s3` example registers an existing bucket
as an integration and connects it to an app environment. Your app gets
`BUCKET_NAME` and `BUCKET_REGION`, and its IAM role is allowed to read,
write, delete, and list the objects in the bucket.

Identify the bucket with `--id` (its name) or `--arn`; one of them is
required.

```bash
aws amplifygen3 integration connect s3 \
    --name uploads-bucket \
    --id amzn-s3-demo-bucket \
    --app my-app \
    --env preview
```

Output:

```
Created S3 integration 'uploads-bucket'
Connected to preview
```

**Example 2: To rename the variables your app receives**

The following `integration connect s3` example adds a prefix, so the app
receives `UPLOADS_BUCKET_NAME` and `UPLOADS_BUCKET_REGION` instead. Use
this when an app connects to more than one bucket.

```bash
aws amplifygen3 integration connect s3 \
    --name uploads-bucket \
    --arn arn:aws:s3:::amzn-s3-demo-bucket \
    --app my-app \
    --env preview \
    --prefix UPLOADS
```

Output:

```
Created S3 integration 'uploads-bucket'
Connected to preview
```

The app receives the variables the next time the environment is deployed.

Register a bucket by name and connect it to the preview environment:

```
$ aws amplifygen3 integ connect s3 --name assets --id my-existing-bucket
```

Register a bucket by ARN:

```
$ aws amplifygen3 integ connect s3 --name assets --arn arn:aws:s3:::my-existing-bucket
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `--name` | string, required | — | Name of the integration. Shorthand: -n. |
| `--env` | string | — | Environment to connect the integration to. Repeat the flag for several environments, for example -e preview -e production. Defaults to preview. Shorthand: -e. |
| `--app` | string | — | App name. If omitted, the name is read from the config file (amplify.jsonc by default, see `--config`), then package.json in the current directory, then the current directory name. Shorthand: -a. |
| `--config` | string | — | Path to the configuration file to read the app name from when `--app` is not passed. Defaults to amplify.jsonc in the current directory. Shorthand: -c. |
| `--id` | string | — | Name of an existing S3 bucket. The CLI turns it into the ARN arn:aws:s3:::NAME. Pass this or `--arn`. |
| `--arn` | string | — | ARN of an existing S3 bucket, for example arn:aws:s3:::my-bucket. Pass this or `--id`. |
| `--prefix` | string | — | Prefix added to the name of every environment variable the integration passes to your app, so KEY is deployed as PREFIX_KEY. Start with an uppercase letter, then use uppercase letters, digits, and underscores. Two integrations connected to the same environment cannot pass a variable with the same name, so give one of them a prefix. |
| `--tags` | map | — | Tags to add to the integration, for example `--tags team=web,stage=qa`. You can give up to 50 tags. A key is 1 to 128 characters and a value is 0 to 256, using letters (a-z, A-Z), digits, spaces, and \_ . : / = + - @. A key cannot start with aws:. The resource itself is not tagged. Tags cannot be changed after the integration is created.<br>key -> (string)<br>value -> (string)<br>Shorthand Syntax:<br>`KeyName1=string,KeyName2=string`<br>JSON Syntax:<br>`{"string": "string" ...}` |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/integration/connect/s3.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/integration/connect/s3.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- The source page has 2 `Examples` sections; they are merged under one heading in source order.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.

## Related

- [integration-connect-bedrock](./integration-connect-bedrock.md)
- [integration-connect-custom](./integration-connect-custom.md)
- [integration-connect-dsql](./integration-connect-dsql.md)
