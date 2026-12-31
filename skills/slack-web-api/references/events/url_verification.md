---
source: https://docs.slack.dev/reference/events/url_verification
---

# url_verification

Challenge request that verifies ownership of an Events API Request URL.

## Signature / Usage

```json
{
    "token": "Jhj5dZrVaK7ZwHHjRyZWjbDl",
    "challenge": "3eZbrw1aBm2rZgRNFdxV2595E9CY3gmdALWMmHkvFXO7tYXAYM8P",
    "type": "url_verification"
}
```

## Options / Props

| Item | Value |
| --- | --- |
| Required scopes | — |
| Delivered by | Events |

## Notes

- Sent automatically when a Request URL is configured; no scope or subscription is needed. There is no inner event, only the top-level payload.
- Verify the request came from Slack, then quickly reply with the `challenge` value, as plaintext, `application/x-www-form-urlencoded` or JSON.
- The payload's `token` is a leftover of the deprecated verification token and can be ignored.
- The official page lists no required scope.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
