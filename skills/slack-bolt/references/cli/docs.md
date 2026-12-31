---
source:
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_docs
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_docs_get
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_docs_search
---

# slack docs

Search and print Slack developer docs from the terminal.

## Signature / Usage

```text
slack docs [flags]
slack docs search [query] [flags]
slack docs get <page> [flags]
```

```shell
$ slack docs search "chat.postMessage" --category=reference
$ slack docs search "api" --output=json --limit=5
$ slack docs get /tools/bolt-js/concepts/socket-mode
$ slack docs get /block-kit --output=browser
```

## Options / Props

| Command | Flag | Type | Default | Purpose |
| --- | --- | --- | --- | --- |
| `search`, `get` | `--output` | string | `text` | `text`, `json`, `browser` |
| `search` | `--category` | string | — | Values: `guides`, `reference`, `changelog`, `python`, `javascript`, `java`, `slack_cli`, `slack_github_action`, `deno_slack_sdk`, `legacy` |
| `search` | `--limit` | int | `20` | Maximum text or JSON results |
| `search` | `--hide-pinned` | — | — | Omit pinned pages |

## Notes

- `slack docs` alone opens the docs homepage in a browser.
- `get` accepts a path or a full docs.slack.dev URL and prints markdown.
- When a coding agent runs `search`, text results link to the markdown version of each page.

## Related

- [overview](./overview.md)
