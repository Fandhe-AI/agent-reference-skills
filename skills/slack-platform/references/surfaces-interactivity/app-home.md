---
source: https://docs.slack.dev/surfaces/app-home
---

# App Home

A private space between one user and an app, with Home, Messages, About and (for agents) Tasks tabs.

## Signature / Usage

Publish or update the Home tab with `views.publish` (`token` bot token, `user_id`, `view`):

```javascript
app.event('app_home_opened', async ({ event, client }) => {
  await client.views.publish({
    user_id: event.user,
    view: { type: 'home', blocks: [] }
  });
});
```

```python
@app.event("app_home_opened")
def update_home_tab(client, event, logger):
    try:
        client.views_publish(
            user_id=event["user"],
            view={
                "type": "home",
                "blocks": []
            }
        )
    except Exception as e:
        logger.error(f"Error publishing home tab: {e}")
```

The `app_home_opened` event payload:

```jsonc
{
    "type": "app_home_opened",
    "user": "U123ABC456",
    "channel": "D123ABC456",
    "event_ts": "1515449522000016",
    "tab": "home",
    "view": {
        ...
    }
}
```

## Options / Props

| Tab | Setup |
| --- | --- |
| Home | At least one bot scope; toggle **Home Tab** under **App Home** > **Show Tabs**; reinstall |
| Messages | `chat:write` (and `im:history` to respond); toggle **Messages Tab**; subscribe to the `message.im` bot event |
| About | Edited under **Basic Information** > **Display Information**; without an icon one of five default bot icons is assigned |
| Tasks | Agents only: `agent_view` in the manifest plus the `assistant:write` bot scope; on by default |

| Home view field | Type | Required | Notes |
| --- | --- | --- | --- |
| `type` | String | Yes | `home` |
| `blocks` | Array | Yes | Max 100 blocks |
| `private_metadata` | String | No | Returned in `view_submission` and `block_actions`; max 3000 characters |
| `callback_id` | String | No | Max 255 characters; no sensitive data |
| `external_id` | String | No | Unique per team |

## Notes

- Requires a granular-permission Slack app; not available to Deno Slack SDK apps or workflows.
- Interactive components can be published without interactivity enabled, but clicking them only shows an error icon; see [handling interactions](./user-interaction.md).
- Store each user's ID and customizations so the tab can be updated from external events.
- Tasks tab: apps using `assistant_view` do not show it. Set it with `features.app_home.agent_tasks_enabled` (omitted means on; removing it turns the tab back on). Slack CLI v4.14.0 or later supports the field. Turning it off pauses all existing tasks for all users; Marketplace apps need review for that change.
- Newly created AI-enabled apps can only use the Agent messaging experience ([migration](https://docs.slack.dev/ai/migrating-to-agent-messaging)).
- The source's `views.publish` walkthrough names the argument `views`; its own examples use `view`. Its permission steps also write `im.history` for the `im:history` scope, and one bullet calls the message response URL `request_url`.

## Related

- [Home tab with modals](./home-tab-modals.md)
- [View objects](./views.md)
- [Deep linking](./deep-linking.md)
- [`views.publish`](https://docs.slack.dev/reference/methods/views.publish)
