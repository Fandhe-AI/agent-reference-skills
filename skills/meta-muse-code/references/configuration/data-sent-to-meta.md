---
source: https://dev.meta.ai/docs/muse-code/configuration
---

# Control what Muse Code sends to Meta

Besides its model requests, Muse Code can send data to Meta through web search, telemetry and feedback reports. Each one has a setting in `settings.json`.

## Signature / Usage

```json
{
  "schema_version": 1,
  "tools": {
    "web_search": { "mode": "off" },
    "web_fetch": { "enabled": false }
  },
  "telemetry": { "enabled": false },
  "tui": { "feedback_enabled": false },
  "contributor_mode_enabled": false
}
```

## Options / Props

| Feature | Setting | Default | To turn it off |
|---------|---------|---------|----------------|
| Web search | `tools.web_search.mode` | `"client"` | `"off"` |
| Web fetch | `tools.web_fetch.enabled` | `true` | `false` |
| Telemetry | `telemetry.enabled` | On | `false` |
| `/feedback` and `/bug` | `tui.feedback_enabled` | `true` | `false` |
| Contributor mode | `contributor_mode_enabled` | On for subscriptions | `false` |

## Notes

- **Web search** has three modes:
  - `client`, the default: Muse Code sends each search query to Meta's Muse Code search service, separately from the model request.
  - `hosted`: the search runs inside the model request on Meta Model API.
  - `off`: no web search. This also turns off web fetch.
- You can also cycle the mode in `/settings` under **Web search**, or set `MUSE_WEB_SEARCH_MODE` to `client`, `hosted` or `off` for one run. A session keeps the mode it started with, so a change applies to new sessions.
- **Web fetch** lets the model read web pages. Turn it off in `/settings` under **Web fetch**, or with `tools.web_fetch.enabled`. To remove both web search and web fetch for one run, set `MUSE_ENABLE_WEB_TOOLS=0`.
- **Telemetry** sends usage events to Meta. You can't turn it off in `/settings`, so set `telemetry.enabled` to `false` in the file.
- **Feedback reports** from `/feedback` and `/bug` list what they'll include before anything is sent. Nothing leaves your computer until you confirm. Bug and bad-result reports can attach a redacted record of the whole session. Set `tui.feedback_enabled` to `false` to turn off both commands.
- If `settings.json` is missing, Muse Code uses the defaults, so web search, web fetch and telemetry are on. Put the file on every computer and CI runner that should run with them off.
- Source: https://dev.meta.ai/docs/muse-code/configuration (retrieved 2026-12-07)

## Related

- [Settings file](./settings-file.md)
