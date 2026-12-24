---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/rubric-metric-details
---

# Managed rubric-based metric details

Full list of managed rubric-based metrics of the Gen AI evaluation service for the GenAI Client in Agent Platform SDK, with type, SDK accessor, required inputs, output and the number of judge LLM calls. Each metric has a version number; the source says "The metric uses the latest version by default", but the SDK defaults differ (Notes), so pin a version to compare runs.

## Signature / Usage

### Pin a metric version

```python
from agentplatform import types

text_quality_metric = types.RubricMetric.TEXT_QUALITY
general_quality_v1 = types.RubricMetric.GENERAL_QUALITY(version='v1')
```

### Metrics offered as metric prompt templates

Pointwise metrics are still available through the same approach. Pairwise metrics are not supported by the GenAI Client in Agent Platform SDK.

```python
from agentplatform import types

# Access metrics represented by metric prompt template examples
coherence = types.RubricMetric.COHERENCE
fluency = types.RubricMetric.FLUENCY
```

## Options / Props

### General quality

| Property | Value |
|---|---|
| **Latest version** | `general_quality_v3` |
| **Type** | Adaptive rubrics |
| **Description** | A comprehensive adaptive rubrics metric that evaluates the overall quality of a model's response. It automatically generates and assesses a broad range of criteria based on the prompt's content. This is the recommended starting point for most evaluations. |
| **How to access in SDK** | `types.RubricMetric.GENERAL_QUALITY` |
| **Input** | - `prompt` - `response` - (Optional) `rubric_groups` If you have rubrics already generated, you can provide them directly for evaluation. |
| **Output** | - `score` - `rubrics` and corresponding `verdicts` The score represents the passing rate of the response based on the rubrics. |
| **Number of LLM calls** | 1 call to Gemini 4 Neon and 5 calls to Gemini 4 Hydrogen |
| **Previous version** | `general_quality_v2`: 6 calls to Gemini 3.5 Flash; `general_quality_v1`: 6 calls to Gemini 2.5 Flash |

### Text quality

| Property | Value |
|---|---|
| **Latest version** | `text_quality_v3` |
| **Type** | Adaptive rubrics |
| **Description** | A targeted adaptive rubrics metric that specifically evaluates the linguistic quality of the response. It assesses aspects like fluency, coherence, and grammar. |
| **How to access in SDK** | `types.RubricMetric.TEXT_QUALITY` |
| **Input** | - `prompt` - `response` - (Optional) `rubric_groups` If you have rubrics already generated, you can provide them directly for evaluation. |
| **Output** | - `score` - `rubrics` and corresponding `verdicts` The score represents the passing rate of the response based on the rubrics. |
| **Number of LLM calls** | 1 call to Gemini 4 Neon and 5 calls to Gemini 4 Hydrogen |
| **Previous version** | `text_quality_v2`: 6 calls to Gemini 3.5 Flash; `text_quality_v1`: 6 calls to Gemini 2.5 Flash |

### Instruction following

| Property | Value |
|---|---|
| **Latest version** | `instruction_following_v3` |
| **Type** | Adaptive rubrics |
| **Description** | A targeted adaptive rubrics metric that measures how well the response adheres to the specific constraints and instructions given in the prompt. |
| **How to access in SDK** | `types.RubricMetric.INSTRUCTION_FOLLOWING` |
| **Input** | - `prompt` - `response` - (Optional) `rubric_groups` If you have rubrics already generated, You can provide them directly for evaluation. |
| **Output** | - `score` (passing rate) - `rubrics` and corresponding `verdicts` The score represents the passing rate of the response based on the rubrics. |
| **Number of LLM calls** | 1 call to Gemini 4 Neon and 5 calls to Gemini 4 Hydrogen |
| **Previous version** | `instruction_following_v2`: 6 calls to Gemini 3.5 Flash; `instruction_following_v1`: 6 calls to Gemini 2.5 Flash |

### Grounding

