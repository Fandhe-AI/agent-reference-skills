---
source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/experiments
---

# Experiments

Experiments compare the performance of multiple flow versions (variants) against a control version (normally a production version) while handling live traffic. You allocate a portion of live traffic to each flow version and monitor metrics.

## Signature / Usage

Experiments are managed in the console: **Manage** tab > **Experiments** > **Status** tab > **Create**.

1. Prepare: pick the flow (you cannot run multiple experiments on a single flow, so partition the agent into multiple flows), create multiple versions of it, and decide the traffic allocation (higher for minor changes; small for large, possibly disruptive changes).
2. Create: description, environment to run from, flow, optional number of days after which the experiment stops automatically, control version and its traffic percentage, and one to four variant versions with their percentages.
3. Optional **Enable auto rollout and steps** for gradual rollout (only one variant flow supported). Under **Rollout rules**, **Match at least one rule** proceeds to the next step if at least one rule and the time duration for the current step are met, **Match all rules** proceeds if all rules and the time duration are met, and **Steps only** proceeds according to the time durations for each step. **Increase steps** sets a traffic percentage and a time duration per step; **Stop conditions** stop sending traffic to the variant flow.
4. Start / stop from the **Status** tab. Stopping cancels the traffic allocation and reverts traffic to its original state.
5. Results: **Results** tab, select an environment and experiment.

Addressing an environment in a REST session call:

Adapted (not in the official docs): the host is `us-dialogflow.googleapis.com`, because the path names `locations/us`.

```text
https://us-dialogflow.googleapis.com/v3/projects/my-project-id/locations/us/agents/my-agent-id/environments/6db409d7-57ac-41d7-83bd-89b8768e2745/sessions/my-session-id:detectIntent
```

## Notes

- Monitored metrics: **Contained** (sessions that reached `END_SESSION` without triggering the other metrics; only for agents using a telephony integration), **Live agent handoff rate** (sessions handed off to a live agent), **Callback rate** (sessions restarted by an end-user; telephony integration only), **Abandoned rate** (sessions abandoned by an end-user; telephony integration only), **Session end rate** (sessions that reached `END_SESSION`), **Total no-match count** (occurrences of a no-match event), **Total turn count** (one end-user input and one agent response is a turn), **Average turn count**.
- Statuses: **Draft** (created, never run), **Pending** (started recently, results not available yet), **Running** (interim results available), **Completed** (stopped automatically or manually).
- The default time duration for each rollout step is 6 hours. You cannot restart a stopped experiment (stop conditions).
- Stopping while pending gives no results; stopping while running may leave results inconclusive or missing. You can change variant traffic allocation while an experiment is running.
- "No experiment result" is shown if not enough conversations went through each variant. Green results suggest a favorable outcome, red a less favorable one; higher / lower is not always better (for example abandonment rate).
- Limitation: the **Enable conversation history** agent setting must be enabled.
- Snippet taken from https://docs.cloud.google.com/dialogflow/cx/docs/concept/version
- Corrected from the official docs: the version page writes the example URL as `https://dialogflow.googleapis.com/v3/projects/my-project-id/locations/us/`. The regionalization page says that for REST calls "you must do both of the following": provide the region ID in the `location` path parameter, and "For the `global` region, use `dialogflow.googleapis.com` for the hostname. For all other regions, use `[region-id]-dialogflow.googleapis.com` for the hostname." (https://docs.cloud.google.com/dialogflow/cx/docs/concept/region, retrieved 2026-11-28). The URL above uses `us-dialogflow.googleapis.com` for `locations/us`; the same page also allows the US multi-regional endpoint for the `us` location.
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/experiments (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/version (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/region (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [version.md](./version.md)
- [conversation-history.md](./conversation-history.md)
