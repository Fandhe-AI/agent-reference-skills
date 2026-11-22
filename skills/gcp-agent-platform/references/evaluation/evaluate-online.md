---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/evaluate-online
---

# Continuous evaluation with online monitors

Online Monitors continuously assess the quality of deployed agents in production to catch quality drift. They asynchronously score live traces with predefined and custom metrics on a schedule (typically every 10 minutes), reading from Cloud Trace and Cloud Logging, evaluating with the Agent Platform Evaluation Service and writing results to Cloud Logging and Cloud Monitoring.

## Signature / Usage

### Enable telemetry for the Agent Development Kit

Enable message-content capture only in an environment approved for recording that data, or remove sensitive fields before export: viewer restrictions alone don't keep credentials or personal data out of Trace, Logging or Cloud Storage (not in the official docs).

Set these in the environment of the agent's process or its deployment (not in the official docs).

Adapted (not in the official docs): each assignment is prefixed with `export`, so an agent started from this shell receives it (Notes).

```bash
export OTEL_SEMCONV_STABILITY_OPT_IN='gen_ai_latest_experimental'
export OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT='EVENT_ONLY'
```

### Record multimodal data in Cloud Storage

Recommended for images or large documents instead of embedding them in trace spans:

Set these in the environment of the agent's process or its deployment (not in the official docs).

Adapted (not in the official docs): each assignment is prefixed with `export`, so an agent started from this shell receives it (Notes).

```bash
export OTEL_INSTRUMENTATION_GENAI_UPLOAD_FORMAT='jsonl'
export OTEL_INSTRUMENTATION_GENAI_COMPLETION_HOOK='upload'
export OTEL_INSTRUMENTATION_GENAI_UPLOAD_BASE_PATH='gs://STORAGE_BUCKET_NAME/PATH'
```

### Find monitor errors in Logs Explorer

These are three alternative queries, by monitor, by trace or by agent: run one line at a time (not in the official docs). Logs Explorer joins lines with an implicit `AND`, so pasting the whole block shows only entries that match all three.

```text
resource.labels.online_evaluator="projects/YOUR_PROJECT_ID/locations/YOUR_REGION/onlineEvaluators/YOUR_MONITOR_ID"
# Or search by trace or agent
labels.trace="YOUR_TRACE_ID"
labels.reasoning_engine_id="YOUR_AGENT_ID"
```

## Notes

- Requirements (from the source "Before you begin"): deploy the agent as described in "Deploy an agent"; ensure Cloud Trace is enabled for the project; (optional) to create monitors programmatically, see the Evaluate your agents page for Agent Platform SDK initialization.
- Required OpenTelemetry signals (from the source): the invoke agent span must include `gen_ai.agent.name` (the identifier for the agent), `gen_ai.agent.description` (a brief description of the agent's purpose) and `gen_ai.conversation.id` (a unique identifier for the conversation session); the `gen_ai.client.inference.operation.details` event must capture `gen_ai.input.messages`, `gen_ai.output.messages`, `gen_ai.system_instructions` and `gen_ai.tool.definitions`.
- `OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT` makes the agent record message content (the `gen_ai.input.messages`, `gen_ai.output.messages`, `gen_ai.system_instructions` and `gen_ai.tool.definitions` that online monitors evaluate) in its telemetry. Prompts, responses and tool payloads can contain credentials or personal data, and anyone who can read the project's Cloud Trace and Cloud Logging data (and the Cloud Storage upload path, if used) can read them; restrict that access before enabling it.
- Monitor loop (from the source, "typically every 10 minutes"): Query (samples data from Cloud Trace and Cloud Logging based on your filters), Evaluate (runs configured metrics using the Gemini Enterprise Agent Platform Evaluation Service), Report (writes results back to Cloud Logging and exports numeric scores to Cloud Monitoring).
- Monitor settings in the console (from the source): Agent engine (the agent to monitor); Filter criteria (All traces, or criteria such as `Duration` (for example `Duration > 2`) or `Token usage`, with an Initial Inspection timeframe such as Last 1 day to preview matching traces); Metrics (such as Safety); Sampling percentage (what percentage of live traffic is evaluated); Max samples per run ("Set a cap to manage evaluation costs").
- Security disclosure from the source: online evaluation relies on the project-level service account (P4SA). Any user with permissions to create an `OnlineEvaluator` can attach it to any agent within the same project. To avoid potential privilege escalation, restrict `OnlineEvaluator` creation to authorized administrators.
- The first Online Monitor in a project might temporarily show a Failed status with a "permission denied" message because P4SA permissions take a few minutes to propagate; the monitor continues on its schedule and returns to Active after a successful run. If it remains Failed after 30 minutes, verify the service account's IAM roles.
- Monitors are created in the console (Agent Platform, Agents, Evaluation, Online monitors tab, New monitor). Management actions: Enable / Disable, Pause and Resume, Duplicate, View traces. Results appear in the agent's Dashboard, Evaluation subsection, and per trace in the Traces tab, Evaluation tab.
- If no results appear: verify that spans and events carry the `gen_ai.` attributes in Cloud Trace, check the filters with Initial Inspection, and check Cloud Logging for error logs by monitor ID.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/evaluate-online (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source's `OTEL_*` lines are plain shell assignments, which a program started from that shell does not receive; the examples prefix them with `export`.

## Related

- [evaluate-agents.md](./evaluate-agents.md)
- [view-results.md](./view-results.md)
- [agent-evaluation.md](./agent-evaluation.md)