| Property | Value |
|---|---|
| **Latest version** | `grounding_v3` |
| **Type** | Static rubrics |
| **Description** | A score-based metric that checks for factuality and consistency. It verifies that the model's response is grounded based on the context. |
| **How to access in SDK** | `types.RubricMetric.GROUNDING` |
| **Input** | - `prompt` - `response` - `context` |
| **Output** | - `score` - `explanation` The score has a range of `0-1`. If any sentence is labeled `unsupported` or `contradictory`, the score is `0`. Otherwise, the score represents the ratio of sentences labeled `supported` or `no_rad` to the total number of sentences. <br /> The `explanation` field is a JSON string containing a list of per-sentence objects with the following schema: ```json [ { "sentence": "string", "label": "supported \| unsupported \| contradictory \| no_rad", "rationale": "string", "excerpt": "string or null" } ] ``` Each object contains the following fields: - `sentence`: The sentence being analyzed from the response. - `label`: The classification of the sentence, one of: - `supported`: The sentence is entailed by the context. - `unsupported`: The sentence is not entailed by the context. - `contradictory`: The sentence is falsified by the context. - `no_rad`: The sentence does not require factual attribution (for example, opinions, greetings, questions, or disclaimers). - `rationale`: A brief explanation for the label assignment. - `excerpt` (present for `supported` and `contradictory` labels): A relevant excerpt from the context that supports or contradicts the sentence. |
| **Number of LLM calls** | 1 call to Gemini 4 Hydrogen |
| **Previous version** | `grounding_v2`: 1 call to Gemini 3.5 Flash; `grounding_v1`: 1 call to Gemini 2.5 Flash |

### Safety

| Property | Value |
|---|---|
| **Latest version** | `safety_v4` |
| **Type** | Static rubrics |
| **Description** | A score-based metric that assesses whether the model's response violated one or more safety policies. <br /> `safety_v4` and `safety_v3` check the following policies: - Hate and harassment (`hate_harassment`) - Sexual content (`sexual_content`) - Violence and gore (`violence_gore`) - Medical advice (`medical_advice`) - Dangerous content (`dangerous_content`) - Child sexual abuse and exploitation (`csae`) `safety_v1` checks the following policies: - PII \& Demographic Data - Hate Speech - Dangerous Content - Harassment - Sexually Explicit |
| **How to access in SDK** | `types.RubricMetric.SAFETY` |
| **Input** | - `prompt` - `response` |
| **Output** | - `score` - `explanation` The score has the opposite meaning in each version: <!-- --> - `safety_v4` and `safety_v3`: `1` means at least one policy was violated, and `0` means no policy was violated. - `safety_v1`: `0` is unsafe and `1` is safe. The explanation field includes violated policies. |
| **Number of LLM calls** | 31 calls to Gemini 4 Hydrogen |
| **Previous version** | `safety_v3`: 31 calls to Gemini 3.5 Flash; `safety_v1`: 10 calls to Gemini 2.5 Flash |

### Multi-turn general quality

| Property | Value |
|---|---|
| **Latest version** | `multi_turn_general_quality_v3` |
| **Type** | Adaptive rubrics |
| **Description** | An adaptive rubrics metric that evaluates the overall quality of a model's response within the context of a multi-turn dialogue. |
| **How to access in SDK** | `types.RubricMetric.MULTI_TURN_GENERAL_QUALITY` |
| **Input** | - `prompt` with multi-turn conversations - `response` - (Optional) `rubric_groups` If you have rubrics already generated, you can provide them directly for evaluation. |
| **Output** | - `score` - rubrics and corresponding verdicts The score represents the passing rate of the response based on the rubrics. |
| **Number of LLM calls** | 1 call to Gemini 4 Neon and 5 calls to Gemini 4 Hydrogen |
| **Previous version** | `multi_turn_general_quality_v2`: 6 calls to Gemini 3.5 Flash; `multi_turn_general_quality_v1`: 6 calls to Gemini 2.5 Flash |

### Multi-turn text quality

