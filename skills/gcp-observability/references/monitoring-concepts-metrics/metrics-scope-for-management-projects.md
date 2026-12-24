---
source: https://docs.cloud.google.com/monitoring/settings/metrics-scope-for-management-projects
---

# Metrics scopes for management projects

Preview ("Pre-GA Offerings Terms"; might have limited support). Google Cloud Observability automatically synchronizes the metrics scope of a management project with its member projects, while metrics scope quota is available. This doesn't apply to an App Hub host project with attached service projects; for that see [multiple-projects.md](./multiple-projects.md).

## Signature / Usage

The source shows console steps only. To see which projects a metrics scope contains from the command line:

Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/beta/monitoring/metrics-scopes/describe:

```bash
gcloud beta monitoring metrics-scopes describe MY-METRICS-SCOPE-PROJECT-ID
```

### Console steps (summary)

In Monitoring **Settings**, select the management project and open **Metric Scope**. The **Metric Scope quota** pane shows the usage and limit, and has **Request quota increase**. The **Google Cloud Projects** pane has **Add projects** and **Remove project**.

## Options / Props

### Management project types

| Boundary | Management project | Member projects |
|---|---|---|
| Folder-level (app-enabled folder) | Created automatically in the folder when you enable it for application management | All descendant projects of the folder; membership follows projects that are added, moved or removed |
| Tag-based | An existing project that you designate, or one that Resource Manager creates, for the capability configuration type `APP_MANAGEMENT` | Projects in the folder or organization with a matching resource tag, bound or inherited from a parent folder |
| Single-project | The project itself | None; nothing is synchronized |

### Quota

| Item | Value |
|---|---|
| Default metrics scope quota | 375 projects: the management project and up to 374 member projects |
| Maximum with a quota increase | 3,500 projects per metrics scope; more than 375 might cause performance issues |
| Quota name | "Monitored Projects / Monitoring Metrics Scope" (Cloud Monitoring API) |

### Required roles

| Role or permission | Granted on |
|---|---|
| Monitoring Metrics Scopes Admin (`roles/monitoring.metricsScopesAdmin`) | The management project and each project to add or remove |
| `cloudasset.assets.searchAllResources`, for example through Cloud Asset Viewer (`roles/cloudasset.viewer`) | The folder, to add projects in the console when the parent of the management project is a folder |

## Notes

- If there are more member projects than the quota allows, projects are added until the quota is exhausted. The metric data of the remaining projects isn't available from the management project. Request a quota increase or remove projects from the scope.
- If you designate an existing project for a tag-based boundary, only member projects are added or removed; projects already in its metrics scope aren't affected.
- Only member projects of the management project can be added to its metrics scope. Changes take about 60 seconds to propagate; wait at least 60 seconds before you create a chart or alerting policy.
- A project that you remove from the metrics scope isn't added back automatically, even when quota is available.
- Removing a project doesn't change the configuration of charts, dashboards, alerting policies, uptime checks or groups, but the time series that they display or monitor might change.
- Source inconsistency: the page says that when quota becomes available the background task "automatically updates those scopes. You don't need to make any manual changes", but a later note says that if the request to add a member project fails, Google Cloud Observability "won't issue a retry, even when quota becomes available". After a quota increase, check the metrics scope and add missing projects manually.
- Source: https://docs.cloud.google.com/monitoring/settings/metrics-scope-for-management-projects (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/monitoring/docs/release-notes (December 4, 2026 entry; retrieved 2026-12-24)

## Related

- [settings.md](./settings.md)
- [multiple-projects.md](./multiple-projects.md)
- [access-control.md](./access-control.md)
