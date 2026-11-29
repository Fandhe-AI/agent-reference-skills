---
source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/test-case
---

# Test cases

Dialogflow CX has a built-in test feature to uncover bugs and prevent regressions. You save a simulator conversation as a test case; intent matches, playbook actions, activated flows and activated pages become expectations that are verified when you run the test case later. The page documents the newest version (Conversational Agents console) and, under "Legacy test cases", the Dialogflow CX console version (golden test cases).

## Signature / Usage

### Version and environment selection in the simulator

The legacy simulator asks you to select an agent environment or flow versions. To address an environment in REST session calls, `environments/environment-id` is inserted between the `agent` and `sessions` path parameters (snippet from the version page):

Adapted (not in the official docs): the host is `us-dialogflow.googleapis.com`, because the path names `locations/us`.

```text
https://us-dialogflow.googleapis.com/v3/projects/my-project-id/locations/us/agents/my-agent-id/environments/6db409d7-57ac-41d7-83bd-89b8768e2745/sessions/my-session-id:detectIntent
```

### Newest version (Conversational Agents console)

- Create: open the simulator, converse with the agent, click **Create test case**, set a display name and edit expectations, then **Save test case**.
- Run one: **Test Cases** > select the case > **Run** (history is shown). Run several: tick check boxes > **Run selected** (latest result per case).
- Edit: you cannot edit the end-user message or agent response; you can add, delete and update expectations (conversation-level and turn-level).
- Conversation-level expectation types: Tool use, Flow invocation, Playbook invocation.
- Turn-level expectation types: Agent response, Current flow, Current intent, Current page, Tool use, Flow invocation, Playbook invocation.
- Delete: tick test cases > **Delete selected test cases**.

### Legacy test cases (Dialogflow CX console)

- Simulator: use the draft environment and default start flow in most cases. The webhook toggle can disable webhook calls, which is useful when defining test cases.
- Alternate simulator input types: **Parameter**, **Event**, **DTMF**.
- Save a conversation: display name must be unique; optional tag (must start with `#`), note and tracking parameters.
- Run: select cases and **Run** or **Run all test cases**, choose the environment; results appear in the task queue. **Save as golden** overwrites the golden test case.
- Test engine checks per turn: **Agent dialogue** is compared from golden to latest run, and a difference shows a warning but does not prevent a pass; the **Matched intent** and the **Current page** (active page) must be the same for each turn for a test to pass; **Session parameters** are checked only if tracking parameters were added, and the test fails on missing / unexpected parameters or parameter value mismatches.
- Coverage: **Coverage** page with **Transitions**, **Intents** and **Route groups** tabs.
- Export: **JSON** or **BLOB** (raw bytes), to a local file or a Cloud Storage bucket URI.
- Import: from a local file or a Cloud Storage bucket URI, as an exported file (a JSON (`.json`) or binary blob (`.blob`) file previously exported from Dialogflow CX) or in the CSV batch format (the batch import CSV format of the playbook evaluation page).

## Notes

- Importing always creates new test cases for the target agent and does not overwrite existing ones. Test cases are validated one by one; partial success is supported and any test case with a mismatched resource (intents, pages, transitions) fails.
- The legacy instructions use the console, but the same functionality exists in the API.
- Snippet taken from https://docs.cloud.google.com/dialogflow/cx/docs/concept/version
- Corrected from the official docs: the version page writes the example URL as `https://dialogflow.googleapis.com/v3/projects/my-project-id/locations/us/`. The regionalization page says that for REST calls "you must do both of the following": provide the region ID in the `location` path parameter, and "For the `global` region, use `dialogflow.googleapis.com` for the hostname. For all other regions, use `[region-id]-dialogflow.googleapis.com` for the hostname." (https://docs.cloud.google.com/dialogflow/cx/docs/concept/region, retrieved 2026-11-28). The URL above uses `us-dialogflow.googleapis.com` for `locations/us`; the same page also allows the US multi-regional endpoint for the `us` location.
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/test-case (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/version (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/region (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [version.md](./version.md)
- [experiments.md](./experiments.md)
