<!-- source: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices / last verified: 2026-12-23 -->

# Prompt template structure

Combine a role system prompt with XML-tagged context, instructions, and few-shot examples in a single reusable template.

Adapted (not in the official docs): this template is composed from the techniques on the best-practices page; the page has no single combined example.

```python
import anthropic

client = anthropic.Anthropic()

SYSTEM = "You are a senior technical writer who produces concise, accurate API documentation."

EXAMPLES = """
<examples>
<example>
<input>A function that retries a failed HTTP request up to 3 times with exponential backoff.</input>
<output>
<summary>Retries a failed request with exponential backoff, up to 3 attempts.</summary>
<parameters>
- request: the HTTP request to send
- max_retries: maximum retry attempts (default 3)
</parameters>
</output>
</example>
</examples>
"""

def build_prompt(instructions, context, user_input):
    return f"""{instructions}

<context>
{context}
</context>

{EXAMPLES}

<input>
{user_input}
</input>

Write the final answer inside <output> tags.
"""

message = client.messages.create(
    model="claude-opus-5-6",
    max_tokens=4096,  # thinking counts toward max_tokens
    thinking={"type": "adaptive", "display": "summarized"},
    system=SYSTEM,
    messages=[{
        "role": "user",
        "content": build_prompt(
            instructions="Document the following function for an internal API reference.",
            context="Target audience: backend engineers unfamiliar with this codebase.",
            user_input="def fetch(url, retries=3): ...",
        ),
    }],
)

text = next(b.text for b in message.content if b.type == "text")
reasoning = [b.thinking for b in message.content if b.type == "thinking"]
```

## Notes

- Adapted (not in the official docs): the template combines separate techniques from the source page.
- Source: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices (retrieved 2026-12-23).
- Wrap distinct content types (`<context>`, `<examples>`, `<input>`) in their own XML tags so Claude parses a multi-part prompt unambiguously.
- Put the role in `system`; put the bulk of task content (context, examples, instructions) in the first `User` turn.
- 3-5 diverse, edge-case-covering examples in `<example>` tags are one of the most reliable ways to steer format and tone.
- Wrap the final answer in `<output>` tags so downstream code can parse it with regex. On current models, do not ask for reasoning in the response text: for example on Claude Opus 5.5 and Haiku 5.5, a prompt that pushes the model to reproduce its reasoning may be declined with the `reasoning_extraction` refusal category. Read the reasoning from summarized thinking blocks (`display: "summarized"`) instead, selecting content blocks by type.
