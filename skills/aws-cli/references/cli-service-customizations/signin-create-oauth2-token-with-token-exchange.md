---
source: https://docs.aws.amazon.com/cli/latest/reference/signin/create-oauth2-token-with-token-exchange.html
---

# create-oauth2-token-with-token-exchange

## Signature / Usage

### Description

Exchanges a supported token for an OAuth 2.0 access token scoped to a resource, which you can use to access AWS services from applications.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/signin-2023-01-01/CreateOAuth2TokenWithTokenExchange)

### Synopsis

```
  create-oauth2-token-with-token-exchange
--grant-type <value>
[--subject-token <value>]
[--subject-token-type <value>]
[--assertion <value>]
[--client-id <value>]
[--resource <value>]
[--scope <value>]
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

### Options

`--grant-type` (string) [required]

> The OAuth 2.0 grant type. Currently supports “urn:ietf:params:oauth:grant-type:token-exchange” and “urn:ietf:params:oauth:grant-type:jwt-bearer”.

> Constraints:

> - pattern: `urn:ietf:params:oauth:grant-type:(token-exchange|jwt-bearer)`

`--subject-token` (string)

> The subject token that represents the identity of the party on whose behalf the request is made. Required when “grant_type=urn:ietf:params:oauth:grant-type:token-exchange”.

> Constraints:

> - min: `4`
> - max: `20000`

`--subject-token-type` (string)

> The token type of the subject token. Currently only supports “urn:ietf:params:oauth:token-type:jwt”. Required when “grant_type=urn:ietf:params:oauth:grant-type:token-exchange”.

> Constraints:

> - pattern: `urn:ietf:params:oauth:token-type:.+`

`--assertion` (string)

> The JWT authorization grant, as defined in RFC 7523. Required when “grant_type=urn:ietf:params:oauth:grant-type:jwt-bearer”.

> Constraints:

> - min: `4`
> - max: `20000`

`--client-id` (string)

> The OAuth 2.0 client identifier. If provided with “grant_type=urn:ietf:params:oauth:grant-type:jwt-bearer”, must match the assertion’s “client_id” claim.

> Constraints:

> - min: `1`
> - max: `212`

`--resource` (string)

> The OAuth resource for which the access token is requested:

> - “grant_type=urn:ietf:params:oauth:grant-type:token-exchange”: Required. Must be a service principal. Example: “glue.amazonaws.com”.
> - “grant_type=urn:ietf:params:oauth:grant-type:jwt-bearer”: Required when the assertion has no “resource” claim, otherwise must match it. Must be a URI. Example: “https://aws-mcp.us-east-1.api.aws/mcp”.

> Constraints:

> - min: `1`
> - max: `2048`

`--scope` (string)

> The IAM managed policy Amazon Resource Names (ARNs) to apply as session policies that further scope down the permissions of the issued access token, provided as a space-delimited list. Example: “arn:aws:iam::444455556666:policy/MyPolicy”.

> If provided with “grant_type=urn:ietf:params:oauth:grant-type:jwt-bearer”, must match the assertion’s “scope” claim.

> Constraints:

> - min: `1`
> - max: `4096`

### Output

accessToken -> (string)

> The access token containing principal identity, resource scope, and session metadata.

> Constraints:

> - min: `1`
> - max: `4096`

issuedTokenType -> (string)

> The token type of the issued token. Returned when “grant_type=urn:ietf:params:oauth:grant-type:token-exchange”. Value is “urn:ietf:params:oauth:token-type:access_token” as defined in RFC 8693 §2.2.1.

> Constraints:

> - pattern: `urn:ietf:params:oauth:token-type:access_token`

tokenType -> (string)

> The token type. Currently only supports “Bearer” as defined in RFC 6749.

> Constraints:

> - pattern: `Bearer`

expiresIn -> (integer)

> The token lifetime in seconds. Value is the minimum of the provided token’s validity and 1 hour (3600 seconds).

> Constraints:

> - min: `1`
> - max: `3600`

resource -> (string)

> The resource the access token is scoped to. Returned when “grant_type=urn:ietf:params:oauth:grant-type:jwt-bearer”.

> Constraints:

> - min: `1`
> - max: `2048`

scope -> (string)

> The IAM managed policy ARNs applied as session policies, as a space-delimited list. Returned when “grant_type=urn:ietf:params:oauth:grant-type:jwt-bearer” and the assertion has a scope.

> Constraints:

> - min: `1`
> - max: `4096`

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/signin/create-oauth2-token-with-token-exchange.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/signin/create-oauth2-token-with-token-exchange.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section, and the shared `--cli-input-json` / `--cli-input-yaml` / `--generate-cli-skeleton` options, are omitted because they are the same on every command page.
- The command's own options are kept verbatim under `### Options` in Signature / Usage because the source lists them as prose, not as a table.
- Corrected from the official docs: the source says "[urn:ietf:params:oauth:grant-type:token-exchange]<br>(urn:ietf:params:oauth:grant-type:token-exchange)” and “[urn:ietf:params:oauth:grant-type:jwt-bearer]<br>(urn:ietf:params:oauth:grant-type:jwt-bearer)"; these self-referencing links to a `urn:` target are not resolvable links, so they are written as plain text.
- Corrected from the official docs: the source says "[urn:ietf:params:oauth:token-type:jwt]<br>(urn:ietf:params:oauth:token-type:jwt)"; this self-referencing link to a `urn:` target is not a resolvable link, so it is written as plain text.

## Related

- [cli-service-customizations](./README.md)
- [sso-login](./sso-login.md)
