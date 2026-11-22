---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/view-results
---

# View and triage agent evaluation results

Analyze agent evaluation results at three levels: aggregate trends in the dashboard for agents with Online Monitors, semantic groups in failure clusters (Automatic Loss Analysis) and granular logic paths in individual traces.

## Signature / Usage

### View results with the SDK

The snippets assume `client` (a `vertexai.Client`, created as in [evaluation-genai-sdk.md](./evaluation-genai-sdk.md)) and `eval_dataset`, an evaluation dataset of agent traces (see [evaluation-dataset.md](./evaluation-dataset.md)); the official guide does not define them on this page. The example's agent metrics also need `developer_instruction`, `tool_declarations` and `intermediate_events` (rubric-metric-details.md); get such a dataset with the agent inference example in [evaluation-agents-client.md](./evaluation-agents-client.md#generate-responses) (not in the official docs).

Adapted (not in the official docs): `from vertexai import evals, types` became `from vertexai import types`; `vertexai` in google-cloud-aiplatform 2.10.0 has no `evals` attribute or submodule (its `__getattr__` serves only `preview`, `Client` and `types`), so the original import raises `ImportError`, and `evals` is unused (the sample calls `client.evals`).

```python
from vertexai import types

# Run an evaluation
result = client.evals.evaluate(
    dataset=eval_dataset,
    metrics=[
        types.RubricMetric.FINAL_RESPONSE_QUALITY,
        types.RubricMetric.TOOL_USE_QUALITY,
        types.RubricMetric.HALLUCINATION,
        types.RubricMetric.SAFETY,
    ],
)

# Visualize aggregate and per-case results in your notebook
result.show()
```

### Generate failure clusters with the SDK

```python
# Generate failure clusters from evaluation results
loss_clusters = client.evals.generate_loss_clusters(
    eval_result=result,
)

# Visualize the loss pattern analysis in your notebook
loss_clusters.show()
```

The source uses each taxonomy below "with" a multi-turn metric (`multi_turn_task_success_v1`, `multi_turn_tool_use_quality_v1`) that the `result` above doesn't score; for those, pass a result that does, such as the multi-turn evaluation in [evaluate-agents.md](./evaluate-agents.md) (not in the official docs).

## Options / Props

### Agent task success taxonomy (Agent Multi-turn Task Success, `multi_turn_task_success_v1`)

| Category | Loss pattern | Description |
|---|---|---|
| **Hallucination** | Hallucination of Action | The agent claims to have completed an action without executing the necessary tool call. |
| **Hallucination** | Hallucination of Missing Information | The agent invents a detail (such as a value, fact, or date) not present in the user query or tool output. |
| **Hallucination** | Hallucination of Tool or Capability | The agent claims to have a tool or capability that it does not possess. |
| **Instruction Following** | Constraint Violation | The agent performs the task but violates explicit user constraints (such as formatting rules or negative constraints). |
| **Instruction Following** | Futile Action (Under-Punting) | The agent takes an irrelevant action instead of stating that the task is impossible with available tools. |
| **Instruction Following** | Incomplete Execution | The agent partially completes a task but stops prematurely or asks unnecessary permission for explicitly requested steps. |
| **Instruction Following** | Over-Punting | The agent declines a task, claiming it lacks a tool or capability that it actually possesses. |
| **Tool Calling** | Incorrect Tool Selection | The agent selects the wrong tool from its available options. |
| **Tool Calling** | Semantically Incorrect Tool Parameters | The tool call is syntactically valid but contains a logical or semantic error in the parameter values. |
| **Tool Calling** | Syntactically Incorrect Tool Call | The tool call has syntactical errors, missing mandatory parameters, or invalid argument values. |
| **Tool Output Handling** | Incorrect Tool Output Processing | The agent receives valid tool output but inaccurately extracts, processes, or interprets the information. |
| **Tool Quality** | Insufficient Tool Output | The tool executes successfully but returns insufficient or missing data required for the agent to proceed. |
| **Tool Quality** | Tool Failure | The tool fails due to infrastructure issues such as authentication failures, timeouts, or internal errors. |

### Tool use quality taxonomy (Agent Multi-turn Tool Use Quality, `multi_turn_tool_use_quality_v1`)

