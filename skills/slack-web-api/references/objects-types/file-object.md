---
source: https://docs.slack.dev/reference/objects/file-object
---

# File object

Metadata for a file shared with a workspace; the fields present vary with the file type.

## Signature / Usage

```json
{
    "id": "F0A12BCDE",
    "created": 1531763342,
    "name": "tedair.gif",
    "title": "tedair.gif",
    "mimetype": "image/gif",
    "filetype": "gif",
    "pretty_type": "GIF",
    "user": "U012A3BCD",
    "size": 137531,
    "mode": "hosted",
    "is_external": false,
    "is_public": true,
    "url_private": "https://.../tedair.gif",
    "url_private_download": "https://.../tedair.gif",
    "permalink": "https://.../tedair.gif",
    "channels": [
        "C0A1BC2DE"
    ]
}
```

In a Slack Connect channel, Events API and legacy RTM payloads carry only a stub until you fetch the metadata:

```json
{
    ...
    "files": [
        {
          "id": "F12345678",
          "mode": "file_access",
          "file_access": "check_file_info",
          "created": 0,
          "timestamp": 0,
          "user": ""
        }
      ]
    ...
}
```

See [check_file_info handling](https://docs.slack.dev/apis/slack-connect#check_file_info).

## Options / Props

### Core

| Field | Type | Description |
| --- | --- | --- |
| `id` | String | File ID |
| `name` | String | File name; may be `null` |
| `title` | String | Title |
| `mimetype` | String | MIME type |
| `filetype` | String | Type; not 1-to-1 with `mimetype` |
| `pretty_type` | String | Readable type |
| `subtype` | String | Subtype |
| `mode` | String | `hosted`, `external`, `snippet` or `post` (`file_access` in a Slack Connect stub) |
| `size` | Integer | Bytes; snippets max 1 megabyte |
| `user` | String | Creating user ID |
| `created` | Unix timestamp | Creation time |
| `updated` | Unix timestamp | Last edit, Post files only |
| `timestamp` | Integer or null | Deprecated, kept for old clients |
| `state` | String or null | Current state |
| `editable` | Boolean | Stored in editable mode |
| `edit_link` | String (URL) | Edit page, posts and snippets only |
| `ai_generated` | Boolean | AI-generated |
| `bot_id` | String | Uploading bot |
| `bot_user_id` | String | Associated bot user |
| `initial_comment` | Object | Comment given at upload time; see `comments_count` for total comments |
| `reactions` | Array of reaction objects | `users` may be truncated while `count` is complete; the authenticated user is always listed if they reacted |
| `num_stars` | Integer | Star count; absent if none |
| `is_starred` | Boolean | `true` if the caller starred it, else omitted |

### Sharing, location and access

| Field | Type | Description |
| --- | --- | --- |
| `channels` | Array | Channels sharing the file |
| `groups` | Array | Private groups sharing it (only those the caller belongs to) |
| `ims` | Array | DMs sharing it (only those the caller belongs to) |
| `pinned_to` | Array | Channels where pinned |
| `permalink` | String (URL) | Page with details, comments and download |
| `is_public` | Boolean | Public |
| `public_url_shared` | Boolean | Public URL was shared |
| `is_external` | Boolean | Master copy is outside Slack and `url_private` points there |
| `external_type` | String | `""`, `gdrive`, `dropbox`, `box`, `onedrive`, `app`, `undefined`, `salesforce` |
| `external_id` | String | ID in the external system |
| `external_url` | String (URI) or null | External location |
| `access` | String | Access level |
| `file_access` | String | Access level, e.g. `check_file_info` for Slack Connect |
| `org_or_workspace_access` | String | Org or workspace access level |
| `dm_mpdm_users_with_file_access` | Array of objects | Each has `user_id`, `access` |
| `external_workspaces_with_read_access` | Array of `team_id` | Slack Connect workspaces where the file is pinned and of which the viewer is a member |
| `private_external_workspaces_with_read_access_count` | Integer | External workspaces the viewer is not in |
| `private_channels_with_file_access_count` | Integer | Private channels with access |
| `teams_shared_with` | Array of `team_id` | Teams shared with |
| `source_team` | `team_id` | Originating team |
| `user_team` | `team_id` | Creator's team |
| `has_more_shares` | Boolean | More shares not returned |
| `skipped_shares` | Boolean | Some shares skipped |
| `is_restricted_sharing_enabled` | Boolean | Restricted sharing on |
| `restriction_type` | Integer (enum: 0, 1) | `0` none, `1` DSA restricted |
| `most_recent_access_request_ts` | Integer | Latest access request |
| `last_read` | Integer | Unix time last read |

### Download URLs and previews

- `url_private` is the file content; editable-mode files also have `url_private_download`, which forces a browser download.
- For Slack-hosted files these need a header `Authorization: Bearer <token>` with a token holding at least `files:read`.
- The same header applies to `thumb_64`, `thumb_80`, `thumb_160`, `thumb_360`, `thumb_480`, `thumb_720`, `thumb_960`, `thumb_1024`.
- `url` and `url_download` are deprecated.
- Posts include a plain-text `preview`. Snippets add `preview_highlight` (HTML), `lines` and `lines_more`.

| Thumbnail field | Description |
| --- | --- |
| `thumb_64` | 64x64 URL |
| `thumb_80` | Always 80x80, padded with transparency |
| `thumb_360`, `thumb_360_w`, `thumb_360_h` | Longest side at most 360px, with dimensions |
| `thumb_360_gif` | Animated thumbnail for large animated GIFs |
| `thumb_480`, `thumb_720`, `thumb_960`, `thumb_1024` | Present depending on original size, with `_w` / `_h` dimension fields |
| `thumb_480_gif` | Animated 480px (String URI) |
| `thumb_800`, `thumb_800_w`, `thumb_800_h` | 800px |
| `thumb_pdf`, `thumb_pdf_w`, `thumb_pdf_h` | PDF thumbnail |
| `thumb_video`, `thumb_video_w`, `thumb_video_h`, `thumb_video_ts` | Video thumbnail and the frame timestamp |
| `thumb_tiny` | Inline base64 thumbnail |
| `converted_pdf` | PDF conversion URL |
| `deanimate` | Deanimated version (different from `deanimate_gif`) |
| `url_static_preview` | Static preview image |

Images may also carry `image_exif_rotation`, `original_w`, `original_h`.

### AI and skills

| Field | Type | Description |
| --- | --- | --- |
| `ai_summary` | Object | AI summary |
| `is_ai_suggested` | Boolean | Suggested by AI |
| `excluded_from_slack_ai` | Boolean | Excluded from Slack AI |
| `is_skill` | Boolean | Canvas is a Slackbot AI skill |
| `skill_description` | String | What the skill does |
| `ai_skill_example_prompts` | Array of string | Generated trigger prompts |
| `ai_skill_library_count` | Integer | Users who added it |
| `ai_skill_usage_count` | Integer | Total loads |

### Media and transcription

| Field | Type | Description |
| --- | --- | --- |
| `duration_ms` | Integer | Length in ms |
| `aac`, `acc` | String | Audio URLs (AAC, ACC) |
| `audio_wave_samples` | Array of integers | Waveform |
| `mp4`, `mp4_low` | String | Video URLs |
| `hls`, `hls_embed`, `hls_preview` | String | HLS stream URLs |
| `vtt` | String | WebVTT captions |
| `media_display_type` | String | Display mode |
| `media_progress` | Object | Playback progress |
| `is_transcription_region_supported` | Boolean | Transcription supported |
| `transcription` | Object | Audio/video transcript |
| `transcription_hl` | Object | Highlighted `lines` with `start_time_ms`, `contents` |
| `huddle_date_start`, `huddle_date_end` | Integer | Huddle times (Unix) |
| `huddle_participant_ids` | Array of `user_id` | Participants |
| `huddle_summary_id` | `summary_id` | Huddle summary |
| `huddle_transcript_file_id` | `file_id` | Transcript file |
| `huddle_transcription` | Object | `blocks`, `lines`, `date_start`, `date_end`, `channel_id`, `transcription_time_ranges` |
| `is_huddle_canvas` | Boolean | Huddle canvas |

### Canvases and templates

| Field | Type | Description |
| --- | --- | --- |
| `canvas_creator_id` | String | Creator user |
| `canvas_agent_creator_id` | String | Creating AI agent |
| `canvas_default_agent_id` | String | Default AI agent |
| `canvas_metadata` | Object | `originating_huddle_id`, `items` |
| `canvas_printing_enabled` | Boolean | Printing org pref on |
| `canvas_readtime` | Number | Estimated read time |
| `is_channel_space` | Boolean | Channel space canvas |
| `linked_channel_id` | String | Linked channel |
| `source_canvas_id` | `file_id` | Original of a duplicate |
| `team_pref_version_history_enabled` | Boolean or null | Version history pref |
| `title_blocks` | Array of `rich_text_title_block` | Structured title |
| `canvas_template_mode` | Enum | `draft`, `published`, `sales_draft`, `sales_published`, `solutions_published` |
| `is_global_template` | Boolean | Global template |
| `is_org_visible` | Boolean | Visible to org |
| `template_conversion_ts` | Integer or null | Conversion time |
| `template_converter_id` | `user_id` or null | Converter |
| `template_name`, `template_title`, `template_description`, `template_icon`, `template_locale` | String | Template metadata |

### Editing

| Field | Type | Description |
| --- | --- | --- |
| `editor` | `user_id` or null | Current editor |
| `last_editor` | `user_id` or null | Last editor |
| `editors` | Array of string | Canvas editor IDs |
| `editors_count` | Integer or null | Editor count |
| `edit_timestamp` | Integer or null | Last edit time |
| `is_locked` | Boolean | Locked |
| `can_toggle_canvas_lock` | Boolean or null | Viewer may lock/unlock |
| `non_owner_editable` | Boolean or null | Non-owners may edit |
| `show_badge` | Boolean | Show editor badge |

### Email files

| Field | Type | Description |
| --- | --- | --- |
| `from`, `cc` | Array of `email_address` | Senders, CC |
| `to` | Array of `email_address` | Each has `address`, `name`, `original`, `slack_user_id` |
| `subject` | String | Subject |
| `headers` | Object | Raw headers |
| `simplified_html` | String | Simplified body HTML |
| `attachments` | Array of object | `filename`, `size`, `mimetype`, `url`, `slack_file_id`, etc. |
| `inline_attachment_count`, `original_attachment_count` | Integer | Attachment counts |
| `email_security` | Object | `has_valid_dmarc` |
| `meeting_metadata` | Object | Calendar invite data: `meeting_object_id`, `meeting_provider`, `title`, `description`, etc. |
| `office_pdf` | String | Office-to-PDF URL |
| `sent_to_self` | Boolean | Sent to own address |

### Lifecycle

| Field | Type | Description |
| --- | --- | --- |
| `date_delete` | Integer | Deletion time |
| `is_archived`, `is_deleted`, `is_tombstoned` | Boolean | State flags |
| `is_legally_held` | Boolean | Legal hold |
| `is_hidden_by_limit` | Integer | Hidden by a limit |
| `migrated_id` | String | ID after migration |
| `update_notification` | Integer or null | Update notification time |

### Lists, saved items and text content

| Field | Type | Description |
| --- | --- | --- |
| `list_metadata` | Object | List schema (`schema[].name`), views (`views[].name`) and subtask schema |
| `list_records` | Array of `list_record` | Rows |
| `list_limits` | Object | Current counts and limits for items, columns, views, archived items; `todo_completed`, `todo_due_date`, `todo_assignee` columns are excluded from `column_count` |
| `list_csv_download_url` | String | CSV download |
| `list_template_mode` | Ref (`template_status`) | Template publication status |
| `list_template_type` | Ref (`template_type`) | Template type |
| `list_template_localization_status` | String | Localization status |
| `todos` | Ref (`list_todo_message_attachment`) | Todo attachment data |
| `actions` | Array of object | `ts`, `event_type` |
| `favorites` | Array of object | `collection_id`, `collection_name`, `position` |
| `pinned_info` | Object | Pin details |
| `saved` | Object | Saved message reference |
| `contents`, `formatted`, `plain_text` | String | File text |
| `contents_extracts` | Array of string | Extracts |
| `contents_highlight`, `alt_text_highlights` | String | Search highlighting |
| `file_contents_hl` | Object | Highlighted `lines` |
| `has_more` | Boolean | More content available |
| `preview_is_truncated` | Boolean | Preview cut off |
| `preview_plain_text` | String | Text preview |
| `alt_txt` | String | Image alt text |
| `annotation_count` | Integer | Annotations |
| `path_to_root` | Array of string | Hierarchy path |

### Integrations

| Field | Type | Description |
| --- | --- | --- |
| `app_id`, `app_name` | String | Associated app |
| `app_provides_file_work_objects` | Boolean | App supplies file work objects |
| `entity_id` | String | Work object entity |
| `full_size_preview_supported` | Boolean | Full-size preview in work objects |
| `embedded_file_ids` | Array of string | Embedded files |
| `is_salesforce_file` | Boolean | Salesforce file |
| `product_icon` | Object | Render icon |
| `quip_thread_id` | String | Quip thread |

### `filetype` values (not exhaustive)

`auto`, `text`, `ai`, `apk`, `applescript`, `binary`, `bmp`, `boxnote`, `c`, `csharp`, `cpp`, `css`, `csv`, `clojure`, `coffeescript`, `cfm`, `d`, `dart`, `diff`, `doc`, `docx`, `dockerfile`, `dotx`, `eml`, `eps`, `epub`, `erlang`, `fla`, `flv`, `fsharp`, `fortran`, `gdoc`, `gdraw`, `gif`, `go`, `gpres`, `groovy`, `gsheet`, `gzip`, `html`, `handlebars`, `haskell`, `haxe`, `indd`, `java`, `javascript`, `jpg`, `json`, `keynote`, `kotlin`, `latex`, `lisp`, `lua`, `m4a`, `markdown`, `matlab`, `mhtml`, `mkv`, `mov`, `mp3`, `mp4`, `mpg`, `mumps`, `numbers`, `nzb`, `objc`, `ocaml`, `odg`, `odi`, `odp`, `ods`, `odt`, `ogg`, `ogv`, `pages`, `pascal`, `pdf`, `perl`, `php`, `pig`, `png`, `post`, `powershell`, `ppt`, `pptx`, `psd`, `puppet`, `python`, `qtz`, `r`, `rtf`, `ruby`, `rust`, `sql`, `sass`, `scala`, `scheme`, `sketch`, `shell`, `smalltalk`, `svg`, `swf`, `swift`, `tar`, `tiff`, `tsv`, `vb`, `vbscript`, `vcard`, `velocity`, `verilog`, `wav`, `webm`, `wmv`, `xls`, `xlsx`, `xlsb`, `xlsm`, `xltx`, `xml`, `yaml`, `zip`

## Notes

- Security: a URL in `url_private` is not necessarily Slack-hosted. For remote files Slack returns the app's `external_url` there. Send the token only to a Slack file host, and verify every URL per [Downloading files](https://docs.slack.dev/messaging/working-with-files#download).
- Authentication is required to retrieve file URLs.
- The source's type list describes `mp3` as "mp4".

## Related

- [Working with files](https://docs.slack.dev/messaging/working-with-files)
- [Slack Connect](https://docs.slack.dev/apis/slack-connect)
