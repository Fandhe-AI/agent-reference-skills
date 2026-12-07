# samples

| Name | Description | Path |
| --- | --- | --- |
| Prompt Caching | Compare three chats to see what prompt caching needs and what breaks it, with `prompt_cache_key` and compaction | [prompt-caching.md](./prompt-caching.md) |
| Reasoning Effort Evals | Run test cases at every reasoning effort, grade them, and pick the cheapest effort that holds accuracy | [reasoning-effort-evals.md](./reasoning-effort-evals.md) |
| Refund Agent with Human Approval | Stop before an irreversible function call and resume the same run later with `previous_response_id` | [refund-agent-human-approval.md](./refund-agent-human-approval.md) |
| Prompt Injection Defenses | Defend an agent against hidden instructions with fencing, tool gating, argument checks, and confirmation | [prompt-injection-defenses.md](./prompt-injection-defenses.md) |
| Database over MCP | Give Grok read-only access to a SQLite database through your own remote MCP server | [database-over-mcp.md](./database-over-mcp.md) |
| Reviews to Themes | Map-reduce over many reviews with the Batch API and a JSONL upload | [reviews-to-themes.md](./reviews-to-themes.md) |
| Docs to Cited Answers | Answer from a filtered collection search with quoted, checkable citations | [docs-to-cited-answers.md](./docs-to-cited-answers.md) |
| CSV to Answers | Answer questions about a CSV with the code execution tool and an uploaded file | [csv-to-answers.md](./csv-to-answers.md) |
| X Post Fact-Check | Check a post's claims in parallel with web and X search and cite only returned sources | [x-post-fact-check.md](./x-post-fact-check.md) |
| Receipts to Spreadsheet | Extract receipts with Zod-validated structured output and two independent reads | [receipts-to-spreadsheet.md](./receipts-to-spreadsheet.md) |
| Live Interpreter | Connect a browser to the realtime voice API with a short-lived client secret | [live-interpreter.md](./live-interpreter.md) |
| Photo to Time-Lapse | Edit one photo per stage and pin the stills as keyframes in one video | [photo-to-time-lapse.md](./photo-to-time-lapse.md) |
| Topics to Morning Briefing | Scheduled research over a fixed X Search window with a cost cap and spoken output | [topics-to-morning-briefing.md](./topics-to-morning-briefing.md) |
| Bug Report to Fix | Coding agent loop with the shell tool, a write_file function tool, and approval | [bug-report-to-fix.md](./bug-report-to-fix.md) |
| Product Photo to Video Ad | Brief, scene edits, best-scene pick, video, and voiceover pipeline | [product-video-ad.md](./product-video-ad.md) |
| Web Voice Agent | Browser voice agent with interchangeable Python and Node.js backends proxying the realtime API | [voice-agent-web.md](./voice-agent-web.md) |
| Phone Voice Agent | Twilio Media Streams phone line relaying μ-law audio to the realtime voice API | [voice-agent-phone.md](./voice-agent-phone.md) |