| Category | Loss pattern | Description |
|---|---|---|
| **Hallucination** | Hallucination of Parameter Value | The agent invents a specific value for a parameter that was not provided by the user or cannot be derived from context. |
| **Hallucination** | Hallucination of Tool | The agent attempts to call a function that does not exist in its defined toolset. |
| **Tool Calling** | Failure to Set Parameter | The agent omits a parameter needed to fulfill the user's constraints, defaulting to an unintended value. |
| **Tool Calling** | Incorrect Parameter Data Type | The agent provides a value of the wrong data type for a parameter (such as a string when an integer is required). |
| **Tool Calling** | Incorrect Parameter Mapping | The agent assigns a value to the wrong parameter (such as swapping start and end dates). |
| **Tool Calling** | Incorrect Parameter Value | The agent provides a parameter value that is logically or factually incorrect, or fails to apply necessary data transformations. |
| **Tool Calling** | Incorrect Tool Selection | The agent selects the wrong function from its available toolset. |
| **Tool Calling** | Invalid Tool Call Syntax | The agent generates a function call with a syntax error that prevents parsing or execution. |
| **Tool Calling** | Non-Existent Parameter | The agent includes a parameter argument that is not defined in the tool's signature. |
| **Tool Calling** | Omission of Required Tool Call | The agent fails to execute a necessary function, whether by answering directly, skipping part of a compound request, or skipping a prerequisite step. |
| **Tool Calling** | Under-Punting | The agent forces a tool call when it should respond with natural language (such as asking for clarification or declining an out-of-scope request). |
| **Tool Response** | Irrelevant Tool Response | The tool executes successfully but returns data not relevant to the user's specific query. |
| **Tool Response** | Tool Error | The tool returns an explicit error or failure status due to an external issue (such as an API outage or invalid permissions). |

## Notes

- Before viewing: run at least one evaluation, configure a Cloud Storage bucket for evaluation output when running offline evaluations, and authenticate the environment if using the SDK.
- Interpreting results: adaptive rubric metrics generate rubrics from the agent configuration and user prompt, each with a Pass or Fail verdict and rationale; the score is the passing rate. For static rubric metrics (for example Hallucination, Safety) the source says "These metrics return a single numerical score (0 to 1)"; check each metric's range and direction for its version in rubric-metric-details.md.
- The dashboard Evaluation subsection (Agent Platform, Agents, Deployments, agent, Dashboard tab) shows performance trends across agent versions or timeframes; agents without active Online Monitors show a zero state with a call-to-action. Failure clusters appear in the report of a completed run under Agent Platform, Agents, Evaluation, Evaluations tab.
- Recommended triage workflow (from the source): 1. start with summary metrics to identify the lowest-scoring metrics across your evaluation dataset; 2. drill into per-case results to find specific eval cases that failed; 3. generate failure clusters to identify systemic loss patterns across failures; 4. drill into traces to find the exact turn or tool call where the failure occurred (console: **Agent Platform > Agents > Deployments**, select your agent, **Traces** tab); 5. identify the root cause (a prompt problem, a tool configuration problem, or a data problem); 6. apply a targeted fix to the agent's system instructions, tool definitions, or few-shot examples; 7. re-run the evaluation and compare scores. Not in the official docs: in both summary and per-case results, check each metric's version and score direction first; for `safety_v3`, "`1` means at least one policy was violated", so start with its highest scores (rubric-metric-details.md; https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/rubric-metric-details).
- Corrected from the official docs: the SDK sample began with `from vertexai import evals, types`; google-cloud-aiplatform 2.10.0 (`vertexai/__init__.py`) exposes no `evals`, and google-cloud-agentplatform 2.10.0 (`agentplatform/__init__.py`) has none either, so only `types` is imported.
- `client.evals.generate_loss_clusters(*, eval_result, metric=None, candidate=None, config=None)` is defined in google-cloud-aiplatform 2.10.0 (`vertexai/_genai/evals.py`); its docstring says it "calls the GenerateLossClusters LRO and polls until completion".
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/view-results (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)

## Related

- [evaluate-agents.md](./evaluate-agents.md)
- [evaluate-online.md](./evaluate-online.md)
- [rubric-metric-details.md](./rubric-metric-details.md)
