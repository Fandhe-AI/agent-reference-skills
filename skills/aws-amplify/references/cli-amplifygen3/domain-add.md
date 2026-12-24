---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/domain/add.html
---

# add

## Signature / Usage

### Description

Add a custom domain to an app. The domain either serves an environment (preview by default) or, with `--redirect-to`, redirects to another domain of the app.

The command then prints the DNS records to set up. If the domain’s hosted zone is in Route 53 in your account, Amplify creates the records for you; otherwise add them at your DNS provider. Check when the domain is ready with `aws amplifygen3 domain verify`.

### Synopsis

```
  add
domain <value>
[--env <value>]
[--dns-type <value>]
[--redirect-to <value>]
[--status-code <value>]
[--app <value>]
[--config <value>]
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

**To add a custom domain to an environment**

The following `domain add` example attaches a custom domain to an app
environment and prints the DNS records to create with your DNS provider. The
domain stays in `Verifying` until those records resolve. The record names and
values in the output are fictitious and do not identify live resources.

```bash
aws amplifygen3 domain add www.example.com \
    --app my-app \
    --env production
```

Output:

```
Added www.example.com to app 'my-app'
  Domain:       www.example.com
  Environment:  production
  Status:       Verifying

TYPE   NAME                     VALUE
TXT    _verify.www.example.com  verify=abc123
CNAME  www.example.com          d1a2b3c4.cloudfront.net

Next:
  Check status:
    aws amplifygen3 domain get www.example.com
  Wait until done:
    aws amplifygen3 domain verify www.example.com --watch
```

After you create the records, `aws amplifygen3 domain verify
www.example.com --watch` polls until the domain is active.

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `domain` | string, required | — | Domain to add, for example www.example.com. |
| `--env` | string | — | Environment the domain serves. Defaults to preview. Cannot be combined with `--redirect-to`. Shorthand: -e. |
| `--dns-type` | string | — | How the domain’s DNS records are managed: ‘route53’ (Amplify creates them in your Route 53 hosted zone), ‘manual’ (you add them at your DNS provider), or ‘ns-delegation’ (you point the domain to Amplify’s nameservers at your registrar). If omitted, ‘route53’ is used when a matching Route 53 hosted zone is in your account, otherwise ‘manual’.<br>• `route53`<br>• `manual`<br>• `ns-delegation` |
| `--redirect-to` | string | — | Redirect the domain to this domain instead of serving an environment. The target must be an active domain of the same app. Uses status code 301 unless you pass `--status-code`. |
| `--status-code` | string | — | HTTP status code of the redirect: 301, 302, 307, or 308. Requires `--redirect-to`. Defaults to 301.<br>• `301`<br>• `302`<br>• `307`<br>• `308` |
| `--app` | string | — | App name. If omitted, the name is read from the config file (amplify.jsonc by default, see `--config`), then package.json in the current directory, then the current directory name. Shorthand: -a. |
| `--config` | string | — | Path to the configuration file to read the app name from when `--app` is not passed. Defaults to amplify.jsonc in the current directory. Shorthand: -c. |
| `--tags` | map | — | Tags to add to the domain, for example `--tags team=web,stage=qa`. You can give up to 50 tags. A key is 1 to 128 characters and a value is 0 to 256, using letters (a-z, A-Z), digits, spaces, and \_ . : / = + - @. A key cannot start with aws:. The tags go on the domain in Amplify, not on its Route 53 hosted zone.<br>key -> (string)<br>value -> (string)<br>Shorthand Syntax:<br>`KeyName1=string,KeyName2=string`<br>JSON Syntax:<br>`{"string": "string" ...}` |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/domain/add.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/domain/add.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.

## Related

- [domain](./domain.md)
- [domain-edit](./domain-edit.md)
- [domain-get](./domain-get.md)
- [domain-list](./domain-list.md)
- [domain-remove](./domain-remove.md)
- [domain-verify](./domain-verify.md)
