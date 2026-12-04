---
source: https://docs.aws.amazon.com/cli/latest/reference/configure/list.html
---


# list

## Signature / Usage

### Description

Lists the profile, access key, secret key, and region configuration information used for the specified profile. For each configuration item, it shows the value, where the configuration value was retrieved, and the configuration variable name.

For example, if you provide the AWS region in an environment variable, this command shows you the name of the region you’ve configured, that this value came from an environment variable, and the name of the environment variable.

For temporary credential methods such as roles and IAM Identity Center, this command displays the temporarily cached access key and secret access key is displayed.

### Synopsis

```bash
aws configure list [--profile profile-name]
```

### Options

*None*

### Examples

To show your current configuration values:

```
$ aws configure list
NAME       : VALUE                    : TYPE             : LOCATION
profile    : <not set>                : None             : None
access_key : ****************ABCD     : config_file      : ~/.aws/config
secret_key : ****************ABCD     : config_file      : ~/.aws/config
region     : us-west-2                : env              : AWS_DEFAULT_REGION
```

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/configure/list.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/configure/list.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options are kept verbatim under `### Options` in Signature / Usage because the source lists them as prose, not as a table.

## Related

- [cli-high-level-commands](./README.md)
- [configure-add-model](./configure-add-model.md)
- [configure-agent-toolkit](./configure-agent-toolkit.md)
- [configure-export-credentials](./configure-export-credentials.md)
- [configure-get](./configure-get.md)
- [configure-import](./configure-import.md)
- [configure-list-profiles](./configure-list-profiles.md)
- [configure-mfa-login](./configure-mfa-login.md)
- [configure-set](./configure-set.md)
- [configure-sso](./configure-sso.md)
- [configure-sso-session](./configure-sso-session.md)
