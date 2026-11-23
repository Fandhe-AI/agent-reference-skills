---
source: https://docs.cloud.google.com/gemini-enterprise-cx/insights
---

# Customer Experience Insights overview

Customer Experience Insights (CX Insights) helps users detect and visualize patterns in their contact center data. You import raw contact center interaction data and run machine learning analytics on it. CX Insights integrates with the other Gemini Enterprise for Customer Experience products, so you can import conversations from Conversational Agents and Agent Assist.

## Signature / Usage

### What you can do with imported data

- Run machine learning analytics to gain additional information such as agent and caller sentiment, entity identification, and call topics.
- Automatically identify interesting interactions in need of further review.
- Review a conversation with audio playback, transcript synchronization, and analytics annotations.
- Export your data to BigQuery for custom analysis or visualization in Looker.

### Check API access

This checks that your credentials can reach the Contact Center AI Insights API (`contactcenterinsights.googleapis.com`) with the first call shown on the setup page. A `200` does not show that any conversation was imported, because `fields=nextPageToken` leaves conversations out of the response and the example prints only the status:

Not in the official docs: the REST examples on this page use the `contactcenterinsights.googleapis.com` host, which serves the resource location `us-central1` (regionalization page: "For historical reasons, Customer Experience Insights uses the resource location ID `us-central1` for the global endpoint, instead of `global` which is used by newer APIs."). For another region, change both the host to `LOCATION_ID-contactcenterinsights.googleapis.com` and the `LOCATION_ID` in the path ("You need to change both the host of the URL and the resource location to use the regional instance."); see regionalization.md in insights-quality-export-access. In this page's example the placeholder is `LOCATION`: for the global endpoint, keep the host as is and use `us-central1` as `LOCATION`; for a regional instance, change both the host to `LOCATION-contactcenterinsights.googleapis.com` and the `LOCATION` in the path.

Adapted (not in the official docs): run this in the same shell as the setup page's `gcloud auth application-default login` (before-you-begin.md), or set the same `CLOUDSDK_CONFIG` first; otherwise it reads the default ADC path and can pass with another account. The token step uses the ADC file in `${CLOUDSDK_CONFIG:-$HOME/.config/gcloud}` through `GOOGLE_APPLICATION_CREDENTIALS` (gcloud help: ADC can be set "by setting the GOOGLE_APPLICATION_CREDENTIALS environment variable"), so an inherited value does not win; the request asks for one row and only `nextPageToken` (`pageSize=1`, `fields=nextPageToken`), so a successful response holds no conversation data even if a forced kill leaves the temporary file; the command prints the HTTP status, keeps the response body in that file (`mktemp`), prints it only when the status is not `200` (the error body), and deletes it, also on an interrupt (`trap`); the check succeeds only if curl exits 0 and the status is `200`, and curl runs as an `if` condition, so `set -e` does not skip that output. The access token is read into `TOKEN` with gcloud logging off (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; the command runs in a subshell that starts with `set +x`, so a shell trace (`set -x`) does not print the token and `TOKEN` does not stay in your shell. `set +a; unset TOKEN;` comes next, so the new token is not exported to curl's environment even if the calling shell has `allexport` (`set -a`) on or has already exported `TOKEN`. The subshell exits non-zero unless the status is `200`. `-q` (the first argument) makes curl skip `.curlrc`, so a `trace` or `trace-ascii` set there cannot record the credential headers.

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(GOOGLE_APPLICATION_CREDENTIALS="${CLOUDSDK_CONFIG:-$HOME/.config/gcloud}/application_default_credentials.json" CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth application-default print-access-token) && [ -n "$TOKEN" ] &&
B=$(mktemp) && { trap 'rm -f "$B"' EXIT; trap 'rm -f "$B"; exit 130' INT TERM
if code=$(curl -q -sS -o "$B" -w '%{http_code}' -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") "https://contactcenterinsights.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/conversations?pageSize=1&fields=nextPageToken"); then rc=0; else rc=$?; fi
echo "$code"; ok=0; [ "$rc" = 0 ] && [ "$code" = 200 ] && ok=1; [ "$code" = 200 ] || cat "$B"; rm -f "$B"; [ "$ok" = 1 ]; } )
```

Not in the official docs: with user credentials from ADC, if the request needs a quota project, add the header `X-Goog-User-Project: PROJECT_ID`, and the caller needs `serviceusage.services.use` on that project; the set-quota-project page says "You can specify the quota project in a REST request using the `x-goog-user-project` header. The principal making the request must have the required permissions on the quota project.", and the Service Usage Consumer role (`roles/serviceusage.serviceUsageConsumer`) "contains the `serviceusage.services.use` permission". The gcloud 593.0.0 help for `gcloud auth application-default print-access-token` says that with such tools "you may need to provide a quota project in the "X-Goog-User-Project" header"; `gcloud auth application-default set-quota-project PROJECT_ID` stores it for the client libraries only ("The quota project defined in the ADC will be used by the Google client libraries."). On any status other than `200` the check prints the error body, so you can read whether it reports a missing quota project or missing permissions.

## Notes

- Adapted from the official docs: the gcloud logging settings are our addition, not from the official docs. Measured only on gcloud 593.0.0: with `log_http=false`, `gcloud auth print-access-token` and its `application-default` form wrote the token to the gcloud log file; with `CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true`, no log file was written.
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth application-default print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). The subshell with `set +x` keeps the token out of `set -x` / `bash -x` traces. `set +a` turns off allexport (GNU bash 5.3 manual, `set -a`: "Each variable or function that is created or modified is given the export attribute and marked for export to the environment of subsequent commands."; zsh 5.9 `zshoptions`, `ALL_EXPORT (-a, ksh: -a)`: "All parameters subsequently defined are automatically exported."), and `unset TOKEN` (bash: "For each name, remove the corresponding variable or function.") drops a `TOKEN` inherited by the subshell together with its export attribute, so the token assigned next is not in curl's environment. The check uses `-o` with a temporary file instead of `--fail-with-body`, so the body is shown only on a failure. `-q` is placed first (`man curl` 8.7.1, `-q, --disable`: "If used as the first parameter on the command line, the curlrc config file is not read or used."), because a `trace` / `trace-ascii` in `.curlrc` ("Enables a full trace dump of all incoming and outgoing data") would write the `Authorization` header to a file.
- Source: https://docs.cloud.google.com/docs/quotas/set-quota-project (retrieved 2026-11-22; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/insights (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the check prints the HTTP status and shows the response body only on a failure, as on before-you-begin.md.
- Adapted from the official docs: the check adds `pageSize=1` and `fields=nextPageToken`, so a successful response holds no conversation data (Discovery fields and reasons are on before-you-begin.md). This URL was not sent to the live API.
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-cx/insights/before-you-begin (the overview page itself has no code). Replace `PROJECT_ID` and `LOCATION`; run `gcloud auth application-default login` first (see before-you-begin.md).
- The product was formerly named Contact Center AI Insights; the API is still `contactcenterinsights.googleapis.com` (https://docs.cloud.google.com/gemini-enterprise-agent-platform/vertex-ai-name-changes, retrieved 2026-11-21).
- The overview page links to Get started, Tutorials, Features, Concepts and How-to guides; those pages are covered by other pages in this skill or are outside this category.

## Related

- [before-you-begin.md](./before-you-begin.md)
- [conversation-data-format.md](./conversation-data-format.md)
- [ingest-conversations-api.md](./ingest-conversations-api.md)
- [create-analyze-conversation-api.md](./create-analyze-conversation-api.md)
