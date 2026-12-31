---
source: https://docs.slack.dev/messaging/unfurling-links-in-messages
---

# Unfurling links

Classic previews are automatic; app unfurls respond to `link_shared` with `chat.unfurl`.

## Signature / Usage

```js
app.event('link_shared', async ({ event, client, logger }) => {
  try {
    // Build an unfurls map keyed by the shared URL
    const unfurls = {};
    for (const link of event.links) {
      unfurls[link.url] = {
        blocks: [ /* your Block Kit content for this URL */ ]
      };
    }

    await client.chat.unfurl({
      channel: event.channel,
      ts: event.message_ts,
      unfurls
    });
  } catch (error) {
    logger.error(error);
  }
});
```

Suppress classic previews when posting:

```json
{
	"channel": "birds",
	"text": "Here's an example of a bird.",
	"unfurl_links": false,
	"unfurl_media": false,
	"blocks": [
		{
			"type": "section",
			"text": {
				"type": "mrkdwn",
				"text": "Check out the Eastern Bluebird <https://www.allaboutbirds.org/guide/Eastern_Bluebird/|Eastern Bluebird>"
			}
		}
	]
}
```

## Options / Props

| Setup item | Value |
| --- | --- |
| Scopes | `links:read`, `links:write`; a bot token is recommended |
| Bot event | `link_shared` |
| Unfurl domains | Up to five; changes require reinstalling the app |

| `chat.unfurl` input | Description |
| --- | --- |
| `channel` + `ts`, or `unfurl_id` + `source` | Target; one pair is required |
| `unfurls` | JSON map keyed by the shared URLs; URL-encoded string for form-encoded requests |
| `preview` (per URL) | Composer preview content; else derived from blocks or legacy attachment |
| `user_auth_required` | Ephemeral prompt to install the app first (Marketplace apps) |
| `user_auth_url` | Custom authentication link |
| `user_auth_message`, `user_auth_blocks` | Custom ephemeral authentication message |

| Post field | Applies to |
| --- | --- |
| `unfurl_links` | Text-based content (no effect on media) |
| `unfurl_media` | Images, video, audio |

Domain matching:

- Needs a TLD; a bare TLD or an IP address is not accepted; no Unicode domains.
- Register without protocol, path or query.
- Additional subdomains and paths match; registering a subdomain excludes the naked domain.
- Links must include `http://` or `https://`; an explicit port still matches.

## Notes

- The event gives `message_ts`, channel and matched links, not the message text. Acknowledge with HTTP 200 quickly, then call `chat.unfurl`.
- Composer previews send `source: "composer"`, `channel_id: "COMPOSER"` and an `unfurl_id`; posted messages use `source: "conversations_history"` and trigger a second event.
- Source inconsistency: the composer section says there is no `message_ts`, then says `message_ts` equals `unfurl_id` (the sample includes it).
- No `link_shared` for messages from apps or integrations, your own app included, or from classic apps. If two apps subscribe to one domain, only the first installed receives it.
- Interaction payloads from unfurls carry `app_unfurl` (only your blocks, with `is_app_unfurl`) instead of `message`; use `response_url` to update.
- Everyone in the channel sees an unfurl, even when authentication was required to create it.
- `chat.unfurl` does not currently support rich text blocks (may return `invalid_blocks`).
- Users on the workspace where the app was created always get authentication requests, even if muted.
- Slack never unfurls a link whose label is a substring of the URL minus protocol.
- Source inconsistency: links are said to unfurl by default, yet a later example states a text-only `<https://docs.slack.dev/>` link does not unfurl without `unfurl_links: true`.
- Consider disabling unfurls for LLM output to limit data exfiltration ([security](https://docs.slack.dev/concepts/security)).

## Related

- [Work Objects overview](./work-objects-overview.md)
- [Interactive messages](./interactive-messages.md)
- [Remote files](./remote-files.md)
