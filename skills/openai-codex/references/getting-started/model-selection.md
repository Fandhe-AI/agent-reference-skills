# Model selection

Guidance on choosing a model and reasoning effort for ChatGPT Work and Codex. GPT-6.2 Sol is the starting point for most tasks; GPT-6.3 Astra is for complex projects.

## Signature / Usage

Starting points as listed on the page:

```text
- For most tasks in ChatGPT Work or Codex, start with GPT-6.2 Sol.
- If GPT-6.3 Astra appears in your model picker, try it for complex projects.
- Use GPT-6 Luna for small, repeatable tasks, especially simple automations that run frequently.
- Choose GPT-6.1 Terra when the task requires visual reasoning, such as navigating browser or desktop apps.
```

Recommended model and reasoning-effort pairings, as listed on the page:

```text
1. GPT-6 Luna · Low            Making small edits to files and extracting fields when the expected result is clear.
2. GPT-6 Luna · Extra high     Finding updates across apps, prioritizing follow-ups, and solving problems with clear constraints.
3. GPT-6.1 Terra · Medium      Navigating desktop apps, updating records, and making focused fixes you can verify.
4. GPT-6.2 Sol · Medium        Fixing bugs and adding features in an existing codebase, or drafting documents for review.
5. GPT-6.2 Sol · Extra high    Working through multistep tasks that need testing and revision along the way.
6. GPT-6.3 Astra · Low         Turning a clear brief into polished work that follows your existing style and conventions.
7. GPT-6.3 Astra · Medium      Revising an app to match a mockup while keeping its existing features working.
8. GPT-6.3 Astra · Extra high  Comparing conflicting studies and testing which assumptions could change your decision.
```

## Notes

- Model strengths (high-level estimates from benchmarks, independently run task examples, and user feedback): for 3D and design, software engineering, data analysis, creating deliverables, computer use, and research decisions, the page orders fit from strongest to weakest as GPT-6.3 Astra, GPT-6.2 Sol, GPT-6.1 Terra, GPT-6 Luna.
- Availability, tools, reasoning settings, and usage limits differ by product and model version. See the models available in ChatGPT and the API model catalog (`https://developers.openai.com/api/docs/models`; GPT-6.1 Sol: `https://developers.openai.com/api/docs/models/gpt-6.1-sol`).
- The page also embeds an interactive model overview and a model recommender (`ModelRecommender`: choose a task and a priority to get a suggested model and reasoning effort); their content is not present in the markdown source and is not reproduced here.
- Experiment: consider how often the workflow runs, how quickly you need the result, how the output will be used, and how important quality is. Compare results on the same inputs and keep the lightest setting that meets your quality bar.
- Source: https://learn.chatgpt.com/docs/model-selection (retrieved 2026-12-23).

## Related

- [Models](./models.md)
- [Codex CLI](./cli.md)
