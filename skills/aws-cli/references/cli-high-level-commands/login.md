---
source: https://docs.aws.amazon.com/cli/latest/reference/login/index.html
---

# login

## Signature / Usage

### Description

Login for local development using AWS Management Console credentials. Each time the `login` command is called, the CLI will acquire temporary credentials and a refresh token that correspond to your selected console session. The CLI will refresh the temporary credentials automatically as long as the refresh token is valid.

You can override the directory where the CLI will store the temporary credentials with the `AWS_LOGIN_CACHE_DIRECTORY` environment variable.

### Synopsis

```
  login
[--remote]
[--redirect-port <value>]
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

### Options

`--remote` (boolean)
Disables the local callback server and redirect-based auth flow. Instead displays the URL and prompts you to paste the authorization code that is displayed after logging in. This is intended when running the CLI on remote hosts via SSH where a local browser is not available.

`--redirect-port` (integer)
The localhost port to use for the Authorization Code callback server. When omitted, a random available port is selected. This option is ignored when the login flow does not use a callback server.

### Examples

**Example 1: To login with default parameters**

The following `login` example authenticates the CLI using your AWS Console session. A browser window opens automatically to complete the sign-in.

```bash
aws login
```

Output:

```
Attempting to open your default browser.
If the browser does not open, open the following URL:

https://signin.aws.amazon.com/...

Updated profile default to use arn:aws:sts::123456789012:assumed-role/my-role/my-session-name credentials.
```

For more information, see [Login for AWS local development using console credentials](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-sign-in.html) in the *AWS CLI User Guide*.

**Example 2: To login from a remote host**

The following `login` example uses the `--remote` option to authenticate from a host where a browser is not available, such as over SSH. You visit the provided URL on another device and paste the authorization code back into the CLI.

```bash
aws login \
    --remote
```

Output:

```
Browser will not be automatically opened.
Please visit the following URL:

https://signin.aws.amazon.com/...

Enter the authorization code displayed in your browser: XXXX

Updated profile default to use arn:aws:sts::123456789012:assumed-role/my-role/my-session-name credentials.
```

For more information, see [Login for AWS local development using console credentials](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-sign-in.html) in the *AWS CLI User Guide*.

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/login/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/login/index.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section is omitted because it is the same on every command page.
- The command's own options are kept verbatim under `### Options` in Signature / Usage because the source lists them as prose, not as a table.

## Related

- [cli-high-level-commands](./README.md)
- [logout](./logout.md)
