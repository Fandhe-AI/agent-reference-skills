---
source:
  - https://docs.slack.dev/reference/slack-status-api
  - https://docs.slack.dev/apis
---

# Slack Status API

Unauthenticated endpoints reporting incidents, outages and maintenance of the Slack service.

## Signature / Usage

```bash
curl https://slack-status.com/api/v2.0.0/current
curl https://slack-status.com/api/v2.0.0/history
```

```json
{
"status":"ok",
"active_incidents": [],
"date_created":"2018-09-07T18:34:15-07:00",
"date_updated":"2018-09-07T18:34:15-07:00"
}
```

## Options / Props

| Endpoint | Returns |
| --- | --- |
| `/api/v2.0.0/current` | `status` and all `active_incidents` |
| `/api/v2.0.0/history` | List of past issues |
| `/api/v1.0.0/current`, `/api/current` | One incident only (version 1.0.0 is the default when no version is given) |

| Incident field | Description |
| --- | --- |
| `id` | Issue ID |
| `date_created`, `date_updated` | Start and latest update of the response or maintenance |
| `title` | Short description |
| `type` | `incident`, `notice` or `outage` |
| `status` | `ok`, `active`, `resolved`; maintenance may be `scheduled`, `completed`, `cancelled` |
| `url` | Web page for the incident |
| `services` | Affected services |
| `notes` | Updates (`date_created`, `body`) |

| `services` values | Listed for |
| --- | --- |
| `Login/SSO`, `Messaging`, `Notifications`, `Search`, `Workspace/Org Administration`, `Files`, `Huddles`, `Apps/Integrations/APIs`, `Workflows` | `current` and `history` |
| `Canvases`, `Connectivity` | `current` only |
| `Connections`, `Posts/Files`, `Calls`, `Link Previews` | `history` only (current and past names) |

## Notes

- Use `v2.0.0`. Poll `current` at most about once a minute.
- Version 1.0.0 shows the most urgent active incident, else one updated within the last hour, else the short `ok` response. The source also states this under its 2.0.0 section.
- Filter on `services` to react only to features the app depends on.
- Atom and RSS feeds: `https://slack-status.com/feed/atom` and `https://slack-status.com/feed/rss`. A reader outside Slack is safer during outages; many poll only a few times an hour, so shorten the interval if you need fast notice.

## Related

- [Web API basics](./web-api.md)