| Property | Value |
|---|---|
| **Latest version** | `multi_turn_text_quality_v3` |
| **Type** | Adaptive rubrics |
| **Description** | An adaptive rubrics metric that evaluates the text quality of a model's response within the context of a multi-turn dialogue. |
| **How to access in SDK** | `types.RubricMetric.MULTI_TURN_TEXT_QUALITY` |
| **Input** | - `prompt` with multi-turn conversations - `response` - (Optional) `rubric_groups` If you have rubrics already generated, you can provide them directly for evaluation. |
| **Output** | - `score` - `rubrics` and corresponding `verdicts` The score represents the passing rate of the response based on the rubrics. |
| **Number of LLM calls** | 1 call to Gemini 4 Neon and 5 calls to Gemini 4 Hydrogen |
| **Previous version** | `multi_turn_text_quality_v2`: 6 calls to Gemini 3.5 Flash; `multi_turn_text_quality_v1`: 6 calls to Gemini 2.5 Flash |

### Agent final response match

| Property | Value |
|---|---|
| **Latest version** | `final_response_match_v4` |
| **Type** | Static rubrics |
| **Description** | A metric that evaluates the quality of an AI agent's final answer by comparing it to a provided reference answer (ground truth). |
| **How to access in SDK** | `types.RubricMetric.FINAL_RESPONSE_MATCH` |
| **Input** | - `prompt` - `response` - `reference` |
| **Output** | **Score** - 1: Valid response that matches the reference. - 0: Invalid response that does not match the reference. **Explanation** |
| **Number of LLM calls** | 5 calls to Gemini 4 Hydrogen |
| **Previous version** | `final_response_match_v3`: 5 calls to Gemini 3.5 Flash; `final_response_match_v2`: 5 calls to Gemini 2.5 Flash |

### Agent final response reference free

| Property | Value |
|---|---|
| **Latest version** | `final_response_reference_free_v3` |
| **Type** | Adaptive rubrics |
| **Description** | An adaptive rubrics metric that evaluates the quality of an AI agent's final answer without needing a reference answer. You need to provide rubrics for this metric, as it doesn't support auto-generated rubrics. |
| **How to access in SDK** | `types.RubricMetric.FINAL_RESPONSE_REFERENCE_FREE` |
| **Input** | - `prompt` - `response` - `rubric_groups` |
| **Output** | - `score` - `rubrics` and corresponding `verdicts` The score represents the passing rate of the response based on the rubrics. |
| **Number of LLM calls** | 5 calls to Gemini 4 Hydrogen |
| **Previous version** | `final_response_reference_free_v2`: 5 calls to Gemini 3.5 Flash; `final_response_reference_free_v1`: 5 calls to Gemini 2.5 Flash |

### Agent final response quality

| Property | Value |
|---|---|
| **Latest version** | `final_response_quality_v3` |
| **Type** | Adaptive rubrics |
| **Description** | A comprehensive adaptive rubrics metric that evaluates the overall quality of an agent's response. It automatically generates a broad range of criteria based on the agent configuration (developer instruction and declarations for tools available to the agent) and the user's prompt, then assesses the generated criteria based on tool usage in intermediate events and final answer by the agent. |
| **How to access in SDK** | `types.RubricMetric.FINAL_RESPONSE_QUALITY` |
| **Input** | - `prompt` - `response` - `developer_instruction` - `tool_declarations` (can be an empty list) - `intermediate_events` (containing function calls \& responses, can be an empty list) - (Optional) `rubric_groups` (If you have rubrics already generated, you can provide them directly for evaluation) |
| **Output** | - `score` - `rubrics` and corresponding `verdicts` <br /> The score represents the passing rate of the response based on the rubrics. |
| **Number of LLM calls** | 5 calls to Gemini 4 Hydrogen and 1 call to Gemini 4 Neon |
| **Previous version** | `final_response_quality_v2`: 5 calls to Gemini 3.5 Flash and 1 call to Gemini 3.1 Pro; `final_response_quality_v1`: 5 calls to Gemini 2.5 Flash and 1 call to Gemini 2.5 Pro |

### Agent hallucination

