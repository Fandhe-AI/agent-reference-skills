---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/cache/revalidate.html
---

# revalidate

## Signature / Usage

### Description

Mark the cache entries that have any of the given tags as stale. The next request for each one still gets the stored content while a fresh copy is built in the background, like Next.js revalidateTag. Limit how long stale content can be served with `--expiration-period`; to stop serving it right away, use `aws amplifygen3 cache purge`.

By default, the command targets the active deployment of the `--env` environment (preview by default). It submits the request and returns; each entry is rebuilt when it is next requested.

### Synopsis

```
  revalidate
[--deployment-id <value>]
[--env <value>]
--tag <value>
[--app <value>]
[--expiration-period <value>]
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

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `--deployment-id` | string | — | Deployment to target instead of the active deployment. A deployment ID is 10 lowercase letters and digits, and the deployment must belong to the `--env` environment. Shorthand: -d. |
| `--env` | string | — | Environment whose deployment is targeted. Defaults to preview. Shorthand: -e. |
| `--tag` | string, required | — | Cache tag to match, as assigned in your app. Entries with any of the given tags are affected. Repeat the flag for several tags, up to 128. Each tag is up to 256 characters and case-sensitive. |
| `--app` | string | — | App name. If omitted, the name is read from amplify.jsonc in the current directory, then package.json, then the current directory name. Shorthand: -a. |
| `--expiration-period` | integer | — | How long, in seconds, the stale content can still be served while it rebuilds, from 0 to 31536000 (one year). After that, a request waits for the fresh copy. With 0, stale content is never served. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/cache/revalidate.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/cache/revalidate.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section is omitted because it is the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.
- The source page has no `Examples` section, so no example is given; the only code block is the Synopsis.

## Related

- [cache](./cache.md)
- [cache-purge](./cache-purge.md)
