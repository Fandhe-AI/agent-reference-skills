---
source: https://docs.slack.dev/reference/methods/emoji.list
---

# emoji.list

Lists a team's custom emoji.

## Signature / Usage

```http
GET https://slack.com/api/emoji.list
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api emoji.list` |
| JavaScript (Bolt) | `app.client.emoji.list` |
| Python (Bolt) | `app.client.emoji_list` |
| Java (Bolt) | `app.client().emojiList` |

Example success response:

```text
	{
		"ok": true,
		"emoji": {
			"bowtie": "https:\/\/my.slack.com\/emoji\/bowtie\/46ec6f2bb0.png",
			"squirrel": "https:\/\/my.slack.com\/emoji\/squirrel\/f35f40c0e0.png",
			"shipit": "alias:squirrel",
			…
		}
	}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `emoji:read` |
| User token scopes | `emoji:read` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `include_categories` | boolean | no | — | Also returns Unicode emoji categories and the emoji in each. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `invalid_arguments` | The API arguments given are invalid. |
| `unable_to_fetch_custom_emojis` | The team's custom emojis could not be fetched. |

## Notes

- The `emoji` property maps each custom emoji name to a URL.
- An alias has the value `alias:` followed by the name of the emoji it points to.
- The official example is not valid JSON; it is shown unchanged and only illustrates the fields.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [emoji methods](./README.md)
- [Scopes](../../scopes/README.md)
