---
source: https://docs.cloud.google.com/apigee/docs/api-platform/debug/offline-trace
---

# Offline Debug

The Offline Debug tool lets you view and analyze debug sessions that were previously downloaded from the **Debug** view in the Proxy Editor. A saved session is a "recording" of a debug session, useful when troubleshooting needs further analysis. This page applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately).

Data residency: send the Apigee API requests on this page to `https://REGIONAL_ENDPOINT/v1/...` instead of `https://apigee.googleapis.com/v1/...`, where `REGIONAL_ENDPOINT` is `CONTROL_PLANE_LOCATION-apigee.googleapis.com` (data residency at rest only) or `apigee.CONTROL_PLANE_LOCATION.rep.googleapis.com` (advanced data residency); see drz-concepts.md in the `apigee-provisioning` category.

## Signature / Usage

View the IDs of all transactions for the current debug session through the API (the UI **Download** button in the Debug view produces the file that Offline Debug opens):

```bash
curl -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     https://apigee.googleapis.com/v1/organizations/ORG/environments/ENV/apis/PROXY/revisions/REV/debugsessions/SESSION_ID/data
```

To view downloaded debug data:

1. In the Google Cloud console, go to **Apigee > Proxy development > Offline Debug**.
2. Click **Open Debug Session**, select a previously downloaded debug session file in JSON format, and click **Open**.
3. Click a transaction row in the **Transactions** panel to display it in the **Transaction Map**.

## Options / Props

| Item | Detail |
|------|--------|
| Download file name | `debug-{session ID}.json` when downloaded from the Proxy Editor **Debug** view; you can rename the file |
| File format | JSON |
| UI | Similar to the **Debug** view in the Proxy Editor; explore the session as you would a newly created one |

## Notes

- Adapted from the official docs: the source shows only `apigee.googleapis.com`; organizations created with data residency use the regional endpoints given in https://docs.cloud.google.com/apigee/docs/api-platform/get-started/drz-concepts (retrieved 2026-11-30).
- Saved debug sessions on Apigee are available for only 24 hours, so download before then (see [debug-sessions.md](./debug-sessions.md)).
- The source also shows the Console steps with screenshots.
- Snippet taken from https://docs.cloud.google.com/apigee/docs/api-platform/debug/trace (the `curl` block that the source introduces with "To view the IDs of all transactions for the current debug session using the Apigee API").
- The API and UI downloads differ: the source says the UI download "Includes all transactions in the entire session", stores them in a `Messages` array and includes session metadata, while "You cannot use the Apigee API to view an entire sessions' data at one time; you can only use the API to view individual transaction data" (https://docs.cloud.google.com/apigee/docs/api-platform/debug/trace). Metadata is not included in API downloads (see [debug-sessions.md](./debug-sessions.md)).
- Suspected error left as written: the call sends `GET` to `.../debugsessions/SESSION_ID/data`; the Apigee v1 Discovery document defines only `DELETE` on that path (`debugsessions.deleteData`) and `GET` on `.../debugsessions/SESSION_ID/data/DATA_ID` (`debugsessions.data.get`).
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/debug/offline-trace (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [debug-sessions.md](./debug-sessions.md)
- [debug-overview.md](./debug-overview.md)
