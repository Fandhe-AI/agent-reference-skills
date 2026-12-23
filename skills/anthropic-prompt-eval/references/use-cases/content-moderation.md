<!-- source: https://platform.claude.com/docs/en/about-claude/use-case-guides/content-moderation / last verified: 2026-12-23 -->

# Content moderation

Guide to moderating user-generated content within an application using Claude. For guardrails on Claude's own interactions, see the [guardrails guide](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations) instead. See the [content moderation cookbook](https://platform.claude.com/cookbook/misc-building-moderation-filter) for a worked example.

## Signature / Usage

```python
def moderate_message(message, unsafe_categories):
    # Convert the unsafe categories into a string, with each category on a new line
    unsafe_category_str = "\n".join(unsafe_categories)

    # Construct the prompt for Claude, including the message and unsafe categories
    assessment_prompt = f"""
    Determine whether the following message warrants moderation,
    based on the unsafe categories outlined below.

    Message:
    <message>{message}</message>

    Unsafe Categories:
    <categories>
    {unsafe_category_str}
    </categories>

    Respond with ONLY a JSON object, using the format below:
    {{
    "violation": <Boolean field denoting whether the message should be moderated>,
    "categories": [Comma-separated list of violated categories],
    "explanation": [Optional. Only include if there is a violation.]
    }}
Do not include markdown formatting or code fences in your response."""

    # Send the request to Claude for content moderation
    response = client.messages.create(
        model="claude-haiku-4-5-20251001",  # Using the Haiku model for lower costs
        max_tokens=200,
        messages=[{"role": "user", "content": assessment_prompt}],
    )

    # Parse the JSON response from Claude
    text_block = next(block for block in response.content if block.type == "text")
    assessment = json.loads(text_block.text)

    # Extract the violation status from the assessment
    contains_violation = assessment["violation"]

    # If there's a violation, get the categories and explanation; otherwise, use empty defaults
    violated_categories = assessment.get("categories", []) if contains_violation else []
    explanation = assessment.get("explanation") if contains_violation else None

    return contains_violation, violated_categories, explanation
```

## Notes

- All Claude models have built-in safety behaviors and may still flag content deemed particularly dangerous per the [Acceptable Use Policy](https://www.anthropic.com/legal/aup), regardless of prompt instructions.
- Source: <https://platform.claude.com/docs/en/about-claude/use-case-guides/content-moderation> (retrieved 2026-12-23).
- Model choice trades off cost vs. accuracy. Official estimate for a platform receiving 1B posts per month (100 characters per post, input 28.6B tokens, 3% flagged, 50 output tokens per flagged message, output 1.5B tokens): Claude Haiku 5.5 at $0.10/MTok input and $0.50/MTok output is $3,610 USD per month; Claude Opus 5 and Claude Opus 4.8 at $5.00 / $25.00 are $180,500 USD per month each.
- The official prose recommends Claude Haiku 5.5, but the code examples on the page still use `claude-haiku-4-5-20251001` (the model ID is kept as in the source and not normalized).
- Instead of binary flag/no-flag, define multiple risk levels (e.g. 0–3) to allow automatic blocking of high-risk content while routing medium-risk content to human review.
- Advanced techniques: pair each unsafe category with a detailed definition to sharpen borderline decisions; batch multiple messages into a single prompt to reduce cost when real-time moderation isn't required.

## Related

- [Overview](./overview.md)
- [Classification](./classification.md)
