# Teams Meetings

The Teams meeting pipeline ingests Microsoft Graph meeting events, fetches transcripts first (falling back to recording download plus STT), stores durable job state and sends the summary to Microsoft Teams (v1.0: the `notion` and `linear` settings are read but not delivered yet; the plugin's gateway runtime builds the pipeline with the Teams sender only).

## Signature / Usage

```bash
# ~/.hermes/.env
MSGRAPH_TENANT_ID=<tenant-id>
MSGRAPH_CLIENT_ID=<client-id>
MSGRAPH_CLIENT_SECRET=<client-secret>
MSGRAPH_WEBHOOK_ENABLED=true
MSGRAPH_WEBHOOK_PORT=8646
MSGRAPH_WEBHOOK_CLIENT_STATE=<random-shared-secret>
MSGRAPH_WEBHOOK_ACCEPTED_RESOURCES=communications/onlineMeetings
```

```bash
hermes plugins install teams-pipeline --enable
hermes teams-pipeline subscribe \
  --resource communications/onlineMeetings/getAllTranscripts \
  --notification-url https://ops.example.com/msgraph/webhook \
  --client-state "$MSGRAPH_WEBHOOK_CLIENT_STATE"
hermes teams-pipeline validate
```

## Options / Props

`platforms.teams.extra.meeting_pipeline`:

| Key | Example | Description |
|-----|---------|-------------|
| `transcript_min_chars` | `80` | Minimum usable transcript length |
| `transcript_required` | `false` | Require a transcript |
| `transcription_fallback` | `true` | Fall back to recording + STT |
| `ffmpeg_extract_audio` | `true` | Extract audio with ffmpeg |
| `notion.enabled` / `linear.enabled` | `false` | Summary sinks |

Teams delivery (`platforms.teams.extra`): `delivery_mode` (`graph` with `chat_id`, or `team_id` + `channel_id`, or `team_id` + `home_channel`; or `incoming_webhook` with `incoming_webhook_url`).

CLI subcommands: `hermes teams-pipeline validate | list | subscribe | subscriptions | maintain-subscriptions | token-health`.

## Notes

- Graph subscriptions expire after 72 hours and are not auto-renewed: schedule `hermes teams-pipeline maintain-subscriptions` (Hermes cron, systemd timer or crontab) before going live.
- The pipeline ships as the official `teams-pipeline` catalog plugin (opt-in, not installed by default; https://github.com/NousResearch/hermes-official-plugins/tree/main/teams-pipeline). It registers the `teams-pipeline` CLI and binds to the core `msgraph_webhook` adapter. Agents that had the formerly bundled `teams_pipeline` plugin enabled get the catalog plugin installed automatically by `hermes update` (or on the next start); `teams_pipeline` still works as an alias in `plugins.enabled` / `plugins.disabled`.
- The plugin binds in-process, so it needs `plugins.isolation: in_process` (default). Under `plugins.isolation: host` it does not load: notifications are acknowledged but not processed and `hermes teams-pipeline` is unavailable.
- `hermes teams-pipeline run <job-id>` re-fetches and re-summarizes a stored job without any sink. The plugin's tests run against stand-ins; no real Microsoft 365 tenant has been exercised.
- Needs a public HTTPS URL for Graph, Graph application credentials, and `ffmpeg` for recording fallback. Non-loopback listener binds require `allowed_source_cidrs`.
- Bind host is config-only (`extra.host`); there is no `MSGRAPH_WEBHOOK_HOST` env var.
- Source: https://hermesagent.com/docs/user-guide/messaging/teams-meetings (pinned to v1.0.2, retrieved 2026-12-12)

## Related

- [Microsoft Teams](./teams.md)
- [Microsoft Graph Webhook Listener](./msgraph-webhook.md)
