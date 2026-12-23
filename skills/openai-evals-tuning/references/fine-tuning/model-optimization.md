# Model Optimization (overview)

Top-level workflow for improving LLM output quality in the OpenAI platform: evals to measure performance, prompt engineering to add context/instructions, and fine-tuning when task-specific training is needed.

> **Shut down (December 15, 2026):** the self-serve fine-tuning API and the Fine-tuning dashboard tab are no longer available. `/v1/fine_tuning/jobs` (and subpaths) returns HTTP 410, so jobs can't be created or looked up and job history is gone. Existing fine-tuned models (list them with `GET /v1/models`) keep serving inference until their base model shuts down. The procedure below is kept as historical reference. Source: https://developers.openai.com/api/docs/deprecations (retrieved 2026-12-23).

## Workflow

1. Establish baseline metrics with evals, using representative test data.
2. Craft effective prompts: relevant context, clear instructions, example outputs (few-shot). Start with `gpt-6-astra` for new work, and use the reasoning model guidance to tune outcome-level instructions, reasoning effort, and verbosity.
3. Consider fine-tuning when specialized task performance is still insufficient after prompt engineering.
4. Measure results against the test dataset.
5. Iterate continuously based on evaluation feedback.

## Fine-Tuning Methods (summary)

| Method | Best for | Supported models | Page |
|--------|----------|------------------|------|
| Supervised Fine-Tuning (SFT) | Classification, format-specific generation, correcting instruction-following failures | `gpt-4.1-2025-04-14`, `gpt-4.1-mini-2025-04-14`, `gpt-4.1-nano-2025-04-14` | [supervised-fine-tuning.md](./supervised-fine-tuning.md) |
| Vision Fine-Tuning | Image understanding tasks | `gpt-4o-2024-08-06` | [vision-fine-tuning.md](./vision-fine-tuning.md) |
| Direct Preference Optimization (DPO) | Tone/style refinement via preferred vs non-preferred response pairs | `gpt-4.1-2025-04-14`, `gpt-4.1-mini-2025-04-14`, `gpt-4.1-nano-2025-04-14` | [direct-preference-optimization.md](./direct-preference-optimization.md) |
| Reinforcement Fine-Tuning (RFT) | Complex reasoning tasks with gradeable, verifiable answers (reasoning models only) | `o4-mini-2025-04-16` | [reinforcement-fine-tuning.md](./reinforcement-fine-tuning.md) |

## Notes

- Timeline: no new organizations could start fine-tuning from May 7, 2026, restrictions tightened on July 2, 2026, and the self-serve API and dashboard shut down on December 15, 2026. After the shutdown, `/checkpoints/{fine_tuned_model_checkpoint}/permissions` and `/model_limits` under `/v1/fine_tuning` also return HTTP 410; existing checkpoint permissions remain, and revoking them requires contacting Support. Files saved by ID can still be downloaded.
- Source: https://developers.openai.com/api/docs/deprecations (fetched 2026-12-10; section "Update to OpenAI's self-serve fine-tuning")
- Base model shutdowns (deprecations page): `gpt-4.1-nano-2025-04-14` and `o4-mini-2025-04-16` on 2026-10-23 (date passed as of 2026-11-14); `gpt-4o-2024-08-06`, `gpt-4.1-2025-04-14`, `gpt-4.1-mini-2025-04-14` on 2027-01-14. Fine-tuned versions follow the same schedule as their base models.
- Evals (not covered in this category — see the `evals` scope) should be set up before investing in fine-tuning.

## Related

- [fine-tuning-best-practices.md](./fine-tuning-best-practices.md)
- [prompt-optimizer.md](./prompt-optimizer.md)
