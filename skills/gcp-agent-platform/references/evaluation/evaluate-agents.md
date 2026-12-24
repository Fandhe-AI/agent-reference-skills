---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/evaluate-agents
---

# Evaluate your agents (Quality Flywheel)

Evaluate agents with the Gen AI evaluation service through the Google Cloud console or the Agent Platform SDK. The SDK workflow follows the Quality Flywheel: define eval cases with user simulation, run inferences to capture traces, score them with multi-turn autoraters, group failures into loss clusters and optimize the agent.

## Signature / Usage

### Before you begin

Adapted (not in the official docs): the brackets are a shell glob pattern (zsh stops with "no matches found" by default), so the requirement is quoted.

```bash
pip install "google-cloud-aiplatform[adk,evaluation]"
```

```python
import vertexai
from vertexai import Client

client = Client(project="YOUR_PROJECT_ID", location="YOUR_LOCATION")
```

### 1. Define eval cases (user simulation)

`my_agent_info` is an agent info object (for example from `types.evals.AgentInfo.load_from_agent`, see [evaluation-agents-client.md](./evaluation-agents-client.md)); the official guide does not define it.

```python
# Generate scenarios from agent info
eval_dataset = client.evals.generate_conversation_scenarios(
    agent_info=my_agent_info,
    config={
        "count": 5,
        "generation_instruction": "Generate scenarios where a user asks for a refund.",
    },
)
```

### 2. Run inferences

`my_agent` is the agent under test (for example an ADK `Agent`); the official guide does not define it either. Run the simulated scenarios only against a test agent whose side-effecting tools (refunds, order updates) are stubbed, in a test environment with test credentials, never against an agent connected to production tools (not in the official docs).

```python
# Generate behavior traces using a multi-turn user simulator
traces = client.evals.run_inference(
    agent=my_agent,
    src=eval_dataset,
    config={"user_simulator_config": {"max_turn": 5}}
)
```

### 3. Compute metrics (multi-turn autoraters)

Adapted (not in the official docs): `traces=traces` became `dataset=traces`; in google-cloud-aiplatform 2.10.0 `Evals.evaluate` has a required keyword-only `dataset` parameter and no `traces` parameter (an unknown keyword goes to `**kwargs`), so the original call raises `TypeError`; `run_inference` returns the `EvaluationDataset` that `dataset` accepts.

```python
# Evaluate the traces using multi-turn metrics
eval_result = client.evals.evaluate(
    dataset=traces,
    metrics=[
        "MULTI_TURN_TASK_SUCCESS",
        "MULTI_TURN_TOOL_USE_QUALITY"
    ]
)
```

### 4. Conduct analysis (failure clusters)

```python
# Identify the top failure patterns in the results
loss_clusters = client.evals.generate_loss_clusters(eval_result=eval_result)
```

## Options / Props

### Evaluation types

| Evaluation Type | Use Case | Frequency |
|---|---|---|
| **Rapid Evaluation** | Testing new agent logic or model changes. | Frequent (Development) |
| **Test Case Evaluation** | Regression testing against a specific dataset. | Scheduled (CI/CD) |
| **Online Monitoring** | Tracking quality of a production agent deployment. | Continuous (Production) |
| **Environment-based (Harbor) evaluation** (Preview) | Evaluating agents on multi-step stateful tasks (such as shell, file, skill, and coding tasks) in isolated Harbor sandboxes with deterministic verifier scripts and optional trajectory autoraters ([evaluate-harbor.md](./evaluate-harbor.md)). | On demand (Benchmarking) |

## Notes

- Console path (one sentence): for a deployed agent, open Agent Platform, Agents, Deployments, select the agent, the Dashboard tab, the Evaluation subsection, then New Evaluation and Run Evaluation. Detailed guides are "Run offline evaluations" and "Continuous evaluation with online monitors" (see the online monitors page).
- Replace (from the source): `YOUR_PROJECT_ID` is your Google Cloud project ID; `YOUR_LOCATION` is your cloud region, for example, `us-central1`.
- Corrected from the official docs: step 3 calls `client.evals.evaluate(traces=traces, ...)`; the SDK parameter is `dataset` (google-cloud-aiplatform 2.10.0 `vertexai/_genai/evals.py`, and the same in google-cloud-agentplatform 2.10.0).
- Left out: step 5 of the source ("use the Optimizer service to programmatically refine your agent's system instructions or tool descriptions based on the failure data") calls `client.optimizer.optimize(targets=["system_prompt"], benchmark=eval_result, tests=eval_dataset)`. Neither `vertexai.Client` (google-cloud-aiplatform 2.10.0) nor `agentplatform.Client` (google-cloud-agentplatform 2.10.0) has an `optimizer` attribute (the clients expose `prompt_optimizer`, whose `optimize(method, config)` takes different parameters), so the block is not reproduced.
- Checked in google-cloud-aiplatform 2.10.0: `generate_conversation_scenarios(*, agent_info, config, ...)` (config fields include `count` and `generation_instruction`), `run_inference(*, src, model=None, agent=None, location=None, config=None)` (config field `user_simulator_config` with `max_turn`) and `generate_loss_clusters(*, eval_result, ...)` exist; metric names given as strings such as `"MULTI_TURN_TASK_SUCCESS"` are resolved to `RubricMetric` members.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/evaluate-agents (retrieved 2026-11-21; Evaluation types table rechecked 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source writes `pip install google-cloud-aiplatform[adk,evaluation]` unquoted.

## Related

- [evaluate-harbor.md](./evaluate-harbor.md)
- [agent-evaluation.md](./agent-evaluation.md)
- [evaluate-online.md](./evaluate-online.md)
- [view-results.md](./view-results.md)
- [evaluation-agents-client.md](./evaluation-agents-client.md)
