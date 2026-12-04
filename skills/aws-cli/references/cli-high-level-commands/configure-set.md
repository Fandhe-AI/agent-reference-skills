---
source: https://docs.aws.amazon.com/cli/latest/reference/configure/set.html
---


# set

## Signature / Usage

### Description

Set a configuration value from the config file.

The `aws configure set` command can be used to set a single configuration
value in the AWS config file.  The `set` command supports both the
*qualified* and *unqualified* config values documented in the `get` command
(see `aws configure get help` for more information).

To set a single value, provide the configuration name followed by the
configuration value.

If the config file does not exist, one will automatically be created.  If the
configuration value already exists in the config file, it will updated with the
new configuration value.

Setting a value for the `aws_access_key_id`, `aws_secret_access_key`, or
the `aws_session_token` will result in the value being written to the
shared credentials file (`~/.aws/credentials`).  All other values will
be written to the config file (default location is `~/.aws/config`).

### Synopsis

```bash
aws configure set varname value [--profile profile-name]
```

### Examples

**To set configuration values**

The following `set` example sets configuration values. Given an empty config file, run the following commands.

```bash
aws configure set aws_access_key_id default_access_key
aws configure set aws_secret_access_key default_secret_key
aws configure set default.region us-west-2
aws configure set default.ca_bundle /path/to/ca-bundle.pem
aws configure set region us-west-1 \
    --profile testing
aws configure set profile.testing2.region eu-west-1
```

This command produces no output.

These commands produce the following config file:

```
[default]
region = us-west-2
ca_bundle = /path/to/ca-bundle.pem

[profile testing]
region = us-west-1

[profile testing2]
region = eu-west-1
```

and the following `~/.aws/credentials` file:

```
[default]
aws_access_key_id = default_access_key
aws_secret_access_key = default_secret_key
```

To perform bulk profiles update `list-profiles` command can be piped with `set` command.
To update the region for all profiles, use the following command.

```bash
aws configure list-profiles | xargs -I {} aws configure set region us-west-2 --profile {}
```

will produce the following updated config file:

```
[default]
region = us-west-2
ca_bundle = /path/to/ca-bundle.pem

[profile testing]
region = us-west-2

[profile testing2]
region = us-west-2
```

To update the profiles that match the pattern “testing\*”, use the following command.

Adapted (not in the official docs): `grep 'testing*'` is not anchored and also matches `testin` and `production-testing`; `grep '^testing'` matches the stated prefix pattern.

```bash
aws configure list-profiles | grep '^testing' | xargs -I {} aws configure set cli_pager '' --profile {}
```

will produce the following updated config file:

```
[default]
region = us-west-2
ca_bundle = /path/to/ca-bundle.pem

[profile testing]
region = us-west-2
cli_pager =

[profile testing2]
region = us-west-2
cli_pager =
```

To set a parameter in a sub-section, use one of the available sub-section parameters (`--services` or `--sso-session`).

For example, to set the `sso_start_url` in the `my-sso-session` SSO session sub-section, use the following command.

```bash
aws configure set sso_start_url https://my-sso-portal.awsapps.com/start \
    --sso-session my-sso-session
```

To set a nested property, use dotted notation for the parameter name along with a sub-section parameter.
For example, to set a service-specific endpoint URL for EC2 in a services sub-section called `my-services`, use the following command.

```bash
aws configure set ec2.endpoint_url http://localhost:4567 \
    --services my-services
```

For more information, see [Configuration and credential file settings in the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-files.html) in the *AWS CLI User Guide*.

## Options / Props

| Option | Type | Required | Description |
| --- | --- | --- | --- |
| `varname` | string | yes | The name of the config value to set. |
| `value` | string | yes | See below. |
| `--sso-session` \| `--services` | string | no | The name of the sub-section to configure. |

### `value`

The value to set.

### `--sso-session` / `--services`

The name of the sub-section to configure.

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/configure/set.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/configure/set.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- Corrected from the official docs: the profile-pattern example uses `grep '^testing'` (anchored prefix match) instead of `grep 'testing*'`.
- The command's own options are listed in the Options / Props table; the source lists them as prose, not as a table.
- The example keys are the AWS placeholder values from the source (`EXAMPLE`).

## Related

- [cli-high-level-commands](./README.md)
- [configure-add-model](./configure-add-model.md)
- [configure-agent-toolkit](./configure-agent-toolkit.md)
- [configure-export-credentials](./configure-export-credentials.md)
- [configure-get](./configure-get.md)
- [configure-import](./configure-import.md)
- [configure-list](./configure-list.md)
- [configure-list-profiles](./configure-list-profiles.md)
- [configure-mfa-login](./configure-mfa-login.md)
- [configure-sso](./configure-sso.md)
- [configure-sso-session](./configure-sso-session.md)
