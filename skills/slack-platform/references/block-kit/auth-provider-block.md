---
source: https://docs.slack.dev/reference/block-kit/blocks/auth-provider-block
---

# Auth provider block

Shows whether a user's account in your service is connected, with a Connect or Disconnect button; part of [standardized app authentication](https://docs.slack.dev/authentication/standardized-auth).

## Signature / Usage

```json
{
    "type": "home",
    "blocks": [
        {
            "type": "auth_provider",
            "value": "borant",
            "name": {
                "type": "plain_text",
                "text": "Borant"
            },
            "description": {
                "type": "plain_text",
                "text": "Get updates from Borant in Slack."
            },
            "is_connected": false,
            "icon_url": "https://docs.slack.dev/img/logos/parrot.png",
            "auth_url": "https://accounts.example.com/oauth/start?state=SIGNED_STATE"
        }
    ]
}
```

Handling clicks (Bolt JS):

```js
app.action('auth_provider_connect', async ({ ack, body }) => {
  await ack();
  const provider = body.actions[0].value;
});
app.action('auth_provider_disconnect', async ({ ack, body }) => {
  await ack();
  const provider = body.actions[0].value;
});
// With your own overflow menu, Slack's Disconnect arrives on your overflow's action_id
app.action('borant_manage', async ({ ack, body }) => {
  await ack();
  if (body.actions[0].selected_option.value === 'auth_provider_disconnect') {
    // The user picked Disconnect
  }
});
```

## Options / Props

### Compatibility

| Item | Value |
| --- | --- |
| Available in surfaces | Modals, Home tabs |

### Fields

| Field | Type | Required | Limit | Description |
| --- | --- | --- | --- | --- |
| `type` | `string` | Yes | — | Always `auth_provider` |
| `value` | `string` | Yes | Max 150 | Provider ID unique within the app; returned as the button `value` |
| `name` | `object` | Yes | Max 75 | Provider name; `plain_text` [text object](https://docs.slack.dev/reference/block-kit/composition-objects/text-object) |
| `is_connected` | `boolean` | Yes | — | Current connection state |
| `description` | `object` | No | Max 150 | `plain_text`; what connecting enables. Visible only while disconnected |
| `icon_url` | `string` | No | Max 3000 | HTTPS icon URL; app avatar if absent, default icon if loading fails |
| `auth_url` | `string` | No | Max 3000 | OAuth redirect opened by Connect |
| `disconnect_url` | `string` | No | Max 3000 | Opened by Disconnect |
| `connected_identity` | `object` | No | Max 75 | `plain_text`; account name shown when connected |
| `connected_context` | `object` | No | Max 75 | `plain_text`; e.g. org, tenant or workspace name |
| `accessory` | `object` | No | Up to 4 own options shown | [Overflow menu element](https://docs.slack.dev/reference/block-kit/block-elements/overflow-menu-element) shown when connected |
| `fallback` | `object[]` | No | — | Stable blocks spliced into the parent array for clients that do not know `auth_provider` |
| `block_id` | `string` | No | — | Generated when omitted |

| Click | `action_id` | Provider identified by |
| --- | --- | --- |
| Connect | `auth_provider_connect` | `actions[0].value` |
| Disconnect button | `auth_provider_disconnect` | `actions[0].value` |
| Disconnect in your `accessory` overflow | The overflow's `action_id` | No provider `value`; `selected_option.value` is `auth_provider_disconnect` |

## Notes

- Supported in modals and Home tabs. Clicks arrive as [`block_actions`](https://docs.slack.dev/reference/interaction-payloads/block_actions-payload) payloads.
- The connect modal needs no hand-built block: [`apps.user.connection.requestAuth`](https://docs.slack.dev/reference/methods/apps.user.connection.requestauth) generates it from `primary_provider`.
- Using `auth_url` or `disconnect_url` in your own views requires `features.user_connections.is_enabled: true` and the URL host listed in `features.user_connections.auth_hosts`.
- Both URLs must be HTTPS on a listed host, or [localhost during development](https://docs.slack.dev/authentication/standardized-auth#local-development). Slack opens them in a new tab on click.
- Without `auth_url`, use the `trigger_id` of the connect payload to push your own view (e.g. an API key form) via [`views.push`](https://docs.slack.dev/reference/methods/views.push).
- Slack stores `is_connected` per user. Omitting it would look like `false` and mark the user disconnected.
- `connected_identity` and `connected_context` are kept for up to an hour and never saved with the view. Send them on every publish or update, and republish a Home tab to keep them visible.
- Slack inserts Disconnect as the first overflow option. Your own options using the value `auth_provider_disconnect` are dropped.
- Do not use `auth_provider_connect` or `auth_provider_disconnect` as your overflow's `action_id`; give each provider's overflow a distinct one.

## Related

- [Blocks overview](./blocks.md)
