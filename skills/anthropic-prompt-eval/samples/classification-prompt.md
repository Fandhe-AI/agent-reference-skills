<!-- source: https://platform.claude.com/docs/en/about-claude/use-case-guides/ticket-routing, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-haiku-5-5, https://platform.claude.com/docs/en/about-claude/model-deprecations / last verified: 2026-12-23 -->

# Classification prompt with evaluation workflow

Route customer support tickets by intent using a fast model, then measure accuracy with exact-match evaluation.

Adapted (not in the official docs): shortened prompt with a category list, plus a small exact-match evaluation loop built on the ticket routing guide.

```python
import re
import anthropic

client = anthropic.Anthropic()
DEFAULT_MODEL = "claude-haiku-5-5"

def classify_support_request(ticket_contents):
    classification_prompt = f"""You will be acting as a customer support ticket
    classification system. Analyze the request and output a one-sentence summary
    of it inside <summary> tags, then the intent inside <intent> tags.

    Categories: Technical issue, Account management, Product information,
    Feedback, Order-related.

    <request>{ticket_contents}</request>
    """
    message = client.messages.create(
        model=DEFAULT_MODEL,
        max_tokens=2048,
        output_config={"effort": "low"},
        messages=[{"role": "user", "content": classification_prompt}],
    )
    if message.stop_reason == "refusal":
        raise RuntimeError("Claude declined to classify this ticket.")
    text = next((block.text for block in message.content if block.type == "text"), "")
    summary_match = re.search(r"<summary>(.*?)</summary>", text, re.DOTALL)
    intent_match = re.search(r"<intent>(.*?)</intent>", text, re.DOTALL)
    summary = summary_match.group(1).strip() if summary_match else ""
    intent = intent_match.group(1).strip() if intent_match else ""
    return summary, intent


def evaluate_exact_match(model_output, correct_answer):
    return model_output.strip().lower() == correct_answer.lower()


tickets = [
    {"text": "My password reset link keeps expiring before I can use it.", "intent": "Technical issue"},
    {"text": "I want to update the billing email on my account.", "intent": "Account management"},
]
results = []
needs_review = 0
for ticket in tickets:
    try:
        _, intent = classify_support_request(ticket["text"])
    except RuntimeError:
        # A declined ticket counts as a wrong classification; route it to a human
        intent = ""
        needs_review += 1
    results.append(evaluate_exact_match(intent, ticket["intent"]))
accuracy = sum(results) / len(results)
print(f"Routing accuracy: {accuracy * 100}% (needs review: {needs_review})")
```

## Notes

- Adapted from the official ticket routing guide: the prompt is shortened and the evaluation loop is a small stand-in for the guide's evaluation function.
- `effort: "low"` is the Haiku 5.5 level the official guide uses for ticket routing. `temperature` is omitted: `temperature` / `top_p` / `top_k` are removed in API version `2026-10-21` and return a 400 error there; earlier API versions return it when they are set to a non-default value on Claude 4.7 and later models and Claude Mythos Preview (model-deprecations page).
- Thinking is on by default on Haiku 5.5 and counts toward `max_tokens`, so the text block is read by type.
- A declined request returns `stop_reason: "refusal"`; Haiku 5.5 has no server-side fallback, so handle it in the client. As in the guide, the evaluation counts it as a wrong classification.
- The prompt asks for a summary, not the model's reasoning, because a prompt asking a model to write its reasoning can be declined.
- Categories must be clear and well-scoped — routing accuracy is directly proportional to how well-defined the category list is. Wire the exact-match evaluator into a held-out labeled ticket set (see `eval-rubric-workflow.md`).
- Source: <https://platform.claude.com/docs/en/about-claude/use-case-guides/ticket-routing>, <https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-haiku-5-5>, <https://platform.claude.com/docs/en/about-claude/model-deprecations> (retrieved 2026-12-23).
