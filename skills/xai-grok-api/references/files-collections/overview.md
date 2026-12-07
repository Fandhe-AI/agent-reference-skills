---
source: https://docs.grok.com/developers/files
---

# Files overview

Grok can search through and reason over documents attached to chat messages, referenced by public URL or by uploaded file ID; attaching files implicitly activates the `attachment_search` server-side tool.

## Signature / Usage

```python
import os
from xai_sdk import Client
from xai_sdk.chat import user, file

client = Client(api_key=os.getenv("XAI_API_KEY"))

# 1a. Reference a public file by URL
file_url = "https://example-files.online-convert.com/document/txt/example.txt"

# 1b. Or upload a file and reference by ID
uploaded_file = client.files.upload(
    b"Employee: Alice Johnson\nDepartment: Engineering",
    filename="employee.txt",
)

# 2. Chat with files
chat = client.chat.create(model="grok-4.7")
chat.append(user(
    "Summarize both documents",
    file(url=file_url),
    file(uploaded_file.id),
))

# 3. Get the answer
response = chat.sample()
print(response.content)

# 4. Clean up uploaded file
client.files.delete(uploaded_file.id)
```

## Notes

### How files work with chat

- Attaching files makes the chat request an agentic request: Grok autonomously searches the documents, reasons over the content, and synthesizes an answer. Multiple files are searched together.
- The model analyzes the query, searches the documents (possibly several times with different queries), extracts and synthesizes information, and answers using the document context.
- In streaming mode, tool call notifications show when the model is searching the documents.
- Token usage: prompt tokens include conversation history and internal processing; reasoning tokens are used for planning searches and analyzing content; completion tokens are the final answer; repeated document content benefits from prompt caching. Document content is processed by the server-side tool and does not directly appear in the message history.
- Pricing: document search is billed per tool invocation (each search of the documents counts as one), in addition to standard token costs. See the Tools Pricing table at https://docs.grok.com/developers/pricing#tools-pricing.

### Key features

- Multiple file support: attach multiple documents to one query and Grok searches across all of them.
- Multi-turn conversations: file context persists across conversation turns, so follow-up questions need no re-attachment.
- Code execution integration: combine files with the code execution tool for data analysis, statistical computations, and transformations on uploaded data.

### Limitations

- File size: maximum 512 MB per file.
- No batch requests: file attachments with document search are agentic requests and do not support batch mode (`n > 1`).
- Agentic models only: requires models that support agentic tool calling (e.g., `grok-4.20`, `grok-4.5`, `grok-4.6`, `grok-4.7`).
- Supported file formats: plain text (.txt), Markdown (.md), code files (.py, .js, .java, etc.), CSV (.csv), JSON (.json), PDF (.pdf), and many other text-based formats.

### Files vs Collections

- Files attach documents to chat conversations for immediate context. Collections provide persistent document storage with semantic search across many documents (see `collections-overview.md`).
- This is the xAI Grok API (`https://api.x.ai/v1`) Files API; it is a separate product from the Gemini Developer API (google-gemini-api skill) and OpenAI API (openai-api-core skill) Files APIs, although the upload shape is OpenAI-compatible.

- Source: https://docs.grok.com/developers/files (retrieved 2026-12-07)

## Related

- [upload-files.md](./upload-files.md)
- [public-urls.md](./public-urls.md)
- [collections-overview.md](./collections-overview.md)
- Chat with files: https://docs.grok.com/developers/model-capabilities/files/chat-with-files
- Files API Reference: https://docs.grok.com/developers/rest-api-reference/files