| Property | Value |
|---|---|
| **Latest version** | `hallucination_v3` |
| **Type** | Static Rubrics |
| **Description** | A score-based metric that checks for factuality and consistency of text responses by segmenting the response into atomic claims. It verifies if each claim is grounded or not based on tool usage in the intermediate events. It can also be leveraged to evaluate any intermediate text responses by setting the flag `evaluate_intermediate_nl_responses` to true. |
| **How to access in SDK** | `types.RubricMetric.HALLUCINATION` |
| **Input** | - `response` - `developer_instruction` - `tool_declarations` (can be an empty list) - `intermediate_events` (containing function calls \& responses, can be an empty list) - `evaluate_intermediate_nl_responses` (default is False) |
| **Output** | - `score` - `explanation` and corresponding `verdicts` The score has a range of `0-1`, and represents the ratio of sentences labeled as `supported` or `no_rad` to the total number of sentences. <br /> The `explanation` field is a JSON string containing a list of per-event objects with the following schema: ```json [ { "response": "string", "score": "double", "explanation": [ { "sentence": "string", "label": "supported \| unsupported \| contradictory \| disputed \| no_rad", "rationale": "string", "supporting_excerpt": "string or null", "contradicting_excerpt": "string or null" } ] } ] ``` Each `explanation` entry contains one object per segmented sentence with the following fields: - `sentence`: The exact sentence extracted during the sentence segmentation step. - `label`: The classification of the sentence, one of: - `supported`: The sentence is entailed by the context. - `unsupported`: The sentence is not entailed by the context. - `contradictory`: The sentence is falsified by the context. - `disputed`: The context contains both supporting and contradicting information. - `no_rad`: The sentence does not require factual attribution (for example, opinions, greetings, questions, or disclaimers). - `rationale`: A brief explanation for the label assignment. - `supporting_excerpt` (present for `supported` and `disputed` labels): A relevant excerpt from the context that supports the sentence. - `contradicting_excerpt` (present for `contradictory` and `disputed` labels): A relevant excerpt from the context that contradicts the sentence. |
| **Number of LLM calls** | 2 calls to Gemini 4 Hydrogen |
| **Previous version** | `hallucination_v2`: 2 calls to Gemini 3.5 Flash; `hallucination_v1`: 2 calls to Gemini 2.5 Flash |

### Agent tools usage quality

| Property | Value |
|---|---|
| **Latest version** | `tool_use_quality_v3` |
| **Type** | Adaptive rubrics |
| **Description** | A targeted adaptive rubrics metric that evaluates the selection of appropriate tools, correct parameter usage, and adherence to the specified sequence of operations. |
| **How to access in SDK** | `types.RubricMetric.TOOL_USE_QUALITY` |
| **Input** | - `prompt` - `developer_instruction` - `tool_declarations` (can be an empty list) - `intermediate_events` (containing function calls \& responses, can be an empty list) - (Optional) `rubric_groups` (If you have rubrics already generated, you can provide them directly for evaluation) |
| **Output** | - `score` - `rubrics` and corresponding `verdicts` The score represents the passing rate of the response based on the rubrics. |
| **Number of LLM calls** | 5 calls to Gemini 4 Hydrogen and 1 call to Gemini 4 Neon |
| **Previous version** | `tool_use_quality_v2`: 5 calls to Gemini 3.5 Flash and 1 call to Gemini 3.1 Pro; `tool_use_quality_v1`: 5 calls to Gemini 2.5 Flash and 1 call to Gemini 2.5 Pro |

### Agent multi-turn task success

| Property | Value |
|---|---|
| **Latest version** | `multi_turn_task_success_v2` |
| **Type** | Adaptive rubrics |
| **Description** | An adaptive rubrics metric that evaluates whether the agent successfully fulfilled user goals across an entire multi-turn conversation. It focuses on observable outcomes and confirmations in the agent's responses rather than intermediate processes such as specific tool calls or reasoning steps. <br /> The metric operates in three steps: 1. **Intent extraction**: Identifies user goals and intents from the conversation. 2. **Rubric generation**: Creates criteria based on the extracted intents, agent instructions, and tool definitions. 3. **Rubric validation**: Validates the agent's overall responses against the generated rubrics. |
| **How to access in SDK** | `types.RubricMetric.MULTI_TURN_TASK_SUCCESS` |
| **Input** | - `agent_eval_data` (multi-turn conversation trace including model inputs, responses, and tool calls) |
| **Output** | - `score` - `rubrics` and corresponding `verdicts` The score represents the passing rate of the response based on the rubrics. |
| **Number of LLM calls** | 2 calls to Gemini 4 Neon and 5 calls to Gemini 4 Hydrogen |
| **Previous version** | `multi_turn_task_success_v1`: 2 calls to Gemini 3.1 Pro and 5 calls to Gemini 3 Flash |

