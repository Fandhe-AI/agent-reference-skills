---
source: https://docs.grok.com/developers/tools/code-execution
---

# Code Execution

The code execution tool lets Grok write and execute Python code in a sandbox for precise calculations, data analysis and numerical problems.

## Signature / Usage

```python
import os
from openai import OpenAI

api_key = os.getenv("XAI_API_KEY")
client = OpenAI(
    api_key=api_key,
    base_url="https://api.x.ai/v1",
)

response = client.responses.create(
    model="grok-4.7",
    input=[
        {
            "role": "user",
            "content": "Calculate the compound interest for $10,000 at 5% annually for 10 years",
        },
    ],
    tools=[
        {
            "type": "code_interpreter",
        },
    ],
)

print(response)
```

```python
import os

from xai_sdk import Client
from xai_sdk.chat import user
from xai_sdk.tools import code_execution

client = Client(api_key=os.getenv("XAI_API_KEY"))
chat = client.chat.create(
    model="grok-4.7",  # reasoning model
    tools=[code_execution()],
    include=["verbose_streaming"],
)

# Ask for a mathematical calculation
chat.append(user("Calculate the compound interest for $10,000 at 5% annually for 10 years"))
```

## Options / Props

| SDK/API | Tool Name | Description |
| --- | --- | --- |
| xAI SDK | `code_execution` | Native xAI SDK implementation |
| OpenAI Responses API | `code_interpreter` | Compatible with OpenAI's API format |
| Vercel AI SDK | `xai.tools.codeExecution()` | Vercel AI SDK integration |

## Notes

- Key capabilities: mathematical computations, data analysis of data in the prompt, financial modeling, scientific computing, and writing/testing Python snippets. Best for numerical problems, data processing, multi-step calculations and verification.
- Best practices: be specific in requests; provide the data format and context; use lower temperature (0.0-0.3) for mathematical calculations; use reasoning models like `grok-4.7` for better code generation.
- Limitations: sandboxed Python environment with common libraries pre-installed (NumPy, Pandas, Matplotlib, SciPy among them); complex computations may have execution time constraints; large datasets might hit memory limits; limited file system access.
- Security notes (official): code runs in a secure, isolated environment, with no access to external networks or file systems; the execution context does not persist between requests and computations are stateless.
- Multi-turn follow-ups can reuse state via `previous_response_id` (Vercel AI SDK `providerOptions.xai.previousResponseId`) or by appending the response to the xAI SDK chat.
- This tool is also supported in all Responses API compatible SDKs.
- Source: https://docs.grok.com/developers/tools/code-execution (retrieved 2026-12-07)

## Related

- [Tool combinations](./tool-combinations.md)
- [Multi-turn agentic state](./multi-turn-agentic-state.md)
- [Tool usage details](https://docs.grok.com/developers/tools/tool-usage-details)
