---
source: https://docs.slack.dev/messaging/formatting-message-text
---

# Formatting message text

`mrkdwn` is Slack's own markup, similar to but not the same as Markdown, for message text and Block Kit text objects.

## Signature / Usage

Links and date formatting:

```plain
<https://docs.slack.dev/|This message is a link>
```

```plain
<!date^1392734382^{date_short}^https://example.com/|Feb 18, 2014 PST>
```

Mentions and channel links:

```plain
Hey <@U012AB3CD>, thanks for submitting your report.
```

```plain
Why not join <#C123ABC456>?
```

```plain
Hey <!subteam^SAZ94GDB8>, there's a new task in your queue.
```

## Options / Props

Syntax:

| Syntax | Result |
| --- | --- |
| `_italic_`, `*bold*`, `~strike~` | Italic, bold, strikethrough |
| `\n` | Line break |
| `>` at line start | Block quote |
| Single backticks | Inline code; no other formatting inside |
| Triple backticks | Multi-line code block |
| `- item\n- item` | Imitated list; there is no list syntax |
| `<url>` / `<url\|label>` | Link |
| `<mailto:address\|label>` | Email link |
| `<#CHANNEL_ID>` | Channel link |
| `<@USER_ID>` | User mention |
| `<!subteam^ID>` | User group mention |
| `<!here>` | Active channel members |
| `<!channel>` | All channel members |
| `<!everyone>` | All non-guest members of the workspace (`#general`) |
| `<!date^timestamp^token_string^optional_link\|fallback_text>` | Localized date/time |

Date tokens:

| Token | Output |
| --- | --- |
| `{date_num}` | `2014-02-18` |
| `{date}` | `February 18th, 2014` |
| `{date_short}` | `Feb 18, 2014` |
| `{date_long}` | `Tuesday, February 18th, 2014` |
| `{date_pretty}`, `{date_short_pretty}`, `{date_long_pretty}` | As above, using yesterday / today / tomorrow when apt |
| `{time}` | `6:39 AM`, or 24-hour per client setting |
| `{time_secs}` | `6:39:45 AM`, or 24-hour |
| `{ago}` | Relative, e.g. `3 minutes ago` |

The `{date}`, `{date_short}` and `{date_long}` forms drop the year for dates within six months.

Parsing and disabling:

| Where the text is | Automatic parsing on | Automatic parsing off | No `mrkdwn` at all |
| --- | --- | --- | --- |
| Block text objects | `verbatim: false` (default) | `verbatim: true` | `type: plain_text` |
| Top-level `text` | `link_names=1` | Omit `link_names`; `parse=none` also stops URL linking | `mrkdwn: false` |
| Legacy attachments | `link_names=1` | Omit `link_names`; `parse=none` also stops URL linking | Leave the field out of `mrkdwn_in` |

## Notes

- Corrected from the official docs: the guide lists `@channel` and `@everyone` but shows manual syntax only for `<!here>`; the GitHub Action guide and the Python SDK reference use `<!channel>` and `!everyone`.
- Escape only `&` as `&amp;`, `<` as `&lt;` and `>` as `&gt;`; do not HTML-encode the whole string.
- URLs containing spaces break.
- Retrieved messages show auto-linked URLs as `<url>` or `<url|url>`, emoji in colon form, and `<!date>` strings unchanged.
- Parse retrieved text by matching `<(.*?)>`: `#C` is a channel, `@U` or `@W` a user, `!subteam` a group, other `!` a special mention, anything else a URL.
- A user mentioned in an app-published message is notified only if already in the channel; non-members are not notified. Group mentions notify every member of the group.
- Members without access to a linked private channel see an unclickable `private channel` label.
- The displayed date follows the device timezone, not the Slack preference. Include a timezone in the fallback text.
- Prefer ID-based manual syntax: names can change, and auto-parsing user input such as `@everyone` can notify the whole workspace. Auto-parsing of user mentions is [deprecated](https://docs.slack.dev/changelog/2017-09-the-one-about-usernames).
- `chat.startStream` uses `markdown_text`; for Markdown rich layouts see the [rich text](https://docs.slack.dev/reference/block-kit/blocks/rich-text-block) and [markdown](https://docs.slack.dev/reference/block-kit/blocks/markdown-block) blocks.
- User, channel and group names are resolved with `users.info`, `conversations.info` and `usergroups.list`.

## Related

- [Messaging overview](./messaging-overview.md)
- [Interactive messages and blocks](./interactive-messages.md)
- [Unfurling links](./unfurling-links.md)
