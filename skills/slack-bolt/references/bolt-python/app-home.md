---
source: https://docs.slack.dev/tools/bolt-python/concepts/app-home
---

# App Home

Publish a per-user Home tab with `views_publish` when the user opens it.

## Signature / Usage

```python
@app.event("app_home_opened")
def update_home_tab(client, event, logger):
    try:
        client.views_publish(
            user_id=event["user"],
            view={
                "type": "home",
                "blocks": [
                    {
                        "type": "section",
                        "text": {
                            "type": "mrkdwn",
                            "text": "*Welcome home, <@" + event["user"] + "> :house:*"
                        }
                    },
                ]
            }
        )
    except Exception as e:
        logger.error(f"Error publishing home tab: {e}")
```

## Options / Props

| Argument | Description |
| --- | --- |
| `user_id` | Whose Home tab to set |
| `view` | View payload with `"type": "home"` |

## Notes

- Turn on the Home tab in app configuration first.
- Under the agent messaging experience the same event also fires for the Messages tab; check `event["tab"]` ([Agent features](./agents.md)).

## Related

- [Modals and views](./modals.md)
