---
source: https://docs.slack.dev/tools/bolt-js/concepts/commands
---

# Slash commands

`app.command()` listens for slash command invocations.

## Signature / Usage

```javascript
// The echo command simply echoes on command
app.command('/echo', async ({ command, ack, respond }) => {
  // Acknowledge command request
  await ack();

  await respond(`${command.text}`);
});
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `commandName` | `string` \| `RegExp` | Command to match |
| `say()` | string or JSON | Reply in the channel |
| `respond()` | string or JSON | Reply through `response_url` |

## Notes

- Acknowledge every command with `ack()`.
- With overlapping regular expressions, every matching listener runs.
- By default the command's request URL also ends in `/slack/events` (see the `endpoints` option).

## Related

- [Actions](./actions.md)
