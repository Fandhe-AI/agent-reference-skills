---
source: https://docs.grok.com/developers/model-capabilities/text/best-practices#evaluate-grok-models
---

# Evaluating Grok models

Practices for designing, running, and comparing evaluations of Grok models on your workload.

## Signature / Usage

Fields to log from every response `usage` object:

```text
usage.output_tokens_details.reasoning_tokens
usage.input_tokens_details.cached_tokens
usage.cost_in_usd_ticks
```

## Options / Props

| Grader | Best for | Watch out for |
|---|---|---|
| Code | Exact answers, unit tests, schema validation, tool-call arguments | Rejecting correct answers in an unexpected format |
| Model as judge | Open-ended quality, rubric scoring, pairwise comparison | Position bias, preference for longer answers, drift from human judgment |
| Human review | Calibrating other graders, high-stakes or subjective tasks | Cost, speed, and disagreement between reviewers |

## Notes

- Write success criteria you can measure (accuracy, instruction following, format compliance, safety, latency, cost). Build the dataset from the work the model will actually do (production logs with personal data removed, plus edge cases, adversarial and multi-turn examples). Keep each model's knowledge cutoff (May 2026 for `grok-4.7`) in mind; enable web search if current information is needed.
- Model-as-judge: give a specific rubric with examples of each score, ask it to reason before scoring, randomize answer order in pairwise comparisons, and measure agreement with human labels first.
- State the task, constraints, and output format directly; tune prompts for Grok with comparable effort before comparing scores against other models.
- Reasoning models are not deterministic: run each item several times, report mean and spread, use pass@k where any one correct attempt counts. Exclude failing items for every compared model and report how many were excluded.
- Log the full response, model name, reasoning effort, sampling parameters, date, and harness version. `usage.cost_in_usd_ticks` gives the exact billed cost (see Cost Tracking to convert ticks to dollars).
- Before reporting: every request used the Responses API; multi-turn and tool-calling items carried encrypted reasoning forward unchanged; effort, sampling parameters, model name, and harness version are recorded and match; failed requests were retried, exclusions apply equally, and truncated responses were flagged.
- The fenced block above lists the usage field paths named in the source text, not a code sample from it.
- Source: https://docs.grok.com/developers/model-capabilities/text/best-practices (retrieved 2026-12-07)

## Related

- [Best practices guide](./best-practices.md)
- [Request configuration for reasoning models](./request-configuration.md)
