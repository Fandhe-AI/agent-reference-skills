---
source: https://docs.slack.dev/tools/bolt-js/concepts/publishing-views
---

# Publishing App Home views

`views.publish` sets the per-user Home tab view.

## Signature / Usage

```javascript
// Listen for users opening your App Home
app.event('app_home_opened', async ({ event, client, logger }) => {
  try {
    // Call views.publish with the built-in client
    const result = await client.views.publish({
      // Use the user ID associated with the event
      user_id: event.user,
      view: {
        // Home tabs must be enabled in your app configuration page under "App Home"
        type: 'home',
        blocks: [
          {
            type: 'section',
            text: {
              type: 'mrkdwn',
              text: '*Welcome home, <@' + event.user + '> :house:*',
            },
          },
        ],
      },
    });

    logger.info(result);
  } catch (error) {
    logger.error(error);
  }
});
```

## Notes

- Enable App Home in app settings first.
- Publish or update by passing `user_id` with a view of type `home`.
- Subscribe to `app_home_opened` to react to visits.

## Related

- [App Home surface](https://docs.slack.dev/surfaces/app-home)
