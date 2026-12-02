---
source: https://docs.aws.amazon.com/cli/latest/reference/iam/wait/index.html
---

# aws iam wait

## Signature / Usage

Wait until a particular condition is satisfied. Each subcommand polls an API until the listed requirement is met.

### instance-profile-exists

Wait until 200 response is received when polling with `get-instance-profile`. It will poll every 1 seconds until a successful state has been reached. This will exit with a return code of 255 after 40 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/iam-2010-05-08/GetInstanceProfile)

#### Synopsis

```
  instance-profile-exists
--instance-profile-name <value>
[--cli-input-json | --cli-input-yaml]
[--generate-cli-skeleton <value>]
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

#### Examples

**To pause running until the specified instance profile exists**

The following `wait instance-profile-exists` example pauses and continues only after it can confirm that the specified instance profile exists.

```bash
aws iam wait instance-profile-exists \
    --instance-profile-name WebServer
```

This command produces no output.

For more information, see [Use instance profiles](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_switch-role-ec2_instance-profiles.html) in the *AWS IAM User Guide*.

#### Output

None

### policy-exists

Wait until 200 response is received when polling with `get-policy`. It will poll every 1 seconds until a successful state has been reached. This will exit with a return code of 255 after 20 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/iam-2010-05-08/GetPolicy)

#### Synopsis

```
  policy-exists
--policy-arn <value>
[--cli-input-json | --cli-input-yaml]
[--generate-cli-skeleton <value>]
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

#### Examples

**To pause running until the specified role exists**

The following `wait policy-exists` example pauses and continues only after it can confirm that the specified policy exists.

```bash
aws iam wait policy-exists \
    --policy-arn arn:aws:iam::123456789012:policy/MyPolicy
```

This command produces no output.

For more information, see [Managed policies and inline policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_managed-vs-inline.html) in the *AWS IAM User Guide*.

#### Output

None

### role-exists

Wait until 200 response is received when polling with `get-role`. It will poll every 1 seconds until a successful state has been reached. This will exit with a return code of 255 after 20 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/iam-2010-05-08/GetRole)

#### Synopsis

```
  role-exists
--role-name <value>
[--cli-input-json | --cli-input-yaml]
[--generate-cli-skeleton <value>]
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

#### Examples

**To pause running until the specified role exists**

The following `wait role-exists` example pauses and continues only after it can confirm that the specified role exists.

```bash
aws iam wait role-exists \
    --role-name MyRole
```

This command produces no output.

For more information, see [IAM role creation](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_create.html) in the *AWS IAM User Guide*.

#### Output

None

### user-exists

Wait until 200 response is received when polling with `get-user`. It will poll every 1 seconds until a successful state has been reached. This will exit with a return code of 255 after 20 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/iam-2010-05-08/GetUser)

#### Synopsis

```
  user-exists
[--user-name <value>]
[--cli-input-json | --cli-input-yaml]
[--generate-cli-skeleton <value>]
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

#### Examples

**To pause running until the specified user exists**

The following `wait user-exists` example pauses and continues only after it can confirm that the specified user exists.

```bash
aws iam wait user-exists \
    --user-name marcia
```

This command produces no output.

For more information, see [Create an IAM user in your AWS account](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_users_create.html) in the *AWS IAM User Guide*.

#### Output

None

## Options / Props

### instance-profile-exists

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--instance-profile-name` | string | yes | The name of the instance profile to get information about.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex) ) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@-<br>Constraints:<br>- min: `1`<br>- max: `128`<br>- pattern: `[\w+=,.@-]+` |

### policy-exists

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--policy-arn` | string | yes | The Amazon Resource Name (ARN) of the managed policy that you want information about.<br>For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the *Amazon Web Services General Reference* .<br>Constraints:<br>- min: `20`<br>- max: `2048` |

### role-exists

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--role-name` | string | yes | The name of the IAM role to get information about.<br>This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex) ) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@-<br>Constraints:<br>- min: `1`<br>- max: `64`<br>- pattern: `[\w+=,.@-]+` |

### user-exists

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--user-name` | string | no | The name of the user to get information about.<br>This parameter is optional. If it is not included, it defaults to the user making the request. This parameter allows (through its [regex pattern](http://wikipedia.org/wiki/regex) ) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters: \_+=,.@-<br>Constraints:<br>- min: `1`<br>- max: `128`<br>- pattern: `[\w+=,.@-]+` |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/iam/wait/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/iam/wait/index.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/iam/wait/instance-profile-exists.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/iam/wait/instance-profile-exists.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/iam/wait/policy-exists.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/iam/wait/policy-exists.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/iam/wait/role-exists.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/iam/wait/role-exists.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/iam/wait/user-exists.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/iam/wait/user-exists.md; retrieved 2026-12-02)
- Generated from the AWS CLI v2 command reference pages above: descriptions, synopses, options, examples and output are copied verbatim. The Global Options section, the shared `--cli-input-json` / `--cli-input-yaml` and `--generate-cli-skeleton` options and the shared note at the top of each Examples section are omitted because they are the same on every command page.
- Cross-checked against the waiter definitions of botocore 1.44.15 (`botocore/data/iam/2010-05-08/waiters-2.json`): waiter names, polling interval, maximum attempts and polled operation.

## Related

- [cli-waiters](./README.md)
