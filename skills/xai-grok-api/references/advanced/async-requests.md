---
source: https://docs.grok.com/developers/advanced-api-usage/async
---

# Asynchronous requests

Send many Grok API requests concurrently with `AsyncClient` from `xai_sdk` or `AsyncOpenAI` from `openai`, using a semaphore to cap parallelism.

## Signature / Usage

```python
import asyncio
import os

from xai_sdk import AsyncClient
from xai_sdk.chat import Response, user

async def main():
    client = AsyncClient(
        api_key=os.getenv("XAI_API_KEY"),
        timeout=3600, # Override default timeout with longer timeout for reasoning models
    )

    model = "grok-4.7"
    requests = [
        "Tell me a joke",
        "Write a funny haiku",
        "Generate a funny X post",
        "Say something unhinged",
    ]
    # Define a semaphore to limit concurrent requests (e.g., max 2 concurrent requests at a time)
    max_in_flight_requests = 2
    semaphore = asyncio.Semaphore(max_in_flight_requests)

    async def process_request(request) -> Response:
        async with semaphore:
            print(f"Processing request: {request}")
            chat = client.chat.create(model=model, max_tokens=100)
            chat.append(user(request))
            return await chat.sample()

    tasks = []
    for request in requests:
        tasks.append(process_request(request))

    responses = await asyncio.gather(*tasks)
    for i, response in enumerate(responses):
        print(f"Total tokens used for response {i}: {response.usage.total_tokens}")

if __name__ == "__main__":
    asyncio.run(main())
```

### OpenAI SDK variant

```python
import asyncio
import os
import httpx
from asyncio import Semaphore

from openai import AsyncOpenAI
from openai.types.responses import Response

client = AsyncOpenAI(
    api_key=os.getenv("XAI_API_KEY"),
    base_url="https://api.x.ai/v1",
    timeout=httpx.Timeout(3600.0) # Override default timeout with longer timeout for reasoning models
)

async def send_request(sem: Semaphore, request: str) -> Response:
    """Send a single request to SpaceXSI with semaphore control."""
    # The 'async with sem' ensures only a limited number of requests run at once
    async with sem:
        return await client.responses.create(
            model="grok-4.7",
            input=[{"role": "user", "content": request}]
        )

async def process_requests(requests: list[str], max_concurrent: int = 2) -> list[Response]:
    """Process multiple requests with controlled concurrency."""
    # Create a semaphore that limits how many requests can run at the same time # Think of it like having only 2 "passes" to make requests simultaneously
    sem = Semaphore(max_concurrent)

    # Create a list of tasks (requests) that will run using the semaphore
    tasks = [send_request(sem, request) for request in requests]

    # asyncio.gather runs all tasks in parallel but respects the semaphore limit
    # It waits for all tasks to complete and returns their results
    return await asyncio.gather(*tasks)
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `max_concurrent` | int | Maximum number of parallel requests. Requests cannot run concurrently beyond the rate limits shown in the API console. |
| `timeout` | — | Override the default timeout with a longer one for reasoning models (the examples use 3600). |

## Notes

- The examples use the Responses API, the preferred endpoint for text generation. The same pattern works on the legacy Chat Completions endpoint: swap `client.responses.create(model=…, input=…)` for `client.chat.completions.create(model=…, messages=…)` and read `response.choices[0].message.content`.
- To queue requests and fetch them later instead, use the Batch API.
- The OpenAI SDK block above is a contiguous excerpt of the official example ending at the return of `process_requests`; the official page also shows a `main()` driver.
- Source: https://docs.grok.com/developers/advanced-api-usage/async (retrieved 2026-12-07)

## Related

- [Batch API](./batch-api.md)
