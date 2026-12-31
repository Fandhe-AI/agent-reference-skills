---
source:
  - https://docs.slack.dev/tools/python-slack-sdk/web
  - https://docs.slack.dev/tools/python-slack-sdk/tutorial/uploading-files
---

# Web client: files

Upload with `files_upload_v2`, then list, delete or register remote files.

## Signature / Usage

```python
response = client.files_upload_v2(
    file="test.pdf",
    title="Test upload",
    channel="C3UKJTQAC",
    thread_ts="1731398999.934122",
    initial_comment="Here is the latest version of the file!",
)
```

### Upload text content

```python
upload_and_then_share_file = client.files_upload_v2(
    channel="C123456789",
    title="Test text data",
    filename="test.txt",
    content="Hi there! This is a text file!",
    initial_comment="Here is the file:",
)
```

### List and delete

Adapted (not in the official docs): the loop only lists files; deletion targets the single file uploaded above.

```python
for page in client.files_list(user=bot_user_id):
    for file in page.get("files", []):
        print(file["id"])

client.files_delete(file=upload_and_then_share_file["file"]["id"])
```

### Remote file

```python
response = client.files_remote_add(
    external_id="the-all-hands-deck-12345",
    external_url="https://{your domain}/files/the-all-hands-deck-12345",
    title="The All-hands Deck",
    preview_image="./preview.png" # will be displayed in channels
)
```

## Options / Props

| Parameter | Description |
| --- | --- |
| `file` | Local file path |
| `content` | Text to upload as a file; pair with `filename` |
| `title` | Title of the file |
| `channel` | Channel to share into; omit it and only the bot can see the file |
| `thread_ts` | Share inside a thread (with `channel`) |
| `initial_comment` | Message posted with the file |

| Scope | Needed for |
| --- | --- |
| `files:write` | Uploading |
| `files:read` | `files.info`, `files.list` |

## Notes

- Pass `channel` to share a file. Without it the file stays private to the bot. The tutorial then posts the `permalink` with `chat.postMessage` as a second step (needs `chat:write`), and calls passing `channel` the more common way.
- The bot user must be in the target channel, otherwise `not_in_channel` or `channel_not_found`.
- Corrected from the official docs: the source deletes every file returned for the bot user.
- Uploaded files may take a moment to appear in `files.list`.
- Debug logs show `files_upload_v2` calling `files.getUploadURLExternal`, then `files.completeUploadExternal`.
- Source defects: the web client guide says to pass `channel_id` for threads while its code uses `channel`, and it links to [`files.upload`](https://docs.slack.dev/reference/methods/files.upload), a method that its own page marks deprecated, with sunset scheduled for November 12, 2025.
- The tutorial pins `slack-sdk>=3.12,<4`.
- Class reference: [https://docs.slack.dev/tools/python-slack-sdk/reference/web](https://docs.slack.dev/tools/python-slack-sdk/reference/web).

## Related

- [Messages and reactions](./web-client-messages.md)
