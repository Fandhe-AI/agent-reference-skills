---
source: https://docs.slack.dev/messaging/working-with-files
---

# Remote files

Register externally hosted files in Slack, then share, unfurl, update or remove them.

## Signature / Usage

Add, then share (adding alone leaves the file invisible):

Adapted (not in the official docs): the token is sent in the `Authorization` header from an environment variable, and the URL with `?` is quoted.

```sh
curl -H "Authorization: Bearer ${SLACK_BOT_TOKEN}" \
    -F external_id=ABCD1 \
    -F "external_url=https://mydocuments.com/document/d/1TA9fIaph4eSz2fC_1JGMuYaYUc4IvieIop0WqfCXw5Y/edit?usp=sharing" \
    -F title=LeadvilleAndBackAgain \
    -F preview_image=@cycling.jpg  \
    https://slack.com/api/files.remote.add
```

Adapted (not in the official docs): the token is sent in the `Authorization` header from an environment variable.

```sh
curl -H "Authorization: Bearer ${SLACK_BOT_TOKEN}" \
    -F external_id=ABCD1 \
    -F channels=C12345 \
    https://slack.com/api/files.remote.share
```

Update:

Adapted (not in the official docs): the token is sent in the `Authorization` header, and the argument name `tile` is corrected to `title`.

```sh
curl -H "Authorization: Bearer ${SLACK_BOT_TOKEN}" \
    -F title=ACyclistTale \
    -F external_id=ABCD1 \
    https://slack.com/api/files.remote.update
```

(excerpt) Unfurl with a file block, as the `unfurls` property of the `chat.unfurl` arguments:

```js
unfurls: {
        'https://mydocuments.com/document/d/1TA9fIaph4eSz2fC_1JGMuYaYUc4IvieIop0WqfCXw5Y/edit?usp=sharing': {
          hide_color: true,
          blocks: [{
            type: 'file',
            external_id: 'ABCD1',
            source: 'remote',
          }]
        }
      }
```

## Options / Props

| Method | Purpose |
| --- | --- |
| `files.remote.add` | Register; an upsert on an existing file |
| `files.remote.share` | Post into channels (bot or user token) |
| `files.remote.update` | Change details; `external_id` and `file_id` are fixed |
| `files.remote.remove` | Remove from Slack only; a tombstone remains |
| `files.remote.info` | Query by `external_id` or `file_id` |

| `add` parameter | Description |
| --- | --- |
| `external_id`, `external_url`, `title` | Identity and location |
| `preview_image` | Binary image stored by Slack |
| `indexable_file_contents` | Text file of search terms |

| Scope | Allows |
| --- | --- |
| `remote_files:read` | Read remote files (user token visibility) |
| `remote_files:share` | Share them |
| `remote_files:write` | Add, edit, delete |
| `chat:write` | Post messages, e.g. for custom unfurls |
| `links:read`, `links:write` | Receive `link_shared`, unfurl |

## Notes

- Uploading to Slack is preferred for most apps.
- Remote files exist workspace-wide (organization-wide on Enterprise), but are not visible until shared.
- A bot token shares to channels the bot can access; a user token to the user's channels.
- `url_private` of a remote file is your `external_url`, so clients must not send Slack tokens to it (see [downloading](./files.md)).
- `hide_color` works only when the unfurl contains a file block alone; other blocks cause an error.
- Corrected from the official docs: the update sample passes `tile`, but `files.remote.update` takes `title`; the unquoted `?` URL fails in shells such as zsh.
- Source errors: the full add sample also passes `indexable_file_contents=search_terms.txt` without a continuation backslash and `@` prefix.
- [Work Objects](./work-objects-overview.md) are another unfurl option. When a file is shared as a link, handle `link_shared` and call `chat.unfurl` with `channel` and `ts`.

## Related

- [Uploading and downloading files](./files.md)
- [Unfurling links](./unfurling-links.md)
