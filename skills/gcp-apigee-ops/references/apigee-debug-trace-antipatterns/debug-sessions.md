---
source: https://docs.cloud.google.com/apigee/docs/api-platform/debug/trace
---

# Using Debug sessions

How to create, filter, view, download and delete debug sessions with the Apigee UI and the Apigee API. This page applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately). The Debug tool is available in the Apigee UI; some debug actions can also be performed using the API.

Data residency: send the Apigee API requests on this page to `https://REGIONAL_ENDPOINT/v1/...` instead of `https://apigee.googleapis.com/v1/...`, where `REGIONAL_ENDPOINT` is `CONTROL_PLANE_LOCATION-apigee.googleapis.com` (data residency at rest only) or `apigee.CONTROL_PLANE_LOCATION.rep.googleapis.com` (advanced data residency); see drz-concepts.md in the `apigee-provisioning` category.

## Signature / Usage

`TOKEN` in the commands on this page is your OAuth 2.0 access token; set it with `TOKEN="$(gcloud auth print-access-token)"`, which stores the token without printing it.

### Create a debug session (API)

Issue a `POST` to the following resource:

```text
https://apigee.googleapis.com/v1/organizations/$ORG/environments/$ENV/apis/$API/revisions/$REV/debugsessions
```

```bash
curl "https://apigee.googleapis.com/v1/organizations/ORG/environments/ENV/apis/PROXY/revisions/REV/debugsessions" \
      -X POST \
      -H "Authorization: Bearer $TOKEN"
```

Example response:

```json
{
      "name":"56382416-c4ed-4242-6381-591bbf2788cf",
      "validity":300,
      "count":10,
      "tracesize":5120,
      "timeout":"600"
    }
```

### Set the session length (API)

Payload shape (pass `timeout` in the request body or as a query parameter; the body wins if both are given):

```text
{
      "timeout":"debug_session_length_in_seconds"
    }
```

Adapted (not in the official docs): the URL's opening quote and the line continuation were missing in the source command.

```bash
curl "https://apigee.googleapis.com/v1/organizations/ORG/environments/ENV/apis/PROXY/revisions/REV/debugsessions" \
      -X "POST" \
      -H "Authorization: Bearer $TOKEN" \
      -d ' {
        "timeout":"42"
      } '
```

### Filter a debug session (API)

Adapted (not in the official docs): added line continuations and quoted the string literals with `\"` because the single quotes inside the single-quoted `-d` body ended the shell string.

```bash
curl -H "Authorization: Bearer $TOKEN" -X "POST" \
  "https://apigee.googleapis.com/v1/organizations/ORG/environments/ENV/apis/PROXY/revisions/REV/debugsessions" \
  -d ' {
    "filter":"(request.header.A == \"42\" && request.header.B == \"43\") || fault.code == \"jsonparser.ExpectedEOF\""
  } '
```

Example filter expressions (Apigee condition syntax):

```text
# Response codes:
  response.status.code <= 599
  response.status.code >=301 && response.status.code <=420

# Requests/responses:
  request.verb == "GET"
  request.header.A == 'B' || request.queryparam.X == 'Y'

# Query parameters:
  request.queryparam.myparam == 'fish'
  (request.queryparam.param1 == 'X' || request.queryparam.param2 == 'Y') && request.queryparam.param3 == 'Z'

# Faults:
  fault.code != 'messaging.runtime.RouteFailed'
  fault.name == 'IPDeniedAccess'
```

### View sessions and transactions (API)

```bash
curl "https://apigee.googleapis.com/v1/organizations/myorg/environments/test/apis/helloworld/revisions/1/debugsessions" \
-X GET \
-H "Authorization: Bearer $TOKEN"
```

```bash
curl "https://apigee.googleapis.com/v1/organizations/myorg/environments/test/apis/helloworld/revisions/1/debugsessions/a423ac73-0902-4cfa-4242-87a353a84d87/data" \
-X GET \
-H "Authorization: Bearer $TOKEN"
```

The transaction JSON holds the captured messages, so it can contain the callers' API keys, tokens and payloads unless they are masked; the third call below writes it to a new file that only you can read (its path is in `TRANSACTION_FILE`) instead of printing it.

Adapted (not in the official docs): the response is written with `-o` to a new mode 600 file created by `mktemp`, whose path is kept in `TRANSACTION_FILE`.

```bash
TRANSACTION_FILE="$(mktemp)" && curl "https://apigee.googleapis.com/v1/organizations/myorg/environments/test/apis/helloworld/revisions/1/debugsessions/a423ac73-0902-4cfa-4242-87a353a84d87/data/myorg-test-ver-5qxdb-64" \
-X GET \
-H "Authorization: Bearer $TOKEN" \
-o "${TRANSACTION_FILE}"
```

The first call returns a `sessions` list (`id`, `timestamp_ms`); the second returns an array of transaction IDs such as `myorg-test-ver-5qxdb-64`; the third returns the transaction JSON (an empty session returns `[]`).

### Download metadata shape (UI download)

The UI download includes all transactions in a `Messages` array plus a `DebugSession` object; an empty session looks like this:

```json
{
  "DebugSession": {
    "Retrieved": "2019-06-08T13:08:13.395Z",
    "Organization": "myorg",
    "Environment": "prod",
    "API": "myproxy",
    "Revision": "1",
    "SessionId": "a2a271aa-4242-4ac6-97cb-aec8dcb115a9"
  },
"Messages": []
}
```

