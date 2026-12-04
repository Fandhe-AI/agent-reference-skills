---
source: https://docs.aws.amazon.com/cli/latest/reference/signup/index.html
---

# signup

## Signature / Usage

### Description

Create an AWS account and sign in to it. The `signup` command opens AWS account creation in your browser. When you finish, the CLI acquires temporary credentials and a refresh token that correspond to the console session for your new account, and sets the profile’s region to the account’s home region. The CLI refreshes the temporary credentials automatically as long as the refresh token is valid.

You can override the directory where the CLI will store the temporary credentials with the `AWS_LOGIN_CACHE_DIRECTORY` environment variable.

### Synopsis

```
  signup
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

**Example 1: To create an AWS account and sign in to it**

The following `signup` example opens AWS account creation in your browser. When you finish creating the account, the CLI receives credentials for it and sets the profile’s region to the account’s home region.

```bash
aws signup
```

Output:

```
Attempting to open your default browser.
If the browser does not open, open the following URL:

https://us-east-1.signin.aws.amazon.com/...

Set region to us-east-2, the home region for this account.

Updated profile default to use arn:aws:sts::123456789012:assumed-role/my-role/my-session-name credentials.
```

For more information, see [Login for AWS local development using console credentials](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-sign-in.html) in the *AWS CLI User Guide*.

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/signup/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/signup/index.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section is omitted because it is the same on every command page.
- The command's own options are kept verbatim under `### Options` in Signature / Usage because the source lists them as prose, not as a table.

## Related

- [cli-high-level-commands](./README.md)
- [login](./login.md)
