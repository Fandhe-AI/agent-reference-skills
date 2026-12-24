---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning
---

# About tuning Gemini models

Overview of model tuning for Gemini on Agent Platform: why to tune, tuning compared to prompt design, parameter-efficient tuning vs full fine-tuning, and the supported methods (supervised fine-tuning, preference tuning, reinforcement learning fine-tuning, tuning checkpoints, continuous tuning) with the models that support each.

## Signature / Usage

### Reward scorer types for RLFT

Reinforcement learning fine-tuning evaluates outputs with a single reward function or a weighted composite of up to 16 reward functions across four scorer types:

- String match: compares model outputs against ground-truth fields in the dataset's `references` dictionary (exact string or JSON match, with optional regular expression extraction).
- Gemini-based autorater: LLM-as-a-judge rubric returning a numeric score or structured verdict.
- Code execution: runs a custom Python `evaluate(example, response)` function in a managed sandbox environment.
- Cloud Run: sends candidate responses to a custom HTTP endpoint hosted on Cloud Run for domain-specific verification.

Rewards are evaluated on a `[-1, 1]` scale and the model updates a parameter-efficient LoRA adapter to maximize the reward.

### Select the tuning region (Google Gen AI SDK)

This page has no code of its own; the block below is the environment setup used before creating a tuning job.

Adapted (not in the official docs): the source's comment `# Use us-central1 for Gemini 2.5 and earlier models` is moved to Notes; for Gemini 3 and later set `GOOGLE_CLOUD_LOCATION` to `us` or `eu`.

```bash
# Replace PROJECT_ID with your project ID, and set GOOGLE_CLOUD_LOCATION to
# the region where the tuning job runs.
export GOOGLE_CLOUD_PROJECT=PROJECT_ID
export GOOGLE_CLOUD_LOCATION=us
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

## Options / Props

### Tuning methods

| Tuning method | How it works | Typical dataset size | Best suited for |
|---|---|---|---|
| **Supervised fine-tuning (SFT)** | Trains on labeled input-output demonstrations | Hundreds to thousands of labeled examples | Strict output formatting, classification, sentiment analysis, entity extraction, and domain-specific style or tone. |
| **Preference tuning** | Optimizes pairwise preferences (chosen vs. rejected responses) | Hundreds to thousands of preference pairs | Aligning model behavior with subjective human preferences, helpfulness, or conversational tone. Not in the official docs: the models the source lists for it (Gemini 2.5 Flash and Flash-Lite) are listed as retired (Notes), and the source lists no current model. |
| **Reinforcement learning fine-tuning (RLFT)** | Generates candidate reasoning traces and responses (`MINIMAL` or `HIGH` thinking level) and maximizes scores from up to 16 weighted reward functions | Dozens to a few hundred prompts with `references` metadata | Multi-step reasoning, complex domain rules, verifiable tasks (such as code or SQL generation), and optimizing thinking models without degrading reasoning quality. |

## Notes

- Adapted from the official docs: the source's environment example ends `GOOGLE_CLOUD_LOCATION=us` with the comment "Use us-central1 for Gemini 2.5 and earlier models"; it is kept here, for existing Gemini 2.5 jobs and models (listed as retired), not in the example.
- Models that support each method (lists from the source, retrieved 2026-12-24): supervised fine-tuning: Gemini 3.8 Flash, Gemini 3.5 Flash-Lite, Gemini 3.5 Flash, Gemini 3.1 Flash-Lite, Gemini 2.5 Pro, Gemini 2.5 Flash-Lite, Gemini 2.5 Flash; preference tuning: Gemini 2.5 Flash-Lite, Gemini 2.5 Flash; reinforcement learning fine-tuning: Gemini 3.5 Flash, Gemini 3.1 Flash-Lite; tuning checkpoints: Gemini 3.8 Flash, Gemini 3.5 Flash-Lite, Gemini 3.5 Flash, Gemini 3.1 Flash-Lite, Gemini 2.5 Pro, Gemini 2.5 Flash-Lite, Gemini 2.5 Flash; continuous tuning: Gemini 3.8 Flash, Gemini 3.5 Flash-Lite, Gemini 3.5 Flash, Gemini 3.1 Flash-Lite, Gemini 2.5 Pro, Gemini 2.5 Flash-Lite, Gemini 2.5 Flash. Listed as retired: the model versions page gives `gemini-2.5-pro`, `gemini-2.5-flash` and `gemini-2.5-flash-lite` the retirement date October 20, 2026, so do not start new jobs on them. Current: `gemini-3.8-flash` September 2, 2027 or later, `gemini-3.5-flash-lite` July 21, 2027 or later, `gemini-3.5-flash` May 19, 2027 or later, `gemini-3.1-flash-lite` May 7, 2027 or later (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-versions, retrieved 2026-11-21).
- Continuous tuning: "You can run additional supervised fine-tuning epochs on a tuned model (`SFT -> SFT`), apply reinforcement learning fine-tuning on top of a supervised fine-tuned checkpoint to combine strict formatting with enhanced reasoning (`SFT -> RLFT`), or continue training from a previous reinforcement learning checkpoint (`RLFT -> RLFT`)."
- Tuning compared to prompt design: start with prompting, then move to fine-tuning if required. Fine-tuning is most effective with labeled data (about 100 examples or more) and for complex or unique tasks. High-quality, well-labeled data matters more than quantity, and it should reflect the production prompt distribution, format and context.
- Benefits of tuning: higher quality for specific tasks, increased robustness, lower inference latency and cost due to shorter prompts.
- Parameter-efficient (adapter) tuning updates a small subset of parameters; full fine-tuning updates all parameters and demands higher computational resources for tuning and serving. Parameter-efficient tuning is more resource efficient and can adapt with a smaller dataset.
- Tuning checkpoints are chosen by epoch for supervised fine-tuning or by step interval (`checkpointInterval`) for RLFT.
- Unlike SFT, which omits intermediate thinking tokens during training, RLFT directly optimizes multi-step reasoning.
- Not in the official docs: for strict output formatting, SFT teaches the format but does not make every response match a schema; when a strict format is the contract, validate each response ([supervised-tuning.md](./supervised-tuning.md), Notes).
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/supervised-tuning/use (the source page has no code block).
- Pricing is not copied: see https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing#model-tuning.
- Product naming: Agent Platform was formerly Vertex AI.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning (retrieved 2026-11-21; supported models rechecked 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [supervised-tuning.md](./supervised-tuning.md)
- [prepare-data.md](./prepare-data.md)
- [use.md](./use.md)
- [manage-tuning-jobs.md](./manage-tuning-jobs.md)
