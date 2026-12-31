---
source:
  - https://docs.slack.dev/surfaces/app-home
  - https://docs.slack.dev/reference/methods/views.publish
---

# Publishing the App Home tab

Publish a Home tab view for the user who opens the app, with `views.publish`.

```javascript
app.event('app_home_opened', async ({ event, client }) => {
  await client.views.publish({
    user_id: event.user,
    view: {
      type: 'home',
      blocks: [
        {
          type: 'section',
          text: {
            type: 'mrkdwn',
            text: 'This is a Block Kit example'
          },
          accessory: {
            type: 'image',
            image_url: 'https://api.slack.com/img/blocks/bkb_template_images/notifications.png',
            alt_text: 'calendar thumbnail'
          }
        },
        {
          type: 'actions',
          elements: [
            {
              type: 'button',
              text: {
                type: 'plain_text',
                text: 'Click Me',
                emoji: true
              },
              value: 'click_me_123',
              action_id: 'actionId-0'
            }
          ]
        }
      ]
    }
  });
});
```

## Notes

- Enable the Home tab in app settings and subscribe to the `app_home_opened` event. The event's `tab` field tells which tab was opened.
- A Home tab view holds up to 100 blocks.
- Buttons only work when interactivity is enabled and the app handles the `block_actions` payload.
- Publishing again with a new `blocks` array replaces the content; pass `hash` to avoid overwriting a newer view.
