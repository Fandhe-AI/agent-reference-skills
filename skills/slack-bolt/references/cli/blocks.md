---
source:
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_blocks
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_blocks_preview
---

# slack blocks

Preview Block Kit blocks in Block Kit Builder.

## Signature / Usage

```text
slack blocks <subcommand> [flags]
slack blocks preview [flags]
```

```shell
$ slack blocks preview --blocks '[{"type":"divider"}]'
$ slack blocks preview < blocks.json
$ slack blocks preview --team T0123456 --blocks - < blocks.json
```

## Options / Props

| Flag | Purpose |
| --- | --- |
| `--blocks` string | Blocks as a JSON array, or an object with a `blocks` array; `-` reads stdin |

## Notes

- With no flags the input is read from stdin. The preview opens in a web browser.

## Related

- [api](./api.md)
