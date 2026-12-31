---
source:
  - https://docs.slack.dev/messaging/sending-messages-using-incoming-webhooks
  - https://docs.slack.dev/reference/methods/blocks.validate
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_api
---

# messages

Incoming webhook requests and Block Kit validation. A webhook URL contains a secret: do not share it or commit it. The URL in the samples is a placeholder.

## Post a message to an incoming webhook

> **Warning**: this posts a real message, and incoming webhooks do not allow deleting it afterwards.

Adapted (not in the official docs): the sample webhook URL is replaced with a placeholder.

```http
POST https://hooks.slack.com/services/YOUR/WEBHOOK/URL
Content-type: application/json
{
    "text": "Hello, world."
}
```

Success is usually HTTP 200 with a plain-text `ok`. The default channel, username and icon cannot be overridden. To reply in a thread, set `thread_ts` in the payload to the parent message `ts`, which the webhook response does not return.

## Post Block Kit blocks to an incoming webhook

> **Warning**: this posts a real message, and incoming webhooks do not allow deleting it afterwards.

Adapted (not in the official docs): the sample webhook URL is replaced with a placeholder.

```http
POST https://hooks.slack.com/services/YOUR/WEBHOOK/URL
Content-type: application/json
{
    "text": "Danny Torrence left a 1 star review for your property.",
    "blocks": [
    	{
    		"type": "section",
    		"text": {
    			"type": "mrkdwn",
    			"text": "Danny Torrence left the following review for your property:"
    		}
    	},
    	{
    		"type": "section",
    		"block_id": "section567",
    		"text": {
    			"type": "mrkdwn",
    			"text": "<https://example.com|Overlook Hotel> \n :star: \n Doors had too many axe holes, guest in room 237 was far too rowdy, whole place felt stuck in the 1920s."
    		},
    		"accessory": {
    			"type": "image",
    			"image_url": "https://is5-ssl.mzstatic.com/image/thumb/Purple3/v4/d3/72/5c/d3725c8f-c642-5d69-1904-aa36e4297885/source/256x256bb.jpg",
    			"alt_text": "Haunted hotel image"
    		}
    	},
    	{
    		"type": "section",
    		"block_id": "section789",
    		"fields": [
    			{
    				"type": "mrkdwn",
    				"text": "*Average Rating*\n1.0"
    			}
    		]
    	}
    ]
}
```

Errors include `invalid_payload`, `no_text`, `no_service` and `channel_is_archived`. Do not retry an `invalid_payload` request without correcting it.

## Validate blocks with blocks.validate

Official example (excerpt: the other `slack api` examples are omitted).

```sh
# Validate Block Kit blocks (no auth required)
$ slack api blocks.validate --no-auth blocks='[{"type":"section","text":{"type":"mrkdwn","text":"Hello"}}]'
```

No scope is needed. Pass exactly one of `blocks`, `view` or `message`, each up to 100000 characters. Failures return an `errors` array with `pointer`, `code`, `message` and `constraint`.
