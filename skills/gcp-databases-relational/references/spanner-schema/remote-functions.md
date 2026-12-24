---
source: https://docs.cloud.google.com/spanner/docs/cloud-run-remote-function
---

# Remote functions

A Spanner remote function implements a function in a language other than SQL, hosted on Cloud Run functions or Cloud Run, and is called from SQL. Generally available, for the GoogleSQL and PostgreSQL dialects (December 09, 2026). Steps: deploy an HTTPS endpoint, run `CREATE FUNCTION ... LANGUAGE REMOTE`, call the function in a query.

## Signature / Usage

### Create the remote function (GoogleSQL)

```googlesql
CREATE SCHEMA my_functions;
CREATE FUNCTION my_functions.remote_sum(x INT64, y INT64)
RETURNS INT64
NOT DETERMINISTIC
LANGUAGE REMOTE
OPTIONS (
  endpoint = "ENDPOINT_URL",
  max_batching_rows = MAX_BATCHING_ROWS
);
```

### Create the remote function (PostgreSQL)

```sql
CREATE SCHEMA my_functions;
CREATE FUNCTION my_functions.remote_sum(x BIGINT, y BIGINT)
RETURNS BIGINT
VOLATILE
LANGUAGE REMOTE
AS $${
  "endpoints": ["ENDPOINT_URL"],
  "max_batching_rows": MAX_BATCHING_ROWS
}$$;
```

### Call it

```sql
SELECT my_functions.remote_sum(1, 2); -- 1 + 2 = 3
```

### Endpoint (Python, Functions Framework)

```python
import functions_framework

from flask import jsonify

# The real function implementation.
@functions_framework.http
def remote_add(request):
  try:
    request_json = request.get_json()
    replies = []
    for call in request_json['calls']:
      replies.append(sum([int(x) if isinstance(x, str) else x for x in call if x is not None]))
    return jsonify( { "replies":  replies } )
  except Exception as e:
    return jsonify( { "errorMessage": str(e) } ), 400
```

### Request and response bodies

Spanner sends HTTPS `POST` requests that batch several calls:

```json
// Sample request to a Cloud Run functions to calculate sum of two numbers. This request
// has two calls batched together into a single request.
{
 "requestId": "124ab1c",
 "calls": [
  [1, 2],
  [3, 4]
 ]
}
```

```json
// Sample response from the Cloud Run functions which has the sum of the two numbers.
// Note that the order of the values within the `replies` field matches the `calls`
// field from the request.
{
  "replies": [
    3,  // 1 + 2 = 3
    7   // 3 + 4 = 7
  ]
}
```

## Options / Props

### Required role

| Principal | Role | Scope |
|-----------|------|-------|
| Spanner service agent `service-PROJECT_NUMBER@gcp-sa-spanner.iam.gserviceaccount.com` (not your user account) | `roles/spanner.serviceAgent` (or equivalent permissions through custom or other predefined roles) | The project |

### Definition options

| Option | Description |
|--------|-------------|
| `endpoint` / `endpoints` | Only one of the two. `endpoints` is a list; the GoogleSQL DDL reference says that it is tried in order, falling back when one fails, and recommends it for production |
| `max_batching_rows` | Optional maximum rows per request; the GoogleSQL DDL reference gives a range of 1 to 5000 (see Notes for the default) |
| `VOLATILE` / `NOT DETERMINISTIC` | GoogleSQL remote functions must specify one; PostgreSQL remote functions must specify `VOLATILE` |
| Security clause | Must be omitted: remote functions always run with the authority of the Spanner service agent |

### Protocol

| Field | Description |
|-------|-------------|
| `requestId` | String, unique across the requests a query sends |
| `calls` | JSON array; each element is the JSON-encoded argument list of one call |
| `replies` | JSON array of return values, the same size and order as `calls`; required on success |
| `errorMessage` | Required in failed responses, typically under 1 KB; returned to the user for non-retryable errors |

Success is HTTP 200. Any other code is a failure that Spanner retries until the attempts or the query deadline run out: queries that hold locks retry 3 times and then fail with `ABORTED` (the whole transaction can be retried); read-only queries without locks retry up to 20 times.

### Argument and return types

| Dialect | Types |
|---------|-------|
| GoogleSQL | `BOOLEAN`, `BYTES`, `DATE`, `FLOAT32`, `FLOAT64`, `ENUM`, `INT64`, `INTERVAL`, `JSON`, `NUMERIC`, `PROTO`, `STRING`, `TIMESTAMP`, `UUID`, `ARRAY`, `STRUCT` (of supported types) |
| PostgreSQL | `bool`, `bytea`, `date`, `float4`, `float8`, `int`, `int8`, `interval`, `jsonb`, `numeric`, `timestamptz`, `varchar` / `text`, `uuid`, arrays of supported types |

## Notes

- Keep the endpoint's default authentication and don't allow unauthenticated invocation. A 403 from a query can mean the Spanner service agent lacks access to the function.
- Limitations: no table-valued remote functions; not supported in generated column expressions; not supported for Cloud Run functions behind custom domains. The endpoint might receive the same data again, even after a successful response, so make side effects idempotent (Not from the source: the idempotency advice).
- The source also shows a Cloud Run (Flask) version of the sample, omitted here because it runs with `debug=True` on `0.0.0.0`. That version returns integers beyond 2^53 (`9007199254740992`) as strings; the Functions Framework sample above has no such conversion, so add it if results can be that large.
- Availability: the source says remote functions must use multiple endpoints, in separate regions close to the database and preferably separate projects: at least 3 for a 99.99% Spanner SLA and 4 for 99.999% (with a 99.5% Cloud Run functions SLA).
- Pricing: standard Spanner pricing, bytes sent to and received from the endpoint, plus possible Cloud Run functions / Cloud Run costs. BigQuery remote function endpoints can be reused.
- Source inconsistency: the guide says Spanner determines the batch size automatically when `max_batching_rows` isn't specified (https://docs.cloud.google.com/spanner/docs/cloud-run-remote-function); the GoogleSQL DDL reference says the default is 50 (https://docs.cloud.google.com/spanner/docs/reference/standard-sql/data-definition-language#create_function).
- Source inconsistency: the release note says remote functions are generally available (https://docs.cloud.google.com/spanner/docs/release-notes); the quotas page still labels them Preview (https://docs.cloud.google.com/spanner/quotas).
- The default quota is 20 remote function calls per second per project per region (see [quotas.md](../spanner-overview/quotas.md)). To run functions locally with the emulator see [emulator.md](../spanner-operations/emulator.md).
- Source: https://docs.cloud.google.com/spanner/docs/reference/standard-sql/data-definition-language#create_function (retrieved 2026-12-24; GoogleSQL clauses and `max_batching_rows` range)
- Source: https://docs.cloud.google.com/spanner/docs/reference/postgresql/data-definition-language#create_function (retrieved 2026-12-24; PostgreSQL clauses)
- Source: https://docs.cloud.google.com/spanner/docs/cloud-run-remote-function (rendered HTML, retrieved 2026-12-24; the Markdown twin is outdated; CC BY 4.0, code samples Apache 2.0)

## Related

- [user-defined-functions.md](./user-defined-functions.md)
- [emulator.md](../spanner-operations/emulator.md)
