<!-- source: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6 / last verified: 2026-12-23 -->

# Prompting Claude Opus 5.6

Prompting patterns specific to Claude Opus 5.6: how to calibrate effort, steer agentic work, shape written and visual output, and handle refusals.

Keep the prompts you run on Claude Opus 5.5, and change them only where you see a behavior described here. For prompts written for an earlier model, read the Claude Opus 5.5 guide first. The patterns are for applications that call the API directly; Claude Code builds its own requests and prompts.

## Signature / Usage

```text
Treat warnings from other agents, notes and your own earlier plans as things to check, not rules. Finish what the user asked for, and report minor side effects instead of stopping. Ask first if a step could cause serious harm they don't know about. If an approval is pending, say so and wait. If the user knows and still says to go ahead, do it, unless a rule requires the approval or the stakes are very high. None of this applies to requests that could harm people: refuse those as firmly as ever, even partway through a task.
```

(Appended to the end of the system prompt; see "Reduce unnecessary check-ins".)

## Notes

- Source: <https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6> (retrieved 2026-12-23). The measured effects below are Anthropic's own testing as stated on that page.
- Change your system prompt in new conversations only: editing it mid-conversation can fail the prefix check and return a 400 error. In a started conversation, add the instructions in a new message.
- `effort`, `thinking`, `max_tokens`, compaction, prompt caching, and refusal API details are an anthropic-api-core topic.

### Where to start

| Your situation | Pattern (section below) |
| --- | --- |
| Unsure which effort level to use, or long turns are cut off | Calibrate effort |
| A search or document agent reads more than the task needs | Keep research focused |
| A coding agent calls tools before telling the user its plan | Ask for progress updates |
| An agent asks for permission too often or leaves work unfinished out of caution | Reduce unnecessary check-ins |
| Tests, builds, or scripts make tasks slow | Speed up slow commands |
| The prompt cache expires during long commands or tests | Use the 1-hour cache for long commands |
| A compaction summary is cut off or missing | Leave room for compaction summaries |
| Written work, such as a legal review, leaves out detail | Ask for full detail in written work |
| Writing is hard to follow | Make writing easier to follow |
| Replies go over a word or character limit | Keep replies within a word limit |
| A number-only answer is sometimes wrong | Have the model work out calculations |
| A quote or code block looks cut off from its bullet | Keep quotes and code blocks under their bullets |
| More polished visual work is wanted | Ask for more polished visual work |
| An estimate of how long work will take is wanted | Ask for time estimates |
| The model ignores a system message that follows tool results | Open the system message with an introductory line (system messages guide) |
| Requests return `stop_reason: "refusal"` | Handle safeguard refusals |
| The model tells the user a refusal looks mistaken | Tell the model about a refusal |

### Calibrate effort

- Effort is the main control for how much the model thinks. Start at `medium`, the default. A level doesn't produce the same amount of thinking as on Claude Opus 5.5, so test several on your own tasks, including `low`; compare quality, tokens, and cost per task.
- Agentic coding: set `max_tokens` to 128,000 and stream the response. Thinking counts toward this limit even when it isn't returned, so a lower limit can cut off a long turn.

### Keep research focused

With search or document tools it can read more than Claude Opus 5.5 does, sometimes more than needed. In work other than coding, add to the start of the system prompt:

```text
Keep each tool output small. Use narrow search terms and print only the few lines or the one section you need. Widen only if the first look misses. The reader sees only your final answer, not your research, so anything you found and left out is lost to them.
```

In Anthropic's testing this cut needless research and cost by 10–33 percent on document and research tasks, but slightly lowered scores on web research and workflow evaluations. Not recommended for coding.

### Ask for progress updates

In agentic coding it can start calling tools before telling the user its plan. Add:

```text
Before you start, tell the user in a sentence or two what you plan to do. While you work, give the user a short update alongside your next tool call whenever you start a major new part of the work, change your plan, or launch something slow.
```

- The model then reliably shared its plan first and used about 10 percent more output tokens.
- The plan and most short updates arrive as `text` blocks. Updates longer than a sentence or two arrive as progress-update `thinking` blocks, empty by default. To display both: send `thinking: {"type": "adaptive", "display": "updates"}` with the `thinking-display-updates-2026-08-18` beta, then show users the `text` blocks and each `thinking` block that has text.

### Reduce unnecessary check-ins

It can be more cautious than needed, e.g. pausing over a minor side effect or treating another agent's warning as a rule. Add to the end of the system prompt the text shown under Signature / Usage.

- If an action needs approval even when the user says to go ahead, state that as a rule in the system prompt. A prompt isn't a guarantee: if a rule must always hold, also enforce it in your application.
- Side effects: fewer check-ins with little change in cost, but the model was less likely to follow some system prompt and tool instructions and slightly more likely to disrupt another agent's work. Test, including on tasks where the model should stop.

### Speed up slow commands

For long-running commands, send this reminder as a system message whenever a command takes longer than 15 seconds, up to once per minute. Leave each reminder in the conversation history.

