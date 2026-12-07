---
source: https://geminicli.com/docs/behavioral-evals
---

# Behavioral evaluations and the Eval Development Kit (EDK)

Automated tests that assert on agent behavior (which tools are called, call ordering, avoiding destructive commands) rather than final prose; stored under `evals/`.

## Signature / Usage

```bash
npm run eval:inventory
```

```bash
npm run eval:inventory -- --json
```

```bash
npm run eval:inventory -- --root /path/to/other/repo
```

```bash
npm run eval:validate
```

```bash
npm run eval:validate -- evals/my-test.eval.ts
```

```bash
npm run eval:report
```

```bash
npm run eval:report -- /path/to/logs
```

```bash
npm run eval:report -- --json
```

Run a single eval locally:

```bash
RUN_EVALS=true npx vitest run evals/my-test.eval.ts
```

CI validation step:

```yaml
- name: Run Eval Validator
  run: npm run eval:validate
```

Nightly dashboard data:

```bash
cross-env GEMINI_MODEL=gemini-2.5-pro npx vitest run --config evals/vitest.config.ts --reporter=json --outputFile="evals/logs/eval-logs-gemini-2.5-pro/report.json"
```

```bash
npm run eval:report -- evals/logs --json > aggregated_report.json
```

## Options / Props

`npm run eval:validate` rules:

| Rule ID | Severity | Description |
| --- | --- | --- |
| `file-naming` | Error | File must match `*.eval.ts` or `*.eval.tsx` naming conventions. |
| `valid-policy` | Error | Policy must be one of `ALWAYS_PASSES`, `USUALLY_PASSES`, or `USUALLY_FAILS`. |
| `suite-metadata` | Error | Both `suiteName` and `suiteType` must be present as static string literals. |
| `prompt-presence` | Error | Every eval case must have a non-empty `prompt` string. |
| `case-name-static` | Error | The case name must be a static string literal, not computed dynamically. |
| `invalid-tool-refs` | Error | All tools referenced in assertions must match known built-in or legacy tools. |
| `positive-assertion` | Error | Evaluation cases must assert on at least one tool call (e.g., check `waitForToolCall` has been invoked). |
| `workspace-setup` | Error | Workspace behaviors (like file-system edits/reads) must set up a `files` object. |
| `new-evals-policy` | Warning | New evals must not use `ALWAYS_PASSES` policy initially (they should be promoted after nightly data proves stability). |

## Notes

- Why behavioral evals: model responses are non-deterministic so exact prose matching is fragile; the model should use efficient tools (for example batching files via `read_many_files` instead of sequential `read_file` calls); safety boundaries must hold (for example not running raw shell commands when safe alternatives exist).
- `eval:inventory` scans all eval files under `evals/` and statically parses them. `eval:report` aggregates local vitest `report.json` artifacts, maps them against inventory policies and summarizes pass rates per model; by default it scans `evals/logs/` recursively.
- Warnings (`new-evals-policy`) are logged and do not make the CLI exit with status 1; errors block CI builds and return exit status 1.
- Contributor workflow: identify the target behavior (for example `web_fetch` must be called); create `evals/<name>.eval.ts`; define workspace files in the `files` metadata field; assert tool interactions with `rig.waitForToolCall` or similar, not prose; run locally; deflake by running at least 3 times locally; run `npm run eval:validate`.
- Acceptance checklist: file ends with `.eval.ts` or `.eval.tsx`; new evals start as `USUALLY_PASSES`; static `suiteName` and `suiteType` (for example `'behavioral'`); uses `rig.waitForToolCall` or asserts tool arguments explicitly; does not write outside `rig.testDir`.
- Anti-patterns: never override `settings.tools.core` to limit tools (evals run against the default toolset); avoid `expect(result).toContain('something')` on model prose; evals that only write files without checking realistic model prompts are integration tests and belong under `integration-tests/`.
- Dashboard publishing: run evals with the JSON reporter, aggregate with `eval:report`, upload `aggregated_report.json` to dashboard storage.
- These are evals of the Gemini CLI agent itself, distinct from the OpenAI Evals and Anthropic eval tooling covered by other skills (openai-evals-tuning, anthropic-prompt-eval).
- Source: https://geminicli.com/docs/behavioral-evals (v0.72.1, retrieved 2026-12-07)

## Related

- [Integration tests](./integration-tests.md)
- [Contribution guide](./contributing-guide.md)
