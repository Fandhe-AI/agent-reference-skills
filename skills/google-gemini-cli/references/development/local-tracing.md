---
source: https://geminicli.com/docs/local-development
---

# Local development: tracing

Gemini CLI records OpenTelemetry traces for model calls, tool scheduler operations and tool calls; view them with Genkit, Jaeger or Google Cloud, and add spans with `runInDevTraceSpan`.

## Signature / Usage

Genkit Developer UI:

```bash
npm run telemetry -- --target=genkit
```

Jaeger (local collector):

```bash
npm run telemetry -- --target=local
```

Google Cloud, with `.gemini/settings.json`:

```json
{
  "telemetry": {
    "enabled": true,
    "target": "gcp",
    "useCollector": true
  }
}
```

```bash
npm run telemetry -- --target=gcp
```

Instrument code:

```typescript
import { runInDevTraceSpan } from '@google/gemini-cli-core';
import { GeminiCliOperation } from '@google/gemini-cli-core/lib/telemetry/constants.js';

await runInDevTraceSpan(
  {
    operation: GeminiCliOperation.ToolCall,
    attributes: {
      [GEN_AI_AGENT_NAME]: 'gemini-cli',
    },
  },
  async ({ metadata }) => {
    // metadata allows you to record the input and output of the
    // operation as well as other attributes.
    metadata.input = { key: 'value' };
    // Set custom attributes.
    metadata.attributes['custom.attribute'] = 'custom.value';

    // Your code to be traced goes here.
    try {
      const output = await somethingRisky();
      metadata.output = output;
      return output;
    } catch (e) {
      metadata.error = e;
      throw e;
    }
  },
);
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `operation` | `GeminiCliOperation` enum | The operation type of the span. |
| `metadata.input` | object (optional) | Input data for the traced operation. |
| `metadata.output` | object (optional) | Output data from the traced operation. |
| `metadata.attributes` | record (optional) | Custom attributes to add to the span. |
| `metadata.error` | error object (optional) | Error to record if the operation fails. |

## Notes

- Traces are captured automatically when telemetry is enabled.
- Genkit: the script prints the Genkit Developer UI URL (for example `http://localhost:4000`); run `gemini` in a separate terminal and open the **Traces** tab.
- Jaeger: the command downloads and starts Jaeger and an OTel collector and links the Jaeger UI (usually `http://localhost:16686`). Collector log: `~/.gemini/tmp/<projectHash>/otel/collector.log`.
- Google Cloud: forwards telemetry to Google Cloud Trace through a local OTel collector. Complete the Google Cloud telemetry prerequisites (Project ID, authentication, IAM roles, APIs) first. Collector log: `~/.gemini/tmp/<projectHash>/otel/collector-gcp.log`. The script prints links to traces, metrics and logs in the Google Cloud Console.
- These `npm run telemetry` scripts run from a Gemini CLI source checkout.
- Source: https://geminicli.com/docs/local-development (v0.72.1, retrieved 2026-12-07)

## Related

- [Contribution guide](./contributing-guide.md)
- [Integration tests](./integration-tests.md)
