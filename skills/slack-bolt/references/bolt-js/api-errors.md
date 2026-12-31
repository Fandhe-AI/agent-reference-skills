---
source:
  - https://docs.slack.dev/tools/bolt-js/reference/enumerations/ErrorCode
  - https://docs.slack.dev/tools/bolt-js/reference/interfaces/CodedError
  - https://docs.slack.dev/tools/bolt-js/reference/classes/RespondError
  - https://docs.slack.dev/tools/bolt-js/reference/classes/MultipleListenerError
  - https://docs.slack.dev/tools/bolt-js/reference/classes/AppInitializationError
  - https://docs.slack.dev/tools/bolt-js/configurations
---

# Error types

Framework errors implement `CodedError`, identified by a `code` from the `ErrorCode` enum.

## Signature / Usage

```ts
new RespondError(message, statusCode): RespondError;
```

```ts
new MultipleListenerError(originals): MultipleListenerError;
```

## Options / Props

| `ErrorCode` member | Value | Raised when |
| --- | --- | --- |
| `AppInitializationError` | `slack_bolt_app_initialization_error` | Bad or conflicting constructor options (e.g. `token` with `authorize`); has `original` |
| `AuthorizationError` | `slack_bolt_authorization_error` | Installation data cannot be fetched or parsed |
| `ContextMissingPropertyError` | `slack_bolt_context_missing_property_error` | Needed `context` data is absent; `missingProperty` |
| `ReceiverAuthenticityError` | `slack_bolt_receiver_authenticity_error` | Signature verification failed |
| `ReceiverMultipleAckError` | `slack_bolt_receiver_ack_multiple_error` | `ack()` called twice (default `HTTPReceiver`) |
| `MultipleListenerError` | `slack_bolt_multiple_listener_error` | Several listeners failed; `originals` |
| `RespondError` | `slack_bolt_respond_error` | Non-2xx from `response_url`; `statusCode` |
| `UnknownError` | `slack_bolt_unknown_error` | Framework error without a code; `original` |
| `AssistantInitializationError` | `slack_bolt_assistant_initialization_error` | |
| `AssistantMissingPropertyError` | `slack_bolt_assistant_missing_property_error` | |
| `CustomFunctionInitializationError` | `slack_bolt_custom_function_initialization_error` | |
| `CustomFunctionCompleteSuccessError` | `slack_bolt_custom_function_complete_success_error` | |
| `CustomFunctionCompleteFailError` | `slack_bolt_custom_function_complete_fail_error` | |
| `CustomRouteInitializationError` | `slack_bolt_custom_route_initialization_error` | |
| `HTTPReceiverDeferredRequestError` | `slack_bolt_http_receiver_deferred_request_error` | |
| `InvalidCustomPropertyError` | `slack_bolt_context_invalid_custom_property_error` | |
| `ReceiverInconsistentStateError` | `slack_bolt_receiver_inconsistent_state_error` | |

`CodedError` extends `Error` with `code`, and optional `original`, `originals`, `missingProperty`, `req`, `res`.

Client errors from `WebClient` (details in `data`):

| Name | Meaning |
| --- | --- |
| `PlatformError` | Slack API returned an error; `data` |
| `RequestError` | Request not sent; `original` |
| `RateLimitedError` | Too many requests; `retryAfter` seconds (the client retries by default) |
| `HTTPError` | Unexpected HTTP status |

## Notes

- The configurations page limits `AppInitializationError` to the `App` constructor; with `deferInitialization: true`, initialization errors surface from `init()` or `start()` instead.
- The configurations page still lists `WorkflowStepInitializationError`, a type removed in v5, and uses pre-v8 client error names. The v5 migration guide uses `WebAPIPlatformError` and `WebAPIRequestError` with `instanceof`.

## Related

- [Error handling](./error-handling.md)
- [Migrating to v5](./migration-v5.md)
