---
source: https://docs.aws.amazon.com/cli/latest/reference/sso/login.html
---

# login

## Signature / Usage

### Description

Retrieves and caches an AWS IAM Identity Center access token to exchange for AWS credentials. To login, the requested profile must have first been setup using `aws configure sso`. Each time the `login` command is called, a new SSO access token will be retrieved. Please note that only one login session can be active for a given SSO Session and creating multiple profiles does not allow for multiple users to be authenticated against the same SSO Session.

### Synopsis

```
  login
[--no-browser]
[--use-device-code]
[--redirect-port <value>]
[--sso-session <value>]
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

`--no-browser` (boolean)
Disables automatically opening the verification URL in the default browser.

`--use-device-code` (boolean)
Uses the Device Code authorization grant and login flow instead of the Authorization Code flow.

`--redirect-port` (integer)
The localhost port to use for the Authorization Code callback server. When omitted, a random available port is selected. This option is ignored when the login flow does not use a callback server.

`--sso-session` (string)
An explicit SSO session to use to login. By default, this command will login using the SSO session configured as part of the requested profile and generally does not require this argument to be set.

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/sso/login.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/sso/login.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section is omitted because it is the same on every command page.
- The command's own options are kept verbatim under `### Options` in Signature / Usage because the source lists them as prose, not as a table.
- Scope: this page covers AWS IAM Identity Center (successor to AWS Single Sign-On) for the AWS CLI; it is unrelated to GitHub OIDC (see `github-docs`) and to the SSO / identity features of `anthropic-admin-platform` and `openai-platform-ops`.

## Related

- [cli-service-customizations](./README.md)
- [signin-create-oauth2-token-with-token-exchange](./signin-create-oauth2-token-with-token-exchange.md)
