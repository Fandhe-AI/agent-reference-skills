---
source: https://firebase.google.com/docs/app-hosting/logging
---

# View logs and metrics

App Hosting shows logs and metrics of Cloud Run, Cloud Build, and Cloud CDN. `console.log` in server code writes to Cloud Logging.

## Signature / Usage

```javascript
export async function GET(request) {
  console.log("Handling GET request");
  return Response.json({ message: "Hello, world!" });
}
```

In the console, a backend has an **Overview** tab (requests and error rate for seven days), a **Logs** tab (build logs and runtime logs), and a **Usage** tab (CDN bandwidth and requests, Cloud Run CPU and memory). A rollout's menu links to the Cloud Run revision details and the build log, which shows the framework output and the `runConfig` settings, and says when settings or `apphosting.yaml` are missing.

Errors from the Cloud Run instances are collected by [Error Reporting](https://cloud.google.com/error-reporting/docs/grouping-errors), which can [notify you](https://cloud.google.com/error-reporting/docs/notifications).

## Options / Props

| Call or source | Log level |
| --- | --- |
| `console.log()`, `console.info()` | INFO |
| `console.warn()`, `console.error()` | ERROR |
| Internal system messages | DEBUG |

## Notes

- On Next.js 14 and earlier, this `GET` handler is cached by default, so it does not log every request; add `export const dynamic = 'force-dynamic'` to run it each time.
- Do not write secrets or personal data to logs.
- Static rendering logs go to Cloud Build logs; server rendering logs go to Cloud Run logs.
- Source: https://firebase.google.com/docs/app-hosting/logging (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Route-based monitoring](./monitor-routes.md)
- [Cloud Audit Logs for App Hosting](./cloud-audit-logs.md)
- [Write and view logs](../functions/writing-and-viewing-logs.md)
