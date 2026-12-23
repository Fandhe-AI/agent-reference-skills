<!-- source: https://platform.claude.com/docs/en/about-claude/use-case-guides/customer-support-chat / last verified: 2026-12-23 -->

# Customer support agent

Guide to building a customer support chatbot with Claude that answers product questions, stays on topic, and generates quotes through tool use.

## Signature / Usage

Adapted (not in the official docs): `process_user_input` checks each response for a refusal and repeats the tool step until the model stops asking for tools.

```python
# In your chatbot.py, import these from the config.py you wrote earlier:
# from config import IDENTITY, TOOLS, MODEL, get_quote
from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()


class ChatBot:
    def __init__(self, session_state):
        self.anthropic = Anthropic()
        self.session_state = session_state

    def generate_message(
        self,
        messages,
        max_tokens,
    ):
        try:
            response = self.anthropic.messages.create(
                model=MODEL,
                system=IDENTITY,
                max_tokens=max_tokens,
                messages=messages,
                tools=TOOLS,
            )
            return response
        except Exception as e:
            return {"error": str(e)}

    def process_user_input(self, user_input):
        turn_start = len(self.session_state.messages)
        self.session_state.messages.append({"role": "user", "content": user_input})

        while True:
            response_message = self.generate_message(
                messages=self.session_state.messages,
                max_tokens=2048,
            )

            if "error" in response_message:
                return f"An error occurred: {response_message['error']}"

            if response_message.stop_reason == "refusal":
                del self.session_state.messages[turn_start:]
                return "This response was stopped. Try rephrasing your message."

            if response_message.stop_reason != "tool_use":
                break

            self.session_state.messages.append(
                {"role": "assistant", "content": response_message.content}
            )
            tool_results = [
                {
                    "type": "tool_result",
                    "tool_use_id": block.id,
                    "content": f"{self.handle_tool_use(block.name, block.input)}",
                }
                for block in response_message.content
                if block.type == "tool_use"
            ]
            self.session_state.messages.append(
                {"role": "user", "content": tool_results}
            )

        text_block = next(
            (block for block in response_message.content if block.type == "text"), None
        )
        if text_block is not None:
            response_text = text_block.text
            self.session_state.messages.append(
                {"role": "assistant", "content": response_text}
            )
            return response_text

        raise Exception("An error occurred: Unexpected response type")

    def handle_tool_use(self, func_name, func_params):
        if func_name == "get_quote":
            premium = get_quote(**func_params)
            return f"Quote generated: ${premium:.2f} per month"

        raise Exception("An unexpected tool was used")
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| IDENTITY | str | System prompt establishing the assistant's role and persona |
| TASK_SPECIFIC_INSTRUCTIONS | str | Static context, few-shot examples, and guardrails concatenated into the first user turn |
| TOOLS | list | Client-side tool definitions (e.g. `get_quote`) the model can call |
| MODEL | str | Model ID; the guide's `config.py` sets `claude-opus-5-6` |

## Notes

- Claude works best with the bulk of prompt content in the first `User` turn rather than the system prompt (the only exception being role prompting).
- Start with Claude Opus 5.6 for a balance of cost, accuracy, and response time; it suits even the most complex support scenarios that need deep reasoning across long, multistep conversations. For faster replies lower the `effort` level first; if RAG, tool use, or long prompts still make replies too slow, try Claude Haiku 5.5, which is fastest at `low` effort (suited to chat and short tool tasks).
- Source: <https://platform.claude.com/docs/en/about-claude/use-case-guides/customer-support-chat> (retrieved 2026-12-23).
- Adapted (not in the official docs): the guide's `process_user_input` runs only the last tool call, sends one follow-up request, and doesn't check for refusals. Every `tool_use` block needs its own `tool_result`, repeated while `stop_reason` is `tool_use` (<https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls>). On a refusal, the partial output and tool calls are dropped and the declined turn is removed from the history (<https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/handle-streaming-refusals>).
- For real-time data (account balances, order status), use tool use rather than embedding-based RAG.
- Advanced techniques: RAG to reduce long-context latency and cost, streaming to reduce perceived response time, a separate intent classifier to route highly varied queries to specialized sub-conversations.
- Prerequisites: `ANTHROPIC_API_KEY` env var, Python 3.10 or later, `pip install anthropic streamlit python-dotenv` for the reference Streamlit UI.

## Related

- [Overview](./overview.md)
- [Ticket routing](./ticket-routing.md)
