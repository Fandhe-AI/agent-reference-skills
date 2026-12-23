<!-- source: https://platform.claude.com/docs/en/about-claude/use-case-guides/ticket-routing / last verified: 2026-12-23 -->

# Ticket routing

Guide to classifying customer support tickets at scale by intent, urgency, prioritization, and customer profile using Claude. See the [classification cookbook](https://platform.claude.com/cookbook/capabilities-classification-guide) for evaluation guidance.

## Signature / Usage

The classification prompt asks for a one-sentence summary of the request (`<summary>`) and its intent (`<intent>`); `[…]` marks examples elided on the source page.

```python
def classify_support_request(ticket_contents):
    # Define the prompt for the classification task
    classification_prompt = f"""You will be acting as a customer support ticket classification system. Your task is to analyze customer support requests and output the appropriate classification intent for each request, along with a one-sentence summary of the request.

        Here is the customer support request you need to classify:

        <request>{ticket_contents}</request>

        Please carefully analyze the above request to determine the customer's core intent and needs. Consider what the customer is asking for or has concerns about.

        First, write a one-sentence summary of the request inside <summary> tags.

        Then, output the appropriate classification label for the request inside an <intent> tag. The valid intents are:
        <intents>
        <intent>Support, Feedback, Complaint</intent>
        <intent>Order Tracking</intent>
        <intent>Refund/Exchange</intent>
        </intents>

        A request may have ONLY ONE applicable intent. Only include the intent that is most applicable to the request.

        As an example, consider the following request:
        <request>Hello! I had high-speed fiber internet installed on Saturday and my installer, Kevin, was absolutely fantastic! Where can I send my positive review? Thanks for your help!</request>

        Here is an example of how your output should be formatted (for the above example request):
        <summary>The user seeks information in order to leave positive feedback.</summary>
        <intent>Support, Feedback, Complaint</intent>

        Here are a few more examples:
        <examples>
        <example 2>
        Example 2 Input:
        <request>I wanted to write and personally thank you for the compassion you showed towards my family during my father's funeral this past weekend. Your staff was so considerate and helpful throughout this whole process; it really took a load off our shoulders. The visitation brochures were beautiful. We'll never forget the kindness you showed us and we are so appreciative of how smoothly the proceedings went. Thank you, again, Amarantha Hill on behalf of the Hill Family.</request>

        Example 2 Output:
        <summary>User leaves a positive review of their experience.</summary>
        <intent>Support, Feedback, Complaint</intent>
        </example 2>
        <example 3>

        […]

        </example 8>
        <example 9>
        Example 9 Input:
        <request>Your website keeps sending ad-popups that block the entire screen. It took me twenty minutes just to finally find the phone number to call and complain. How can I possibly access my account information with all of these popups? Can you access my account for me, since your website is broken? I need to know what the address is on file.</request>

        Example 9 Output:
        <summary>The user requests help accessing their web account information.</summary>
        <intent>Support, Feedback, Complaint</intent>
        </example 9>

        Remember to always include your one-sentence summary before your intent output. The summary should be enclosed in <summary> tags and the intent in <intent> tags. Return only the summary and the intent.
        """
```

Deployment wrapper (the prompt body is elided as on the source page):

```python
import re

# Create an instance of the Claude API client
client = anthropic.Anthropic()

# Set the default model
DEFAULT_MODEL = "claude-haiku-5-5"


def classify_support_request(ticket_contents):
    # Define the prompt for the classification task
    classification_prompt = f"""You will be acting as a customer support ticket classification system.
        […]
        ... The summary should be enclosed in <summary> tags and the intent in <intent> tags. Return only the summary and the intent.
        """
    # Send the prompt to the API to classify the support request.
    message = client.messages.create(
        model=DEFAULT_MODEL,
        max_tokens=2048,
        output_config={"effort": "low"},
        messages=[{"role": "user", "content": classification_prompt}],
        stream=False,
    )
    if message.stop_reason == "refusal":
        raise RuntimeError("Claude declined to classify this ticket.")
    summary_and_intent = next(
        (block.text for block in message.content if block.type == "text"), ""
    )

    # Use Python's regular expressions library to extract `summary`.
    summary_match = re.search(
        r"<summary>(.*?)</summary>", summary_and_intent, re.DOTALL
    )
    summary = summary_match.group(1).strip() if summary_match else ""

    # Similarly, also extract the `intent`.
    intent_match = re.search(r"<intent>(.*?)</intent>", summary_and_intent, re.DOTALL)
    intent = intent_match.group(1).strip() if intent_match else ""

    return summary, intent
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| ticket_contents | str | Raw customer support request text |
| DEFAULT_MODEL | str | `claude-haiku-5-5` — the fastest and most cost-effective current model; at `low` effort it handles simple, high-volume requests such as classification. Use a larger Sonnet model for deep subject-matter expertise, many intent categories, or complex reasoning |

## Notes

- Define a clear, well-scoped list of user intent categories (e.g. Technical issue, Account management, Product information, Feedback, Order-related) — routing accuracy is directly proportional to how well-defined categories are.
- The prompt asks for a summary of the request rather than Claude's reasoning: some Claude models might decline a prompt that asks them to write their reasoning. A short explanation of a classification can still be requested. To see a summary of how Claude reached it, set `thinking: {"type": "adaptive", "display": "summarized"}` and read the `thinking` blocks; Claude can skip thinking on a simple ticket, so some responses have none.
- A declined request (`stop_reason: "refusal"`) has no complete text to parse: the deployment code stops with an error, and the evaluation function counts it as a wrong classification (returning its usage, because some refusals are billed) so one refusal doesn't stop the run.
- Because each part sits in its own XML tags, regular expressions can extract the summary and intent separately, e.g. routing on the intent alone.
- Evaluate accuracy and cost per classification against explicit thresholds (the page's examples: 95 percent accuracy over 100 tests; 50 percent average cost reduction versus the current method).
- For 20+ intent categories, use a taxonomic hierarchy with cascading classifiers per tree level (improves nuance/accuracy, increases latency; Anthropic recommends the fastest model, Haiku).
- For highly variable tickets, use vector-database similarity search to retrieve the most relevant few-shot examples per query (reported to improve accuracy from 71% to 93%).
- Source: <https://platform.claude.com/docs/en/about-claude/use-case-guides/ticket-routing> (retrieved 2026-12-23).
- Integration is push-based (ticketing system sends a webhook per new ticket) or pull-based (your service polls on a schedule).

## Related

- [Overview](./overview.md)
- [Classification](./classification.md)
- [Customer support agent](./customer-support-chat.md)