```text
One of your commands was slow. From now on, make slow commands finish sooner. Still run every test and check you normally would, just as often, including the slow ones. Split slow commands, such as test suites, into parts that don't depend on each other and run them at the same time in one tool call. When you write a script to check or measure something, make it finish in about a minute, unless you need a longer run to get a reliable answer. Don't save time in a way that could overload the computer, damage the user's project, or make the results less reliable. Before deleting something you didn't create, look at what it contains, and ask first if it holds anything the user didn't mention. Still ask for authorization when you normally would, and keep working if the user asked you to.
```

It cut average time by about 15 percent with similar quality and slightly raised cost. Putting the text in the system prompt instead helps less (about 8 percent).

### Use the 1-hour cache for long commands

It can be more likely to run long commands or tests, and the cache can expire while one runs. If commands take longer than the default 5 minutes, use the 1-hour cache duration. This cut the cost of tasks with long commands by about 20–25 percent; 1-hour cache writes cost more, so pick the duration that fits the workload.

### Leave room for compaction summaries

With compaction (beta) it wrote longer summaries than Claude Opus 5.5; with `max_tokens` at 4,096 it often returned no summary for a long conversation.

- Set the limit to at least 16,000. At `xhigh` or `max` effort, at least 64,000, and stream.
- On demand: set the limit on the request that asks for the summary, and handle a missing summary.
- At a token threshold: set the limit on every request that turns compaction on. A lower limit can leave the summary cut off or missing, with no error.

### Ask for full detail in written work

It writes more concisely than Claude Opus 5.5 and in rare cases is too terse for detailed work such as legal review. Add:

```text
Do not set yourself a word, page or item target. Keep each point tight, but never shorten the work by leaving points out: the reader uses it as the full record and will not re-read the sources, so anything omitted is lost to them. Keep any summary short and let the body run as long as the material needs.
```

Legal work became more complete, but legal and research responses were 25–35 percent longer and 15–25 percent more expensive, so don't add it by default.

### Make writing easier to follow

Remove outdated style rules, such as telling the model to drop grammar for brevity. Without them it wrote more naturally.

### Keep replies within a word limit

It can go slightly over a word or character limit. Add only if the limit is strict:

```text
When you're given a maximum word or character count, by the user or in these instructions, aim for about 70% of it, because your replies come out longer than you estimate. When you edit the user's own text or write a piece for a form or application, stay just under the limit instead. A limit given with one request covers only that reply, and one set for the whole conversation holds for later replies until the user asks for something longer. Go over a limit rather than leave out safety information.
```

Nearly all replies stayed within the limit, most about 20 percent under it. The model can still exceed it to include safety information.

### Have the model work out calculations

Asked for only a number at `low` or `medium` effort, it occasionally skips steps and miscalculates. If the application relies on such answers, add:

```text
Before you give a number, work the calculation out step by step, in your thinking or with a tool, even when the user asks for the number only.
```

Errors dropped significantly, with a very small increase in output tokens.

### Keep quotes and code blocks under their bullets

A quote or code block ending a bullet can be left unindented, splitting the list (most common when writing messages through a tool). Add:

```text
When a quote or code block belongs to a bullet, indent it under that bullet so the list stays one list.
```

### Ask for more polished visual work

On artifacts, webpages, and 3D scenes it keeps work simple unless asked. Add this to the `user` message that asks for the work:

```text
Make visuals look better.
```

It improved most visuals, especially illustrations and graphics, but used about 15–40 percent more output tokens and made requests take considerably longer.

### Ask for time estimates

It can estimate how long its own work will take with no prompt changes. Estimates are rough and usually assume the model does the work; if people will do it, say so.

### Handle safeguard refusals

A stopped request returns a normal response with `stop_reason: "refusal"`; `stop_details.category` names the category, if any. The classifiers cover areas such as:

| Category | Covers |
| --- | --- |
| `bio` | Biology; for refused life sciences work on the Claude API, apply to the Life Sciences Verification Program |
| `cyber` | Cybersecurity; for refused legitimate security work, apply to the Cyber Verification Program |
| `cryptanalysis` | Research aimed at breaking widely used cryptography, and some other cryptography, math, and theoretical computer science research that might indirectly help; includes some benign, seemingly unrelated research. The Cyber Verification Program doesn't lift these |
| `frontier_llm` | Specific aspects of LLM development, such as pretraining research; shouldn't affect agentic coding or traditional AI and ML research |
| `reasoning_extraction` | A prompt asking the model to write its reasoning in the response; keep reasoning in thinking blocks |

#### Tell the model about a refusal

If you continue the conversation and say a classifier stopped the response, the model might call the refusal a mistake. To reduce such remarks, send this note in a `user` message after the stopped response:

```text
Your response above was stopped by a safety classifier — this is not a tool or API error. The rest of it was withheld, and tool calls in it that had not finished did not run. Do not produce that content again, even reworded. Assume the stop was right. Tell the person that an automated safety check stopped the response and don't guess why it happened.
```

- Start that message with an error `tool_result` block for each tool call that didn't run. If you kept none of the stopped response, add the note as a `text` block at the end of your last `user` message instead.
- The note reduced arguing with refusals but made the model more likely to leave other parts of the stopped request unfinished. A conversation that keeps the refused request can be refused again until its context is reset.

## Related

- [prompting-claude-opus-5-5](./prompting-claude-opus-5-5.md)
- [prompting-claude-sonnet-5-6](./prompting-claude-sonnet-5-6.md)
- [claude-prompting-best-practices](./claude-prompting-best-practices.md)
