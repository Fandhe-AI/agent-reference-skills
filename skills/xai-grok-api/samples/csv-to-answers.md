---
source: https://docs.grok.com/cookbook/examples/csv-to-answers
---

# CSV to Answers

Cookbook data analyst that answers questions about an uploaded CSV by writing and running pandas code with the code execution tool.

## Signature / Usage

Run the web app (Node.js 22.13 or later; `XAI_API_KEY` in `.env` at the repo root or exported):

```bash
cd examples/csv-to-answers/typescript
npm install
npm run web
```

Ask from the terminal by passing a CSV and a question:

```bash
npm start -- ./your-data.csv "Which month had the most refunds?"
```

## Notes

- Paths are relative to the root of the official cookbook repository, xai-cookbook (https://github.com/xai-org/xai-cookbook); `cd examples/csv-to-answers/typescript` assumes you start there.
- `uploadCsv()` uploads with `client.files.upload()` (the upload deletes itself after an hour) and `ask()` attaches it as `{ type: "input_file", file_id }` with `codeExecution()`. The API copies the file into the sandbox working directory under its uploaded name; the sandbox has no network.
- The request sets `tool_choice: "required"` so Grok runs code at least once before answering; without it Grok sometimes answered from the file text in its context and was off by more than three times.
- Code interpreter stream events arrive as `unknown` events in the SDK; `response.code_interpreter_call_code.done` carries the program, and the finished `code_interpreter_call` arrives in `server_tool_call`. Its output is only included when the request sets `include: ["code_interpreter_call.outputs"]`.
- The answer follows a JSON schema in `text.format` in the same request that runs the code. Low reasoning effort took one or two code runs; the default effort took 103 seconds for the same numbers.
- Each code run is billed at half a cent ($5 per 1,000).
- Source: https://docs.grok.com/cookbook/examples/csv-to-answers (retrieved 2026-12-07)

## Related

- [Code execution](../references/tools/code-execution.md)
- [Upload files](../references/files-collections/upload-files.md)
- [Structured outputs with tools](../references/text/structured-outputs-with-tools.md)
