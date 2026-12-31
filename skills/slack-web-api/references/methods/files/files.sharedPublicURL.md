---
source: https://docs.slack.dev/reference/methods/files.sharedPublicURL
---

# files.sharedPublicURL

Turns on public/external sharing for a file.

## Signature / Usage

```http
POST https://slack.com/api/files.sharedPublicURL
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api files.sharedPublicURL` |
| JavaScript (Bolt) | `app.client.files.sharedPublicURL` |
| Python (Bolt) | `app.client.files_sharedPublicURL` |
| Java (Bolt) | `app.client().filesSharedPublicURL` |

Example success response:

```jsonc
    {
        "ok": true,
        "file": {
            "id" : "F2147483862",
            "timestamp" : 1356032811,

            "name" : "file.htm",
            "title" : "My HTML file",
            "mimetype" : "text\/plain",
            "filetype" : "text",
            "pretty_type": "Text",
            "user" : "U2147483697",

            "mode" : "hosted",
            "editable" : true,
            "is_external": false,
            "external_type": "",

            "size" : 12345,

            "url_private": "https:\/\/slack.com\/files-pri\/T024BE7LD-F024BERPE\/1.png",
            "url_private_download": "https:\/\/slack.com\/files-pri\/T024BE7LD-F024BERPE\/download\/1.png",

            "thumb_64": "https:\/\/slack-files.com\/files-tmb\/T024BE7LD-F024BERPE-c66246\/1_64.png",
            "thumb_80": "https:\/\/slack-files.com\/files-tmb\/T024BE7LD-F024BERPE-c66246\/1_80.png",
            "thumb_360": "https:\/\/slack-files.com\/files-tmb\/T024BE7LD-F024BERPE-c66246\/1_360.png",
            "thumb_360_gif": "https:\/\/slack-files.com\/files-tmb\/T024BE7LD-F024BERPE-c66246\/1_360.gif",
            "thumb_360_w": 100,
            "thumb_360_h": 100,

            "permalink": "https:\/\/coolkids.slack.com\/files\/cal\/F024BERPE\/1.png",
            "permalink_public": "https:\/\/slack-files.com\/T024BE7LD-F024BERPE-8004f909b1",
            "edit_link": "https:\/\/coolkids.slack.com\/files\/cal\/F024BERPE\/1.png/edit",
            "preview": "&lt;!DOCTYPE html&gt;\n&lt;html&gt;\n&lt;meta charset='utf-8'&gt;",
            "preview_highlight": "&lt;div class=\"sssh-code\"&gt;&lt;div class=\"sssh-line\"&gt;&lt;pre&gt;&lt;!DOCTYPE html...",
            "lines" : 123,
            "lines_more": 118,

            "is_public": true,
            "public_url_shared": false,
            "channels": ["C024BE7LT", ...],
            "groups": ["G12345", ...],
            "initial_comment": {...},
            "num_stars": 7,
            "is_starred": true
        },
        "comments": [
            {
                "id": "Fc027BN9L9",
                "timestamp": 1356032811,
                "user": "U2147483697",
                "comment": "This is a comment"
            },
            ...
        ],
        "paging": {
            "count": 100,
            "total": 2,
            "page": 1,
            "pages": 0
        }
    }
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | `files:write` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `file` | string | yes | — | File to make publicly shareable. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `file_not_found` | The `file` value is invalid. |
| `not_allowed` | Public sharing is disabled for the team, which can happen on free or trial workspaces; upgrade to a paid plan, or download through `url_private_download` (from `files.list`) with the bot token in the request header and re-upload where non-members can access it. |
| `public_file_type_not_allowed` | Public sharing is restricted for this file type. |
| `public_video_not_allowed` | Videos cannot be shared publicly; `Free` workspaces may hit this because free teams lack that ability. |

## Notes

- Unless the file has been shared into a public channel, only its original creator can call this.
- The returned file object includes the public link in `permalink_public`.
- Comments are listed oldest first. Paging data gives `count` (max `1000`), `total`, `page` (max `100`) and `pages`.
- Corrected from the official docs: the text of `not_allowed` names `file.list`; the method is [`files.list`](./files.list.md).
- The official example is abridged with `...`, so it is not strict JSON.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [files methods](./README.md)
- [Scopes](../../scopes/README.md)
