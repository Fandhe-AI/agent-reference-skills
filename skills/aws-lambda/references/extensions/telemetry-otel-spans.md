---
source: https://docs.aws.amazon.com/lambda/latest/dg/telemetry-otel-spans.html
---

# Converting Lambda Telemetry API `Event` objects to OpenTelemetry Spans

## Signature / Usage

The AWS Lambda Telemetry API schema is semantically compatible with OpenTelemetry (OTel). This means that you can convert your AWS Lambda Telemetry API `Event` objects to OpenTelemetry (OTel) Spans. When converting, you shouldn't map a single `Event` object to a single OTel Span.

Instead, you should present all three events related to a lifecycle phase in a single OTel Span. For example, the `platform.start`, `platform.runtimeDone`, and `platform.report` events represent a single Event Function invocation. Present all three of these events as a single OTel Span.

You can convert your events using Span Events or Child (nested) Spans. The tables on this page describe the mappings between Telemetry API schema properties and OTel Span properties for both approaches. For more information about OTel Spans, see [Span](https://opentelemetry.io/docs/reference/specification/trace/api/#span) on the **Tracing API** page of the OpenTelemetry Docs website.

### Map to OTel Spans with Span Events

In the following tables, `e` represents the event coming from the telemetry source.

**Mapping the \*Start events**

| OpenTelemetry | Lambda Telemetry API schema |
| --- | --- |
| `Span.Name` | Your extension generates this value based on the `type` field. |
| `Span.StartTime` | Use `e.time`. |
| `Span.EndTime` | N/A, because the event hasn't completed yet. |
| `Span.Kind` | Set to `Server`. |
| `Span.Status` | Set to `Unset`. |
| `Span.TraceId` | Parse the AWS X-Ray header found in `e.record.tracing.value`, then use the `TraceId` value. Applies only when `e.record.tracing` is present; if it is absent, generate a new value or omit the mapping. |
| `Span.ParentId` | Parse the X-Ray header found in `e.record.tracing.value`, then use the `Parent` value. Applies only when `e.record.tracing` is present; if it is absent, generate a new value or omit the mapping. |
| `Span.SpanId` | Use `e.record.tracing.spanId` if available. Otherwise, generate a new `SpanId`. If `e.record.tracing` is absent, generate a new `SpanId`. |
| `Span.SpanContext.TraceState` | N/A for an X-Ray trace context. |
| `Span.SpanContext.TraceFlags` | Parse the X-Ray header found in `e.record.tracing.value`, then use the `Sampled` value. Applies only when `e.record.tracing` is present; if it is absent, generate a new value or omit the mapping. |
| `Span.Attributes` | Your extension can add any custom values here. |

**Mapping the \*RuntimeDone events**

| OpenTelemetry | Lambda Telemetry API schema |
| --- | --- |
| `Span.Name` | Your extension generates the value based on the `type` field. |
| `Span.StartTime` | Use `e.time` from the matching `*Start` event.<br />Alternatively, for `platform.runtimeDone` only and only when `e.record.metrics.durationMs` is present (`metrics` is optional), use `e.time - e.record.metrics.durationMs`. Otherwise, and always for `platform.initRuntimeDone` and `platform.restoreRuntimeDone` (no `metrics` in this skill's schema), keep the matching `*Start` event and use its `e.time`. |
| `Span.EndTime` | N/A, because the event hasn't completed yet. |
| `Span.Kind` | Set to `Server`. |
| `Span.Status` | If `e.record.status` doesn't equal `success`, then set to `Error`.<br />Otherwise, set to `Ok`. |
| `Span.Events[]` | Use `e.record.spans[]`. |
| `Span.Events[i].Name` | Use `e.record.spans[i].name`. |
| `Span.Events[i].Time` | Use `e.record.spans[i].start`. |
| `Span.TraceId` | Parse the AWS X-Ray header found in `e.record.tracing.value`, then use the `TraceId` value. Applies only when `e.record.tracing` is present; if it is absent, generate a new value or omit the mapping. |
| `Span.ParentId` | Parse the X-Ray header found in `e.record.tracing.value`, then use the `Parent` value. Applies only when `e.record.tracing` is present; if it is absent, generate a new value or omit the mapping. |
| `Span.SpanId` | Use the `SpanId` you stored from the `*Start` event. If none was stored, then use `e.record.tracing.spanId` when present; generate a new `SpanId` only if no identifier was stored and `e.record.tracing` is absent. Never regenerate a `SpanId` that was already created at `*Start`. |
| `Span.SpanContext.TraceState` | N/A for an X-Ray trace context. |
| `Span.SpanContext.TraceFlags` | Parse the X-Ray header found in `e.record.tracing.value`, then use the `Sampled` value. Applies only when `e.record.tracing` is present; if it is absent, generate a new value or omit the mapping. |
| `Span.Attributes` | Your extension can add any custom values here. |

**Mapping the \*Report events**

| OpenTelemetry | Lambda Telemetry API schema |
| --- | --- |
| `Span.Name` | Your extension generates the value based on the `type` field. |
| `Span.StartTime` | Use `e.time` from the matching `*Start` event.<br />Alternatively, only when `e.record.metrics.durationMs` is present (`metrics` is optional), use `e.time - e.record.metrics.durationMs`; otherwise use the stored `*Start` time. |
| `Span.EndTime` | Use `e.time`. |
| `Span.Kind` | Set to `Server`. |
| `Span.Status` | Use the same value as the `*RuntimeDone` event. On Lambda Managed Instances, `platform.runtimeDone` is not delivered; use `e.record.status` of the `platform.report` event. |
| `Span.TraceId` | Parse the AWS X-Ray header found in `e.record.tracing.value`, then use the `TraceId` value. Applies only when `e.record.tracing` is present; if it is absent, generate a new value or omit the mapping. |
| `Span.ParentId` | Parse the X-Ray header found in `e.record.tracing.value`, then use the `Parent` value. Applies only when `e.record.tracing` is present; if it is absent, generate a new value or omit the mapping. |
| `Span.SpanId` | Use the `SpanId` you stored from the `*Start` event. If none was stored, then use `e.record.tracing.spanId` when present; generate a new `SpanId` only if no identifier was stored and `e.record.tracing` is absent. Never regenerate a `SpanId` that was already created at `*Start`. |
| `Span.SpanContext.TraceState` | N/A for an X-Ray trace context. |
| `Span.SpanContext.TraceFlags` | Parse the X-Ray header found in `e.record.tracing.value`, then use the `Sampled` value. Applies only when `e.record.tracing` is present; if it is absent, generate a new value or omit the mapping. |
| `Span.Attributes` | Your extension can add any custom values here. |

### Map to OTel Spans with Child Spans

The following table describes how to convert Lambda Telemetry API events into OTel Spans with Child (nested) Spans for `*RuntimeDone` Spans. For `*Start` and `*Report` mappings, refer to the tables in [Map to OTel Spans with Span Events](https://docs.aws.amazon.com/lambda/latest/dg/telemetry-otel-spans.html#telemetry-otel-span-events), as they're the same for Child Spans. In this table, `e` represents the event coming from the telemetry source.

**Mapping the \*RuntimeDone events**

| OpenTelemetry | Lambda Telemetry API schema |
| --- | --- |
| `Span.Name` | Your extension generates the value based on the `type` field. |
| `Span.StartTime` | Use `e.time` from the matching `*Start` event.<br />Alternatively, for `platform.runtimeDone` only and only when `e.record.metrics.durationMs` is present (`metrics` is optional), use `e.time - e.record.metrics.durationMs`. Otherwise, and always for `platform.initRuntimeDone` and `platform.restoreRuntimeDone` (no `metrics` in this skill's schema), keep the matching `*Start` event and use its `e.time`. |
| `Span.EndTime` | N/A, because the event hasn't completed yet. |
| `Span.Kind` | Set to `Server`. |
| `Span.Status` | If `e.record.status` doesn't equal `success`, then set to `Error`.<br />Otherwise, set to `Ok`. |
| `Span.TraceId` | Parse the AWS X-Ray header found in `e.record.tracing.value`, then use the `TraceId` value. Applies only when `e.record.tracing` is present; if it is absent, generate a new value or omit the mapping. |
| `Span.ParentId` | Parse the X-Ray header found in `e.record.tracing.value`, then use the `Parent` value. Applies only when `e.record.tracing` is present; if it is absent, generate a new value or omit the mapping. |
| `Span.SpanId` | Use the `SpanId` you stored from the `*Start` event. If none was stored, then use `e.record.tracing.spanId` when present; generate a new `SpanId` only if no identifier was stored and `e.record.tracing` is absent. Never regenerate a `SpanId` that was already created at `*Start`. |
| `Span.SpanContext.TraceState` | N/A for an X-Ray trace context. |
| `Span.SpanContext.TraceFlags` | Parse the X-Ray header found in `e.record.tracing.value`, then use the `Sampled` value. Applies only when `e.record.tracing` is present; if it is absent, generate a new value or omit the mapping. |
| `Span.Attributes` | Your extension can add any custom values here. |
| `ChildSpan[i].Name` | Use `e.record.spans[i].name`. |
| `ChildSpan[i].StartTime` | Use `e.record.spans[i].start`. |
| `ChildSpan[i].EndTime` | Use `e.record.spans[i].start + e.record.spans[i].durationMs` (convert `start` to a timestamp, then add `durationMs` in milliseconds). |
| `ChildSpan[i].Kind` | Same as parent `Span.Kind`. |
| `ChildSpan[i].Status` | Same as parent `Span.Status`. |
| `ChildSpan[i].TraceId` | Same as parent `Span.TraceId`. |
| `ChildSpan[i].ParentId` | Use parent `Span.SpanId`. |
| `ChildSpan[i].SpanId` | Generate a new `SpanId`. |
| `ChildSpan[i].SpanContext.TraceState` | N/A for an X-Ray trace context. |
| `ChildSpan[i].SpanContext.TraceFlags` | Same as parent `Span.SpanContext.TraceFlags`. |

Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/telemetry-api-reference.html

```
{
    "protocol": "HTTP",
    "URI": "http://sandbox.localdomain:8080"
}
```

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/telemetry-otel-spans.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/telemetry-otel-spans.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/telemetry-api-reference.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed. The borrowed snippet is only the `destination` object of a Telemetry API subscription (where the events that this page converts are delivered); it is not a conversion example.
- Caution: on Lambda Managed Instances the `*RuntimeDone` tables do not apply because `platform.runtimeDone` is not delivered; the `responseLatency` and `responseDuration` spans are carried by `platform.report` (`e.record.spans`), which can be mapped with the `*Report` table and the span mappings of the `*RuntimeDone` tables.
- Corrected from the official docs: the source says "the `start`, `runtimeDone`, and `runtimeReport` events"; the Telemetry API schema of this skill ([telemetry-schema-reference](./telemetry-schema-reference.md)) defines the events `platform.start`, `platform.runtimeDone` and `platform.report`, so those names are used here.
- Corrected from the official docs: the source says "e.spans[i].start + e.spans[i].durations`. |"; in the Telemetry API schema of this skill ([telemetry-schema-reference](./telemetry-schema-reference.md)) `Event` has `time`, `type` and `record`, `spans` is an attribute of `record`, and a span carries `start` and `durationMs`, so the text says `e.record.spans[i].start + e.record.spans[i].durationMs`.
- Caution: in the schema of this skill `tracing` is not defined on init and restore events and is optional on invocation events, so every row that reads `e.record.tracing` applies only when it is present; the added "Applies only when ..." clauses are not in the source. Likewise `platform.initRuntimeDone` / `platform.restoreRuntimeDone` have no `metrics`, so the `durationMs` subtraction is limited to `platform.runtimeDone`.
- Corrected from the official docs: the source says "e.tracing"; in the Telemetry API schema of this skill ([telemetry-schema-reference](./telemetry-schema-reference.md)) `tracing` is an attribute of `record`, so it is written `e.record.tracing` (`e.time` is unchanged).
- Corrected from the official docs: the source says "e.metrics"; in the Telemetry API schema of this skill ([telemetry-schema-reference](./telemetry-schema-reference.md)) `metrics` is an attribute of `record`, so it is written `e.record.metrics`.
- Corrected from the official docs: the source says "e.status"; in the Telemetry API schema of this skill ([telemetry-schema-reference](./telemetry-schema-reference.md)) `status` is an attribute of `record`, so it is written `e.record.status`.
- Corrected from the official docs: the source says "e.spans"; in the Telemetry API schema of this skill ([telemetry-schema-reference](./telemetry-schema-reference.md)) `spans` is an attribute of `record`, so it is written `e.record.spans`.
- Corrected from the official docs: the source says "Use the same value as the `*RuntimeDone` event. |"; Lambda Managed Instances do not receive `platform.runtimeDone` (see [telemetry-schema-reference](./telemetry-schema-reference.md), retrieved 2026-12-07), so the `*Report` status mapping adds that `e.record.status` of `platform.report` is used there.

## Related

- [extensions](./README.md)
- [telemetry-schema-reference](./telemetry-schema-reference.md)
- [runtimes-logs-api](./runtimes-logs-api.md)
