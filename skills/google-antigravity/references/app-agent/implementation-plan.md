---
source: https://antigravity.google/docs/implementation-plan
---

# Implementation plan

The agent uses the implementation plan artifact to architect changes within your codebase to accomplish a task. These plans contain technical details on what revisions are necessary and are designed for you to review.

## Signature / Usage

Explicitly trigger structured planning and generate an implementation plan artifact at any time with:

```text
/plan
```

## Notes

- Available on: Antigravity App, IDE extensions (VS Code, Visual Studio, Eclipse), Antigravity IDE.
- The agent requests your review on the implementation plan before making the changes needed to complete your task, whatever your artifact review policy is. Click **Proceed** on the plan's card in the conversation to immediately continue with the agent's plan.
- Commenting: the agent often creates a plan that differs slightly from what you want. Antigravity supports commenting on these artifacts so you can provide feedback, such as reducing the scope of changes, using a different tech stack, or correcting any discrepancies.
- Your comments are attached to your next message and appear as a chip, such as **2 Comments**, above the message box. Hover over the chip to see all comments. You can still click **Proceed** to continue with the agent's plan and your comments, or send a message to give feedback instead of proceeding directly.
- Once you proceed or submit a review, the agent continues its work, either iterating on the implementation plan and requesting another review or beginning implementation.
- Source: https://antigravity.google/docs/implementation-plan (retrieved 2026-12-07)

## Related

- [plan.md](./plan.md)
- [artifact-review.md](./artifact-review.md)
- [walkthrough.md](./walkthrough.md)
- [artifacts.md](./artifacts.md)
