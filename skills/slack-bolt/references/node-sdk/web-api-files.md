---
source: https://docs.slack.dev/tools/node-slack-sdk/web-api
---

# File uploads with filesUploadV2

`WebClient#filesUploadV2()` wraps the current multi-step upload flow and replaces `files.upload`.

## Signature / Usage

One file (excerpt: `web` is a `WebClient` created elsewhere, and the call runs where `await` is allowed):

```javascript
const result = await web.filesUploadV2({
  channel_id: 'C0123456789',
  initial_comment: 'Here is the new company logo!',
  file: './path/to/logo.png',
  filename: 'logo.png',
});

console.log('File uploaded:', result.files);
```

Several files in one thread (excerpt: same `web` client):

```javascript
const result = await web.filesUploadV2({
  channel_id: 'C0123456789',
  thread_ts: '1223313423434.131321',
  initial_comment: 'Here are the new company assets!',
  file_uploads: [
    {
      file: './path/to/logo.png',
      filename: 'logo.png',
    },
    {
      file: './path/to/logo-sm.png',
      filename: 'logo-sm.png',
    },
  ],
});
```

## Options / Props

| Argument | Description |
| --- | --- |
| `file` | File path, `Buffer` or `ReadStream`; required if `content` is omitted |
| `content` | File contents as a string; required if `file` is omitted |
| `filename` | File name |
| `channel_id` | Destination channel (one only); without it the file is not shared and stays private to the token holder |
| `initial_comment` | Message text; without it no message accompanies the file |
| `blocks` | Block Kit message used instead of `initial_comment` |
| `thread_ts` | Post into a thread |
| `file_uploads` | Array of files |
| `alt_txt` | Image description for screen readers |
| `filetype` | Ignored with a warning; give the type through the `filename` extension |
| `snippet_type` | Snippet syntax, e.g. `python` |
| `title` | File title |
| `icon_emoji`, `icon_url`, `username` | Passed to `files.completeUploadExternal`; need the `chat:write.customize` scope |

## Notes

- Needs the `files:write` scope; sharing into a channel also requires the app to be a member (`not_in_channel` otherwise).
- `result.files` is an array of `files.completeUploadExternal` responses; the file objects are in `result.files[i].files`. Files shared to a channel are marked public.
- `filesUploadV2` arrived in `@slack/web-api` v6.8.0 (the v8 migration guide says v6.7).
- Manual equivalent: `files.getUploadURLExternal()`, HTTP POST each file to the returned URL, `files.completeUploadExternal()`, then `files.info()` if full metadata is needed.
- Migrating from `files.upload`: rename the call, replace `channels` with a single `channel_id`, and read `result.files[i].files` instead of `result.file`.
- `files.upload` was scheduled for sunset on 2025-11-12, a date now past, and is removed from web-api v8.
- The source `ReadStream` sample declares `filename` but reads `fileName`; keep the two consistent in your code.
- The source mentions the parameter `files_uploads` in prose; its code sample uses `file_uploads`.
- Corrected from the official docs: the source calls `result.files` an array of shared files, but the [SDK source](https://github.com/slackapi/node-slack-sdk/blob/main/packages/web-api/src/WebClient.ts) returns one completion response per upload group.
- Corrected from the official docs: the source lists `filetype` as a file attribute; the [SDK source](https://github.com/slackapi/node-slack-sdk/blob/main/packages/web-api/src/file-upload.ts) warns that it is no longer supported.

## Related

- [WebClient](./web-api.md)
- [Migration](./migration.md)
