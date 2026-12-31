---
source: https://docs.slack.dev/tools/java-slack-sdk/guides/web-api-basics
---

# Client configuration and rate limits

`SlackConfig` customizes the clients, and `methodsAsync` queues calls to respect per-app, per-workspace rate limit tiers.

## Signature / Usage

```java
SlackConfig config = new SlackConfig();
config.setPrettyResponseLoggingEnabled(true);
Slack slack = Slack.getInstance(config);
```

Opt out of automatic 429 retries for async calls:

```java
SlackConfig config = new SlackConfig();
config.getMethodsConfig().setRejectRateLimitedCalls(true);
Slack slack = Slack.getInstance(config);

slack.methodsAsync("xoxb-...").usersList(r -> r).whenComplete((response, failure) -> {
  Throwable cause = failure instanceof CompletionException ? failure.getCause() : failure;
  if (cause instanceof MethodsCompletionException) {
    SlackApiException apiException = ((MethodsCompletionException) cause).getSlackApiException();
    if (apiException != null && apiException.getResponse().code() == 429) {
      String retryAfterSeconds = apiException.getResponse().header("Retry-After");
      System.err.println("Rate limited; retry after " + retryAfterSeconds + " seconds");
    }
  }
});
```

Share metrics across nodes:

```java
config.getMethodsConfig().setMetricsDatastore(new MemoryMetricsDatastore(3));
```

```java
JedisPool jedis = new JedisPool("localhost");
config.getMethodsConfig().setMetricsDatastore(new RedisMetricsDatastore("test", jedis));
```

Response hook:

```java
config.getHttpClientResponseHandlers().add(new ResponsePrettyPrintingListener());
```

## Options / Props

| `SlackConfig` option | Type | Default | Description |
| --- | --- | --- | --- |
| `proxyUrl` | `String` | from `http.proxyHost`, `HTTPS_PROXY` or `HTTP_PROXY`, else null | Proxy for all outgoing requests, such as `http://localhost:8888` |
| `prettyResponseLoggingEnabled` | `boolean` | `false` | Log formatted response JSON |
| `failOnUnknownProperties` | `boolean` | `false` | Throw on unknown response fields |
| `tokenExistenceVerificationEnabled` | `boolean` | `false` | Throw when a call has no token |
| `httpClientResponseHandlers` | `List<HttpResponseListener>` | empty, mutable | Post-processing hooks |
| `methodsEndpointUrlPrefix` | `String` | `https://slack.com/api/` | Web API prefix |
| `auditEndpointUrlPrefix` | `String` | `https://api.slack.com/audit/v1/` | Audit Logs prefix |
| `scimEndpointUrlPrefix` | `String` | `https://api.slack.com/scim/v1/` | SCIM prefix |
| `statusEndpointUrlPrefix` | `String` | `https://slack-status.com/api/v2.0.0/` | Status API prefix |
| `legacyStatusEndpointUrlPrefix` | `String` | `https://slack-status.com/api/v1.0.0/` | Legacy Status prefix |

| Metric key | Meaning (per API method) |
| --- | --- |
| `all_completed_calls` | Every request |
| `successful_calls` | `ok: true` responses |
| `unsuccessful_calls` | `ok: false` responses |
| `failed_calls` | `SlackApiException` or `IOException` |
| `current_queue_size` | Queue length |
| `last_minute_requests` | Requests in the past 60 seconds |
| `rateLimitedMethods` | Limited methods with the epoch ms derived from `retry-after` |

## Notes

- `MethodsClient` sends immediately; `AsyncMethodsClient` may delay calls using metrics from both clients.
- Metrics use an in-memory datastore by default, grouped by executor name (default `DEFAULT_SINGLETON_EXECUTOR`) and `team_id`. `MemoryMetricsDatastore(n)` takes the node count (default 1).
- `rejectRateLimitedCalls` (default `false`) affects only HTTP 429 in `methodsAsync`: the future fails with `CompletionException` → `MethodsCompletionException` → `SlackApiException` (with `future.get()`, the cause of `ExecutionException`). Queueing still applies, and synchronous calls, other errors and SCIM / Audit Logs clients are unaffected. Clients sharing an executor name share this setting.
- `setStatsEnabled(false)` on `SlackConfig` disables metrics; on `getMethodsConfig()` it disables them for Web API methods only.
- Corrected from the official docs: the guide gives `status.slack.com` for the two Status API defaults; the SDK uses `slack-status.com` ([StatusClient](https://github.com/slackapi/java-slack-sdk/blob/v1.61.0/slack-api-client/src/main/java/com/slack/api/status/v2/StatusClient.java), [LegacyStatusClient](https://github.com/slackapi/java-slack-sdk/blob/v1.61.0/slack-api-client/src/main/java/com/slack/api/status/v1/LegacyStatusClient.java)).
- A listener gets a `State` with the config, raw body and HTTP response.
- Tiers: https://docs.slack.dev/apis/web-api/rate-limits

## Related

- [Web API basics](./web-api-basics.md)
- [SCIM API](./scim-api.md)
- [Audit Logs API](./audit-logs-api.md)
