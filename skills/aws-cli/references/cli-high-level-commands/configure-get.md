---
source: https://docs.aws.amazon.com/cli/latest/reference/configure/get.html
---


# get

## Signature / Usage

### Description

Get a configuration value from the config file.

The `aws configure get` command can be used to print a configuration value in
the AWS config file.  The `get` command supports two types of configuration
values, *unqualified* and *qualified* config values.

Note that `aws configure get` only looks at values in the AWS configuration
file.  It does **not** resolve configuration variables specified anywhere else,
including environment variables, command line arguments, etc.

#### Unqualified Names

Every value in the AWS configuration file must be placed in a section (denoted
by `[section-name]` in the config file).  To retrieve a value from the
config file, the section name and the config name must be known.

An unqualified configuration name refers to a name that is not scoped to a
specific section in the configuration file.  Sections are specified by
separating parts with the `"."` character (`section.config-name`).  An
unqualified name will be scoped to the current profile.  For example,
`aws configure get aws_access_key_id` will retrieve the `aws_access_key_id`
from the current profile,  or the `default` profile if no profile is
specified.  You can still provide a `--profile` argument to the `aws
configure get` command.  For example, `aws configure get region --profile
testing` will print the region value for the `testing` profile.

#### Qualified Names

A qualified name is a name that has at least one `"."` character in the name.
This name provides a way to specify the config section from which to retrieve
the config variable.  When a qualified name is provided to `aws configure
get`, the currently specified profile is ignored.  Section names that have
the format `[profile profile-name]` can be specified by using the
`profile.profile-name.config-name` syntax, and the default profile can be
specified using the `default.config-name` syntax.

### Synopsis

```bash
aws configure get varname [--profile profile-name]
```

### Examples

**To get configuration values**

The following `get` examples read values from this config file:

```
[default]
aws_access_key_id=default_access_key
aws_secret_access_key=default_secret_key

[profile testing]
aws_access_key_id=testing_access_key
aws_secret_access_key=testing_secret_key
region=us-west-2

[profile my-dev-profile]
services = my-services
sso_session = my-sso
sso_account_id = 123456789012
sso_role_name = readOnly
region = us-west-2
output = json

[sso-session my-sso]
sso_region = us-west-2
sso_start_url = https://my-sso-portal.awsapps.com/start
sso_registration_scopes = sso:account:access

[services my-services]
ec2 =
    endpoint_url = http://localhost:4567/
```

Adapted (not in the official docs): the `--sso-session` name is `my-sso` to match the `[sso-session my-sso]` section, and the `ec2.endpoint_url` output keeps the trailing `/` of the configured value.

The following commands would have the corresponding output:

```
$ aws configure get aws_access_key_id
default_access_key

$ aws configure get default.aws_access_key_id
default_access_key

$ aws configure get aws_access_key_id --profile testing
testing_access_key

$ aws configure get profile.testing.aws_access_key_id
testing_access_key

$ aws configure get profile.does-not-exist
$
$ echo $?
1

$ aws configure get --profile my-dev-profile sso_account_id
123456789012

$ aws configure get --sso-session my-sso sso_region
us-west-2

$ aws configure get --services my-services ec2.endpoint_url
http://localhost:4567/
```

For more information, see [Configuration and credential file settings in the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-files.html) in the *AWS CLI User Guide*.

## Options / Props

| Option | Type | Required | Description |
| --- | --- | --- | --- |
| `varname` | string | yes | The name of the config value to retrieve. |
| `--sso-session` | string | no | The name of the sub-section from which to retrieve a value. |
| `--services` | string | no | The name of the sub-section from which to retrieve a value. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/configure/get.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/configure/get.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- Adapted from the official docs: the `--sso-session` example uses `my-sso` (the defined section name) and the `ec2.endpoint_url` output includes the trailing `/`.
- The command's own options are listed in the Options / Props table; the source lists them as prose, not as a table.

## Related

- [cli-high-level-commands](./README.md)
- [configure-add-model](./configure-add-model.md)
- [configure-agent-toolkit](./configure-agent-toolkit.md)
- [configure-export-credentials](./configure-export-credentials.md)
- [configure-import](./configure-import.md)
- [configure-list](./configure-list.md)
- [configure-list-profiles](./configure-list-profiles.md)
- [configure-mfa-login](./configure-mfa-login.md)
- [configure-set](./configure-set.md)
- [configure-sso](./configure-sso.md)
- [configure-sso-session](./configure-sso-session.md)