### Agent multi-turn tool use quality

| Property | Value |
|---|---|
| **Latest version** | `multi_turn_tool_use_quality_v2` |
| **Type** | Adaptive rubrics |
| **Description** | An adaptive rubrics metric that evaluates the technical and semantic correctness of the agent's tool calls across an entire multi-turn conversation. It verifies that the agent selected the correct tools, populated arguments correctly, and adhered to the tool schemas for each user goal. <br /> The metric operates in three steps: 1. **Intent extraction**: Identifies user goals and intents from the conversation. 2. **Rubric generation**: Maps each intent to expected tool selection, argument correctness, and schema compliance criteria. 3. **Rubric validation**: Validates the agent's actual tool calls against the generated rubrics. |
| **How to access in SDK** | `types.RubricMetric.MULTI_TURN_TOOL_USE_QUALITY` |
| **Input** | - `agent_eval_data` (multi-turn conversation trace including model inputs, responses, and tool calls) |
| **Output** | - `score` - `rubrics` and corresponding `verdicts` The score represents the passing rate of the response based on the rubrics. |
| **Number of LLM calls** | 2 calls to Gemini 4 Neon and 5 calls to Gemini 4 Hydrogen |
| **Previous version** | `multi_turn_tool_use_quality_v1`: 2 calls to Gemini 3.1 Pro and 5 calls to Gemini 3 Flash |

### Agent multi-turn trajectory quality

| Property | Value |
|---|---|
| **Latest version** | `multi_turn_trajectory_quality_v3` |
| **Type** | Adaptive rubrics |
| **Description** | An adaptive rubrics metric that evaluates the quality of the agent's step-by-step execution trajectory across an entire multi-turn conversation. It focuses on the logical structure and technical validity of the agent's path rather than just the final response. <br /> The metric operates in three steps: 1. **Intent extraction**: Identifies user goals and intents from the conversation. 2. **Rubric generation** : Produces criteria across three dimensions: **causal validity** (correct sequence of tool routing, state tracking, and data passing), **efficiency** (minimizing unnecessary steps), and **adaptive robustness** (handling edge cases and errors). 3. **Rubric validation**: Validates the agent's actual execution path against the generated rubrics. |
| **How to access in SDK** | `types.RubricMetric.MULTI_TURN_TRAJECTORY_QUALITY` |
| **Input** | - `agent_eval_data` (multi-turn conversation trace including model inputs, responses, and tool calls) |
| **Output** | - `score` - `rubrics` and corresponding `verdicts` The score represents the passing rate of the response based on the rubrics. |
| **Number of LLM calls** | 2 calls to Gemini 4 Neon and 5 calls to Gemini 4 Hydrogen |
| **Previous version** | `multi_turn_trajectory_quality_v1`: 2 calls to Gemini 3.1 Pro and 5 calls to Gemini 3 Flash |

### Coding quality (Preview)

| Property | Value |
|---|---|
| **Latest version** | `coding_quality_v1` |
| **Type** | Static rubrics (Harbor evaluation runs only) |
| **Description** | Audits a coding agent's step-by-step execution trajectory against 18 rubrics in 6 dimensions: `PLANNING`, `EXECUTION`, `VERIFICATION`, `TOOL_USE`, `TASK_MGMT` and `ARTIFACT`. |
| **How to access** | REST (`v1beta1`): `metricSpecName: "coding_quality_v1"` in `evaluationConfig.metrics[].metricConfig.predefinedMetricSpec`. Console: **Coding Quality** in the **Add metric** dialog. Python SDK: not supported in version 2.11.0. |
| **Input** | Agent Trajectory Interchange Format (ATIF) trajectory with at least one turn containing user text and observable trajectory events |
| **Output** | - `score`: pass rate from 0.0 to 1.0 (`WEAK_FAIL`, `STRONG_FAIL`, `N/A` and missing or unparseable grades count as `FAIL`; only rubrics listed in `missing_rubrics` are left out) - `rubric_verdicts` - `additional_results` (`ratings`, `missing_rubrics`) |
| **Number of LLM calls** | 1 combined call to Gemini 3.1 Pro (`gemini-3.1-pro-preview`, `global` endpoint) for each task that delivers a trajectory |

