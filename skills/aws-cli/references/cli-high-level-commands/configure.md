---
source: https://docs.aws.amazon.com/cli/latest/reference/configure/index.html
---

# configure

## Signature / Usage

### Description

Configure AWS CLI options. If this command is run with no
arguments, you will be prompted for configuration values such as your AWS
Access Key Id and your AWS Secret Access Key.  You can configure a named
profile using the `--profile` argument.  If your config file does not exist
(the default location is `~/.aws/config`), the AWS CLI will create it
for you.  To keep an existing value, hit enter when prompted for the value.
When you are prompted for information, the current value will be displayed in
`[brackets]`.  If the config item has no value, it be displayed as
`[None]`.  Note that the `configure` command only works with values from the
config file.  It does not use any configuration values from environment
variables or the IAM role.

Tip: You can deliver temporary credentials to the AWS CLI using your AWS
Console session by running the command `aws login`. For more information, see
[Login for AWS local development using console credentials](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-sign-in.html).

Note: the values you provide for the AWS Access Key ID and the AWS Secret
Access Key will be written to the shared credentials file
(`~/.aws/credentials`).

#### Configuration Variables

The following configuration variables are supported in the config file:

- **aws_access_key_id** - The AWS access key part of your credentials
- **aws_secret_access_key** - The AWS secret access key part of your credentials
- **aws_session_token** - The session token part of your credentials (session tokens only)
- **metadata_service_timeout** - The number of seconds to wait until the metadata service
  request times out.  This is used if you are using an IAM role to provide
  your credentials.
- **metadata_service_num_attempts** - The number of attempts to try to retrieve
  credentials.  If you know for certain you will be using an IAM role on an
  Amazon EC2 instance, you can set this value to ensure any intermittent
  failures are retried.  By default this value is 1.

For more information on configuration options, see [Configuring the AWS Command Line Interface](https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-getting-started.html) in the *AWS CLI User Guide*.

### Synopsis

```bash
aws configure [--profile profile-name]
```

### Options

*None*

### Examples

To create a new configuration:

```
$ aws configure
Tip: You can deliver temporary credentials to the AWS CLI using
your AWS Console session by running the command 'aws login'.

AWS Access Key ID [None]: accesskey
AWS Secret Access Key [None]: secretkey
Default region name [None]: us-west-2
Default output format [None]:
```

To update just the region name:

```
$ aws configure
AWS Access Key ID [****]:
AWS Secret Access Key [****]:
Default region name [us-west-1]: us-west-2
Default output format [None]:
```

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/configure/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/configure/index.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The command's own options are kept verbatim under `### Options` in Signature / Usage because the source lists them as prose, not as a table.
- The Available Commands list is omitted; the subcommand pages are linked under Related.

## Related

- [cli-high-level-commands](./README.md)
- [configure-add-model](./configure-add-model.md)
- [configure-agent-toolkit](./configure-agent-toolkit.md)
- [configure-export-credentials](./configure-export-credentials.md)
- [configure-get](./configure-get.md)
- [configure-import](./configure-import.md)
- [configure-list-profiles](./configure-list-profiles.md)
- [configure-list](./configure-list.md)
- [configure-mfa-login](./configure-mfa-login.md)
- [configure-set](./configure-set.md)
- [configure-sso-session](./configure-sso-session.md)
- [configure-sso](./configure-sso.md)
