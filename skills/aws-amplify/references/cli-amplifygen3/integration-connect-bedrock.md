---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/integration/connect/bedrock.html
---

# bedrock

## Signature / Usage

### Description

Register Amazon Bedrock as an integration and connect it to an app environment. Pass `--arn` to allow a single foundation model or system-defined inference profile; use a profile for models that are only offered through one, such as recent Anthropic Claude models. Omit it to allow all foundation models and inference profiles, in any Region.

Your app gets BEDROCK_REGION, plus BEDROCK_MODEL_ID (the model or profile id) when `--arn` is passed. BEDROCK_REGION is the Region in the ARN, or without `--arn`, the Region given with `--region`.

Bedrock turns on most models the first time they are called. Two things can still block that first call. First, a model sold through AWS Marketplace, such as an Anthropic model, needs the aws-marketplace:Subscribe permission, which the app does not have. Second, an Anthropic model older than Claude Opus 4.7 also needs Bedrock’s one-time use-case form. So call each new model once yourself, for example in the Bedrock console playground, before the app does. The CLI does not request model access for you. For Bedrock’s current rules, see https://docs.aws.amazon.com/bedrock/latest/userguide/model-access.html.

### Synopsis

```
  bedrock
--name <value>
[--env <value>]
[--app <value>]
[--config <value>]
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

**Example 1: To give an app access to all Bedrock foundation models**

The following `integration connect bedrock` example registers Amazon Bedrock
as an integration with no model restriction, which allows all foundation models
and inference profiles in any Region. Use this when your app calls several
models. To allow a single model that is only offered through an inference
profile, such as a recent Anthropic Claude model, pass the profile ARN with
`--arn`.

Your app gets `BEDROCK_REGION`.

```bash
aws amplifygen3 integration connect bedrock \
    --name claude \
    --app my-app \
    --env preview
```

Output:

```
Created Bedrock integration 'claude'
Connected to preview
```

**Example 2: To allow a single foundation model**

The following `integration connect bedrock` example restricts the
integration to one model. Your app also gets `BEDROCK_MODEL_ID`.

```bash
aws amplifygen3 integration connect bedrock \
    --name claude \
    --arn arn:aws:bedrock:us-west-2::foundation-model/anthropic.claude-3-sonnet-20240229-v1:0 \
    --app my-app \
    --env preview
```

Output:

```
Created Bedrock integration 'claude'
Connected to preview
```

Connect a single foundation model this account already has access to:

```
$ aws amplifygen3 integ connect bedrock --name chat-model \
    --arn arn:aws:bedrock:us-east-1::foundation-model/amazon.nova-pro-v1:0
```

Connect a system-defined (cross-Region) inference profile:

```
$ aws amplifygen3 integ connect bedrock --name claude \
    --arn arn:aws:bedrock:us-east-1:123456789012:inference-profile/us.anthropic.claude-haiku-4-5-20251001-v1:0
```

Connect all foundation models and inference profiles:

```
$ aws amplifygen3 integ connect bedrock --name models
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `--name` | string, required | — | Name of the integration. Shorthand: -n. |
| `--env` | string | — | Environment to connect the integration to. Repeat the flag for several environments, for example -e preview -e production. Defaults to preview. Shorthand: -e. |
| `--app` | string | — | App name. If omitted, the name is read from the config file (amplify.jsonc by default, see `--config`), then package.json in the current directory, then the current directory name. Shorthand: -a. |
| `--config` | string | — | Path to the configuration file to read the app name from when `--app` is not passed. Defaults to amplify.jsonc in the current directory. Shorthand: -c. |
| `--arn` | string | — | ARN of a foundation model, as arn:aws:bedrock:REGION::foundation-model/MODEL_ID, or of a system-defined inference profile, as arn:aws:bedrock:REGION:ACCOUNT:inference-profile/PROFILE_ID. A foundation model must be available in that Region and support on-demand invocation; for a model offered only through an inference profile, pass the profile ARN. Application inference profiles are not accepted. Omit this flag to allow all foundation models and inference profiles, in any Region. |
| `--prefix` | string | — | Prefix added to the name of every environment variable the integration passes to your app, so KEY is deployed as PREFIX_KEY. Start with an uppercase letter, then use uppercase letters, digits, and underscores. Two integrations connected to the same environment cannot pass a variable with the same name, so give one of them a prefix. |
| `--tags` | map | — | Tags to add to the integration, for example `--tags team=web,stage=qa`. You can give up to 50 tags. A key is 1 to 128 characters and a value is 0 to 256, using letters (a-z, A-Z), digits, spaces, and \_ . : / = + - @. A key cannot start with aws:. The resource itself is not tagged. Tags cannot be changed after the integration is created.<br>key -> (string)<br>value -> (string)<br>Shorthand Syntax:<br>`KeyName1=string,KeyName2=string`<br>JSON Syntax:<br>`{"string": "string" ...}` |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/integration/connect/bedrock.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/integration/connect/bedrock.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- The source page has 2 `Examples` sections; they are merged under one heading in source order.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.

## Related

- [integration-connect-custom](./integration-connect-custom.md)
- [integration-connect-dsql](./integration-connect-dsql.md)
- [integration-connect-s3](./integration-connect-s3.md)
