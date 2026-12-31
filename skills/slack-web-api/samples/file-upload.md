---
source:
  - https://docs.slack.dev/messaging/working-with-files
  - https://docs.slack.dev/reference/methods/files.completeUploadExternal
  - https://docs.slack.dev/tools/python-slack-sdk/web
---

# Upload a file with the external upload flow

Get an upload URL, POST the bytes to it, then complete the upload to share the file in a channel.

Step 1, request a URL, from <https://docs.slack.dev/messaging/working-with-files>:

Adapted (not in the official docs): the token is replaced with `$SLACK_BOT_TOKEN` in double quotes.

```bash
curl --location 'https://slack.com/api/files.getUploadURLExternal' \
--header "Authorization: Bearer $SLACK_BOT_TOKEN" \
--form 'filename="hello.txt"' \
--form 'length="12"'
```

```json
{
    "ok": true,
    "upload_url": "https://files.slack.com/upload/v1/abcdefghi",
    "file_id": "F012AB3CDE4"
}
```

Step 2, POST the content to the returned `upload_url`, from the same page:

Adapted (not in the official docs): the Postman-only file reference in `--data-binary` is replaced with a local `hello.txt`.

```bash
curl --location 'https://files.slack.com/upload/v1/abcdefghi' \
--header 'Content-Type: application/octet-stream' \
--data-binary '@hello.txt'
```

Step 3, complete the upload, from the same page:

Adapted (not in the official docs): the token is replaced with `$SLACK_BOT_TOKEN` in double quotes.

```bash
curl --location 'https://slack.com/api/files.completeUploadExternal' \
--header "Authorization: Bearer $SLACK_BOT_TOKEN" \
--form 'files="[{\"title\":\"Hello file\", \"id\":\"F012AB3CDE4\"}]"' \
--form 'channel_id="C0123AB4CDE"' \
--form 'initial_comment="Hello file"'
```

One-call Python SDK upload (excerpt, client setup omitted), from <https://docs.slack.dev/tools/python-slack-sdk/web>:

```python
response = client.files_upload_v2(
    file="test.pdf",
    title="Test upload",
    channel="C3UKJTQAC",
    initial_comment="Here is the latest version of the file!",
)
```

## Notes

- Fixed in step 2: the official command points at a `postman-cloud:///` file, which does not work outside Postman.
- `length` is the file size in bytes. Use the `upload_url` and `file_id` returned by step 1 in steps 2 and 3.
- Check each step before the next: `ok` in the step 1 response, HTTP 200 from step 2, then `ok` in the step 3 response.
- Uploading needs `files:write`. The app's bot user needs to be in the channel.
- Without `channel_id` the file stays private. If step 3 is never called the upload is discarded, and step 3 can be called only once.