### Delete debug session data (API)

```bash
curl "https://apigee.googleapis.com/v1/organizations/myorg/environments/test/apis/helloworld/revisions/1/debugsessions/a423ac73-0902-4cfa-4242-87a353a84d87/data" \
      -X DELETE \
      -H "Authorization: Bearer $TOKEN"
```

## Options / Props

### Session limits and behaviour

| Item | Value in the source |
|------|---------------------|
| Activation delay | About 15 seconds between starting a session and activation across Apigee; requests in the first 15-20 seconds can be missed |
| UI session | Records requests for 10 minutes or until 15 requests are captured; the **Transactions** list updates every 5 seconds |
| `timeout` | Default 300 (5 minutes); maximum 600 seconds (10 minutes); settable only at creation, and only through the API (not the UI) |
| `count` | Maximum requests recorded per session per Message Processor; Apigee does not recommend customizing it |
| Ending a session | An active session cannot be stopped; you can delete its data. A completed session's data is deleted within 24 hours |
| Retention | 24 hours; not configurable |
| Truncation | Payloads, headers and flow variables are truncated to 10 KB |
| `pageSize` (list) | Default 25; `pageToken` returns the next page |
| Filters | Set at creation only; cannot be added to or removed from an existing session; filtered-out requests do not count toward the maximum number of transactions; filters in the query string are not supported |
| Share link | Valid for 24 hours after the session is created |

### Predefined UI filters

| Filter | Checks |
|--------|--------|
| `Response Time Greater Than` | Latency, for example `target.duration > 420 && client.duration > 1000` |
| `Response Code` | HTTP response code, for example `response.status.code <= 599` (try `message.status.code` if you get errors) |
| `Header` | A request header, for example `request.header.cache-control.1 == "16544"` |
| `Path` | Request path with wildcards, for example `request.path == /myproxy/customer/4*` |
| `Query Param` | A query parameter, for example `request.queryparam.lang == "language:en-us"` |
| `Custom` | Your own expression using flow variables and condition syntax |

### Step status icons

| Name | Meaning |
|------|---------|
| Disabled | The policy is disabled (possible with the public API) |
| Error | The policy step condition evaluates to false, or a RaiseFault policy executed |
| Skipped | The policy was not executed because the step condition evaluated to false |

### Phase details

| Detail | Description |
|--------|-------------|
| Variables | Flow variables read or assigned by a policy; `=` marks an assigned value, a crossed-out `=` marks a variable that could not be assigned (read-only or policy error), an empty field marks a read |
| Request Headers / Content | HTTP request headers and body |
| Properties | Internal state of the API proxy; not shown by default |
| Target Endpoint | Which TargetEndpoint was selected |
| Response Headers / Content | HTTP response headers and body |

### View options (persisted per user)

| Option | Description |
|--------|-------------|
| Show disabled policies | Show disabled policies |
| Show skipped policies | Show policies skipped because the step condition was false |
| Show all FlowInfos | Show transitions within a flow segment |
| Show all flow conditions | Show the conditions evaluated for each flow |

## Notes

- Adapted from the official docs: the source shows only `apigee.googleapis.com`; organizations created with data residency use the regional endpoints given in https://docs.cloud.google.com/apigee/docs/api-platform/get-started/drz-concepts (retrieved 2026-11-30).
- Debug captures message content. If payloads contain sensitive information, enable data masking (see `gcp-apigee` for data masking).
- Adapted from the official docs: the source prints the transaction JSON of the third call to standard output; it is written here to the file named by `TRANSACTION_FILE`, because captured request headers and payloads can hold credentials. `mktemp` creates a new file that only the owner can read and write (mode 600); `umask 077` would not be enough, because it applies only when a file is created and `curl -o` keeps the mode of an existing file. Delete the file (`"${TRANSACTION_FILE}"`) when you no longer need it.
- Deleting through the API removes ALL debug sessions and all their data for the revision; individual transactions or specific sessions cannot be deleted. Try it in a disposable project first.
- The Debug session API does not indicate whether a session is active. Only sessions with at least one transaction appear in the list.
- Metadata is NOT included when downloading transactions via the API; add it manually to load the transaction in Offline Debug. The API cannot return an entire session's data at once; use the UI download.
- Corrected from the official docs: the 42-second example was `curl https://apigee.googleapis.com/v1/.../debugsessions"` with no line continuations; the filter example used `'42'` and `'43'` inside a single-quoted `-d '...'` body and had no line continuations.
- Source inconsistency: the source states the UI session "records requests for 10 minutes or until 15 requests", while the API default `timeout` is 300 seconds; the source says the default length depends on how the session was started.
- Suspected error left as written: the second call sends `GET` to `.../debugsessions/SESSION_ID/data` to list transaction IDs; the Apigee v1 Discovery document defines only `DELETE` on that path (`debugsessions.deleteData`) and `GET` on `.../debugsessions/SESSION_ID/data/DATA_ID` (`debugsessions.data.get`).
- Omitted from this page: the policy-icons table (about 70 policies), the Zoom / Search / Timeline UI sections, the Console steps and the large `Messages` download example (it contains `...` elisions).
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/debug/trace (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [debug-overview.md](./debug-overview.md)
- [offline-debug.md](./offline-debug.md)