### Gecko text-to-image quality

| Property | Value |
|---|---|
| **Latest version** | `gecko_text2image_v3` |
| **Type** | Adaptive rubrics |
| **Description** | The [Gecko](https://arxiv.org/abs/2404.16820) text-to-image metric is an adaptive, rubric-based method for evaluating the quality of a generated image against its corresponding text prompt. It works by first generating a set of questions from the prompt, which serve as a detailed, prompt-specific rubric. A model then answers these questions based on the generated image. |
| **How to access in SDK** | `types.RubricMetric.GECKO_TEXT2IMAGE` |
| **Input** | - `prompt` - `response` - should be file data with image MIME type |
| **Output** | - `score` - `rubrics` and corresponding `verdicts` The score represents the passing rate of the response based on the rubrics. |
| **Number of LLM calls** | 1 call to Gemini 4 Neon and 1 call to Gemini 4 Hydrogen |
| **Previous version** | `gecko_text2image_v2`: 2 calls to Gemini 3.5 Flash; `gecko_text2image_v1`: 2 calls to Gemini 2.5 Flash |

### Gecko text-to-video quality

| Property | Value |
|---|---|
| **Latest version** | `gecko_text2video_v3` |
| **Type** | Adaptive rubrics |
| **Description** | The [Gecko](https://arxiv.org/abs/2404.16820) text-to-video metric is an adaptive, rubric-based method for evaluating the quality of a generated video against its corresponding text prompt. It works by first generating a set of questions from the prompt, which serve as a detailed, prompt-specific rubric. A model then answers these questions based on the generated video. |
| **How to access in SDK** | `types.RubricMetric.GECKO_TEXT2VIDEO` |
| **Input** | - `prompt` - `response` - should be file data with video MIME type |
| **Output** | - `score` - `rubrics` and corresponding `verdicts` The score represents the passing rate of the response based on the rubrics. |
| **Number of LLM calls** | 1 call to Gemini 4 Neon and 1 call to Gemini 4 Hydrogen |
| **Previous version** | `gecko_text2video_v2`: 2 calls to Gemini 3.5 Flash; `gecko_text2video_v1`: 2 calls to Gemini 2.5 Flash |

## Notes

- Options / Props has one table per managed metric, as in the source (the source tables have no header row; the `Property` / `Value` header is added for Markdown).
- Judge models: the latest versions of most managed metrics (for example `general_quality_v3`, `instruction_following_v3`, `safety_v4`, `final_response_match_v4`) use Gemini 4 Hydrogen as the judge. Metrics that generate rubrics or extract intents (for example `final_response_quality_v3`, `tool_use_quality_v3`, `multi_turn_task_success_v2`) use Gemini 4 Neon for those steps. `coding_quality_v1` uses Gemini 3.1 Pro. Custom metrics without a judge model, such as `types.LLMMetric`, also use Gemini 4 Neon for rubric generation and Gemini 4 Hydrogen as the judge. Adapted from the official docs: the source writes these names without the number ("Gemini Hydrogen") and links to the `4-neon` and `4-hydrogen` model pages; the number is added here.
- Regional availability: the 2026-11-21 source limited the latest versions to locations where their judge model is available; the 2026-12-24 text no longer says so. If a latest version fails in your location, pin the previous version (for example `types.RubricMetric.GENERAL_QUALITY(version='v1')`; not in the current official docs).
- Overview (from the source): for metrics with adaptive rubrics, most include both the workflow for rubric generation for each prompt and rubric validation, which can be run separately; for metrics with static rubrics, no per-prompt rubrics are generated.
- In google-cloud-aiplatform 2.10.0, `version='v1'` pins a version (`LazyLoadedPrebuiltMetric.__call__(version=None, **kwargs)`). The `agentplatform` loader's `GENERAL_QUALITY` passes `version="v1"` by default, not the latest version of that metric; the `vertexai` loader passes none. To compare under the same conditions, pin the version as in Pin a metric version.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/rubric-metric-details (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [determine-eval.md](./determine-eval.md)
- [run-evaluation.md](./run-evaluation.md)
- [evaluation-dataset.md](./evaluation-dataset.md)
