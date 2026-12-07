---
source: https://docs.aws.amazon.com/lambda/latest/dg/telemetry-otel-spans.html
---

# Converting Lambda Telemetry API `Event` objects to OpenTelemetry Spans

## Signature / Usage

The AWS Lambda Telemetry API schema is semantically compatible with OpenTelemetry (OTel). This means that you can convert your AWS Lambda Telemetry API `Event` objects to OpenTelemetry (OTel) Spans. When converting, you shouldn't map a single `Event` object to a single OTel Span.

Instead, you should present all three events related to a lifecycle phase in a single OTel Span. For example, the `platform.start`, `platform.runtimeDone`, and `platform.report` events represent a single Event Function invocation. Present all three of these events as a single OTel Span.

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
- Corrected from the official docs: the source says "the `start`, `runtimeDone`, and `runtimeReport` events"; https://docs.aws.amazon.com/lambda/latest/dg/telemetry-schema-reference.html (retrieved 2026-12-02) defines the events `platform.start`, `platform.runtimeDone` and `platform.report`, so those names are used here.
- Omitted: the paragraph that introduces the mapping tables, and the sections "Map to OTel Spans with Span Events" and "Map to OTel Spans with Child Spans" (the four mapping tables for the `*Start`, `*RuntimeDone`, `*Report` and Child Span `*RuntimeDone` events with their lead-in paragraphs). The tables read `e.tracing`, `e.metrics`, `e.status` and `e.spans` and parse the X-Ray header unconditionally, while the Telemetry API schema (https://docs.aws.amazon.com/lambda/latest/dg/telemetry-schema-reference.html, retrieved 2026-12-02) puts these attributes under `record`, gives the init and restore events no `tracing` and makes it optional on invocation events, gives `platform.initRuntimeDone` and `platform.restoreRuntimeDone` no `metrics`, and states that `platform.runtimeDone` is not supported for Lambda Managed Instances; the tables could not be kept correct without conversion steps that are not in the source.

## Related

- [extensions](./README.md)
- [telemetry-schema-reference](./telemetry-schema-reference.md)
- [runtimes-logs-api](./runtimes-logs-api.md)
