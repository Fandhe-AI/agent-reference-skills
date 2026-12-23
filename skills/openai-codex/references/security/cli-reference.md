# Codex Security CLI reference

Supported `codex-security` commands, flags, output formats, and exit behavior for the `@openai/codex-security` package. The package is public; scans using OpenAI inference require Codex Security access. Scans use your local permissions and don't pause for approval (see "Local scan permissions" below). Run the CLI with `npx @openai/codex-security` (the installed package also provides the `cs` alias; `codex-security --update` updates an installed CLI).

## Signature / Usage

```bash
npx @openai/codex-security --help
npx @openai/codex-security scan --help
npx @openai/codex-security --version
npx @openai/codex-security info --json
npx @openai/codex-security --llms                         # agent-readable command manifest
npx @openai/codex-security scan --schema --format json    # scan argument schema as JSON
npx @openai/codex-security completions bash               # or zsh, fish
npx @openai/codex-security mcp add                        # register as an MCP server (read-only `info` only)
npx @openai/codex-security skills add                     # sync Codex Security skills to agents
```

`--version` and `info --json` don't require Python. Scan results support `--format toon|json|yaml|jsonl` and `--full-output` (framework-level `--format` is separate from `--export-format`; global help also lists `md`, but scan results don't support Markdown output). MCP exposes only the read-only `info` command; scans, exports, authentication, validation, patching, and publication remain CLI-only.

## Commands

| Command | Purpose |
|---------|---------|
| `codex-security scan` | Run a Codex Security scan |
| `codex-security scan import` | Save CSV or JSON findings as a scan, without security analysis or model calls |
| `codex-security import continuum` / `import github` | Collect AWS Continuum findings / read GitHub code scanning alerts |
| `codex-security policy` | Draft or update a repository security policy (`SECURITY.md`) |
| `codex-security init` | Create a YAML or JSON project configuration |
| `codex-security scan-components` | Run separate scans for project components |
| `codex-security install-hook` | Install a Git pre-commit security scan |
| `codex-security bulk-scan` | Discover repositories and run resumable bulk scans |
| `codex-security scans` | List, inspect, compare, and retrieve saved scan logs |
| `codex-security findings` | Review and update saved security findings |
| `codex-security export` | Export findings (CSV, JSON, SARIF, ServiceNow AVIT CSV) or a saved threat model |
| `codex-security publish` | Check or publish a saved scan, or import external findings |
| `codex-security classify-severity` / `suggest-owners` / `dedupe` | Apply a severity rubric, suggest finding owners, deduplicate saved findings |
| `codex-security verify-fix` | Check whether reported issues are fixed (exit `0` all fixed, `1` still vulnerable, `2` inconclusive or failed) |
| `codex-security feedback` | Send feedback to OpenAI and return a feedback ID (logs excluded unless `--include-logs`) |
| `codex-security validate` | Check one or more candidate security findings |
| `codex-security patch` | Patch one or more security issues |
| `codex-security login` / `logout` | Sign in, store credentials, or check status / remove the stored sign-in |
| `codex-security info` | Read-only SDK and bundled-plugin metadata |
| `codex-security completions` / `mcp` / `skills` | Integration commands |

## `scan`

`--config FILE` (or `-c FILE`, or `CODEX_SECURITY_PROJECT_CONFIG`) selects a project configuration created with `codex-security init`. The CLI does not discover one automatically. It has the same authority as CLI options (it can start MCP server processes and choose model service destinations), so never select a file controlled by an untrusted repository or pull request.

```text
usage: codex-security scan [-h] [--auth {auto,chatgpt,api-key}]
                           [--config FILE]
                           [--cyber-access-program PROGRAM]
                           [--provider {openai,openrouter,fireworks,amazon-bedrock}]
                           [--path PATH | --diff BASE | --working-tree]
                           [--exclude-path PATH]
                           [--head HEAD] [--base BASE]
                           [--knowledge-base PATH] [--scan-prompt-file FILE]
                           [--validation-prompt-file FILE] [--rubric FILE]
                           [--post-scan-prompt-file FILE]
                           [--mode {standard,deep}] [--workers N]
                           [--subagents N] [--stop-after-no-new N]
                           [--max-discovery-runs N] [--max-time MINUTES]
                           [--model MODEL]
                           [--effort EFFORT]
                           [--output-dir DIR]
                           [--archive-existing]
                           [--plugin-path PATH] [--python PATH]
                           [--codex KEY=VALUE] [--fail-on-severity LEVEL]
                           [--validate] [--patch] [--patch-severity {critical,high,medium,low}]
                           [--create-pr]
                           [--max-cost USD] [--show-cost] [--dry-run] [--mock]
                           [--workflow-id ID] [--safety-identifier ID]
                           [--headless] [--verbose]
                           [--json] [--format {toon,json,yaml,jsonl}]
                           [--full-output] [repository]
```

`repository` defaults to the current directory.

Target selection (choose one target type per scan):

| Argument | Description |
|----------|-------------|
| `--path PATH` | Scan a path relative to the repository; repeatable |
| `--exclude-path PATH` | Exclude a literal repository-relative file or directory; repeatable (findings are filtered only when all their locations are excluded) |
| `--diff BASE` | Scan committed changes from `BASE` to `--head` (head defaults to `HEAD`) |
| `--head HEAD` | Head revision for `--diff` (requires `--diff`) |
| `--working-tree` | Scan staged and unstaged changes against `--base` (base defaults to `HEAD`) |
| `--base BASE` | Base revision for `--working-tree` (requires `--working-tree`) |
| `--mode {standard,deep}` | Scan mode, default `standard` |

`--path`, `--diff`, and `--working-tree` are mutually exclusive. Deep mode supports repository and path targets. Diff and working-tree scans require the repository argument to be the Git worktree root and the refs to exist in that checkout.

Deep scan options (with `--mode deep`; not available for standard scans):

| Argument | Description |
|----------|-------------|
| `--workers N` | Concurrent independent standard-scan workers (default `4`) |
| `--subagents N` | Subagents available to each worker (default `3`; accepts zero) |
| `--stop-after-no-new N` | Stop after `N` consecutive completed worker scans find no new issues (default `4`) |
| `--max-discovery-runs N` | Maximum reviews started, including failed attempts (default `40`) |
| `--max-time MINUTES` | Discovery time limit (positive, fractions accepted; default and maximum `5760`) |

To reuse these limits, save them in a project configuration file (command-line options override it); `scan.deep.stop_after_consecutive_errors` (default `3`) sets how many consecutive worker errors stop discovery:

```yaml
scan:
  mode: deep
  max_time_minutes: 90
  deep:
    workers: 2
    subagents_per_worker: 0
    stop_after_no_new: 3
    max_discovery_runs: 10
```

Security context and instructions: `--knowledge-base PATH` (repeatable; UTF-8 text files including JSON and SARIF, PDF, DOCX; directories searched recursively; linked input paths rejected; extracted documents are saved in the private `.scan-knowledge.json` continuation file beside the scan artifacts), `--scan-prompt-file FILE`, and `--post-scan-prompt-file FILE` (follow-up in the same authenticated session after successful scans and scan errors; a failing follow-up only warns; doesn't run after cancellation or at the cost limit), `--validation-prompt-file FILE` (replaces the final validation step with your own procedure; standard scans only), `--validate` (adds a separate source-only assessment report; not with `--dry-run`, `--mock`, or a cost limit), and `--rubric FILE` (your own severity rubric).

Output and policy:

| Argument | Description |
|----------|-------------|
| `--output-dir DIR` | Write artifacts to a private directory outside the enclosing Git worktree (defaults to persistent Codex Security state) |
| `--archive-existing` | Move existing results to `DIR.previous-<timestamp>-<id>`; requires `--output-dir` |
| `--fail-on-severity LEVEL` | Exit `1` when a completed scan reports a finding at or above `critical` / `high` / `medium` / `low` |
| `--patch` | Fix and verify selected findings after a complete scan (CLI 0.1.15+) |
| `--patch-severity LEVEL` | Patch findings at or above this severity (default `low`) |
| `--create-pr` | Commit verified patch files and open a draft GitHub pull request or GitLab merge request; requires `--patch` |
| `--max-cost USD` | Stop when estimated model cost exceeds this amount (an estimate, not a hard cap) |
| `--show-cost` | Show estimated cost in progress and completion output |
| `--mock` | Save synthetic Standard scan findings without calling a model |
| `--workflow-id ID` | Reuse completed work in the named local findings workflow |
| `--dry-run` | Check repository, target, knowledge base, output directory, and Codex configuration without starting a scan |
| `--headless` | Plain-text progress instead of the interactive dashboard |
| `--verbose` | Redacted lifecycle, authentication, progress, and cost diagnostics to stderr |
| `--json` / `--format FORMAT` / `--full-output` | Structured results on stdout |

Runtime:

| Argument | Description |
|----------|-------------|
| `--auth {auto,chatgpt,api-key}` | Credential selection, default `auto` |
| `--provider {openai,openrouter,fireworks,amazon-bedrock}` | Inference provider, default `openai` |
| `--cyber-access-program PROGRAM` | For OpenAI scans: `standard`, `daybreak_blue`, or `daybreak_red` |
| `--model MODEL` | Default `gpt-5.6-sol`; required for OpenRouter, Fireworks, and Amazon Bedrock |
| `--effort EFFORT` | Default `xhigh`; supported values depend on the model and provider |
| `--safety-identifier ID` | Stable hashed end-user identifier (API-key authentication; 1–64 characters, no personal data); the bundled Codex runtime does not forward it |
| `--plugin-path PATH` | Override the bundled plugin (directory or ZIP) |
| `--python PATH` | Python interpreter for the plugin runtime |
| `--codex KEY=VALUE` | Override an isolated Codex config value (TOML syntax; quote strings, e.g. `--codex 'model="gpt-6.1-sol"'`); repeatable |

Examples:

```bash
npx @openai/codex-security scan . --model gpt-6.1-sol --effort medium
npx @openai/codex-security scan . --diff origin/main --output-dir /path/outside/repository/results --json --fail-on-severity high
npx @openai/codex-security scan . --patch --patch-severity high --json
npx @openai/codex-security scan . --mode deep --workers 2 --subagents 0 --stop-after-no-new 3 --max-discovery-runs 10 --max-time 90
```

## `install-hook`, `bulk-scan`

```bash
npx @openai/codex-security install-hook
npx @openai/codex-security install-hook . --fail-on-severity medium
npx @openai/codex-security bulk-scan repositories.csv --output-dir /path/outside/repositories/security-scans --workers 4
```

`install-hook` scans staged and unstaged changes before each commit, blocks high-severity findings or scan errors, respects `core.hooksPath`, and doesn't replace an existing pre-commit script. `bulk-scan [input]` accepts `--output-dir`, `--workers` (default `4`, concurrent repository scans), `--mode`, `--provider`, `--model`, `--effort`, `--knowledge-base`, `--scan-prompt-file`, `--post-scan-prompt-file`, `--max-attempts` (default `1`; `--recover` retries failed or interrupted attempts), `--plugin-path`, `--python`, `--codex`; with no arguments it selects repositories interactively (requires a GitHub CLI sign-in). The CSV requires `id`, `repository`, `revision` (full commit hash) with optional `scope`, `mode`, `prompt` (appended after the shared scan prompt). Re-running resumes from an existing output directory and skips completed scans; completed scans aren't retried for coverage gaps or severity violations. See [Run bulk security scans](./cli-bulk-scans.md).

Install the CLI outside the repository before `install-hook`; local hooks are optional, so enforce with a required CI check.

## `scans`, `findings`, `export`

```bash
npx @openai/codex-security scans                                  # list for the current directory
npx @openai/codex-security scans list /path/to/repository
npx @openai/codex-security scans list --scan-root /path/outside/repository/results
npx @openai/codex-security scans show SCAN_ID                     # --show-linked-findings adds links from earlier scans
npx @openai/codex-security scans rerun SCAN_ID                    # stops if the plugin version differs from the original
npx @openai/codex-security scans logs SCAN_ID                     # unredacted session events; --json for structured output
npx @openai/codex-security scans compare PREVIOUS_SCAN_ID CURRENT_SCAN_ID
npx @openai/codex-security scans match PREVIOUS_SCAN_ID CURRENT_SCAN_ID   # --force recomputes; `match --all` for all completed scans
npx @openai/codex-security findings list [/path/to/repository]    # --json
npx @openai/codex-security findings false-positive OCCURRENCE_ID --reason "The framework escapes this input before it reaches the query"
npx @openai/codex-security export /path/to/scan --export-format sarif --source-root /path/to/repository --output /path/outside/repository/exports/results.sarif
```

Comparison classes: new, persisting, reopened, not observed, resolved, unknown (unknown when a path is excluded or the match is uncertain; not observed when the later scan doesn't find it in scanned code; resolved only when explicitly closed as already fixed). `findings list` shows findings seen in the latest scan and earlier findings not confirmed there (they remain open until resolved or dismissed). A false-positive reason must not be empty; it is saved as repository context for future scans and doesn't suppress a rule, path, or vulnerability class. `export`: `--scan SCAN_ID` (ID, unique prefix of at least eight characters, or `latest`), `--artifact {findings,threat-model}`, `--export-format {csv,json,sarif,md,servicenow-avit}` (default `sarif`; threat models only `md`; `servicenow-avit` needs `--avit-template FILE`), `--output FILE|-`, `--source-root PATH` (SARIF only; adds source-line fingerprints), `--python PATH`; default files `results.sarif`, `findings.json`, `findings.csv`, `servicenow-avit.csv`, `threatmodel.md` in the current directory; JSON preserves the sealed findings document, CSV has portable columns without local workbench triage state. Exports can contain source excerpts, so write outside the repository.

## `scan import` and `import`

Save existing findings as a completed scan without security analysis or model calls (`--csv FILE` or `--json FILE`; here `--json` selects the input, use `--format json` for JSON output; `--archive-existing` requires `--output-dir`):

```bash
npx @openai/codex-security scan import --csv findings.csv --dry-run --format json
npx @openai/codex-security scan import --csv findings.csv --format json
```

`import continuum ENVIRONMENT_ID` collects AWS Continuum findings (AWS CLI v2.38.5 or later). `import github` reads code scanning alerts without changing GitHub:

```bash
npx @openai/codex-security import github example/repository --format json > /path/outside/repository/alerts.json
npx @openai/codex-security import github example/repository \
  --github-alert 12 --github-alert 18 --format json
```

Save the output outside the checkout. `--github-ref` selects a Git reference and `--github-state` selects `open` (default), `closed`, `dismissed`, `fixed`, or `all`.

## `policy` and `scan-components`

```bash
npx @openai/codex-security policy .
npx @openai/codex-security policy . --headless --json
```

`policy` saves a draft outside the repository; review it before copying `SECURITY.md` to the target. `scan-components` scans services or packages separately; the output directory must be new or empty and outside the Git worktree. `--max-cost USD` limits each component scan, not planning or cross-component matching.

```bash
npx @openai/codex-security scan-components . --auto --plan-only \
  --output-dir /path/outside/repository/component-plan
```

```bash
npx @openai/codex-security scan-components . \
  --components-file /path/outside/repository/component-plan/components.json \
  --output-dir /path/outside/repository/components
```

## `publish scan`

```text
usage: codex-security publish scan [SCAN_DIR] --to linear
                                   [--linear-team TEAM_ID]
                                   [--project PROJECT_ID]
                                   [--linear-api-key KEY]
                                   [--linear-assignee EMAIL_OR_USER_ID]
                                   [--dry-run] [--json]
```

The usage line above (from the official page) shows the Linear form only. Publishes selected findings from a completed, sealed scan to Linear or a custom findings service; repeat `--finding-id ID` to select a subset for Linear. `--linear-team` (or `CODEX_SECURITY_LINEAR_TEAM`) is required, `--project` and `--linear-api-key` fall back to `CODEX_SECURITY_LINEAR_PROJECT` / `CODEX_SECURITY_LINEAR_API_KEY`, and `--linear-assignee` requires an API key. Without an API key the command starts Codex with your connected Linear app (run `login` first); prefer the environment variable over the flag. Each non-dry-run invocation attempts a new issue for every selected finding unless `--skip-existing` finds a recorded success for that occurrence, team, and project; it does not inspect remote issues. Failures keep created issues and exit `2` (review `--json` results before retrying). Issue descriptions and dry-run output can include source snippets and vulnerability details, so check who can view the destination.

```bash
npx @openai/codex-security publish scan --scan latest \
  --to custom --findings-url http://localhost:3000
```

The plain `http://localhost` URL above is for a service on your own machine only. A custom service receives the complete sealed findings and repository target ID. Use HTTPS for services outside your local machine and inspect the payload with `--dry-run --json` first; the CLI does not send model credentials to it.

## `publish findings`

Save scanner findings locally or publish them to Daybreak. Preview first:

```bash
npx @openai/codex-security publish findings /path/to/dependabot.jsonl \
  --to local --repository ./project --provider github \
  --source-key github.com/OWNER/REPO/dependabot --dry-run --format json

npx @openai/codex-security publish findings /path/to/dependabot.jsonl \
  --to local --repository ./project --provider github \
  --source-key github.com/OWNER/REPO/dependabot

npx @openai/codex-security findings imported ./project --format json
```

For providers that support Cloud, keep the same file, provider, and source key, set `--to cloud`, pass the connected repository URL or Cloud ID to `--repository`, preview with `--dry-run --format json`, then rerun without `--dry-run` and confirm.

## Finding review and feedback

`classify-severity`, `suggest-owners`, `dedupe`, and `verify-fix` work with existing findings (`suggest-owners` does not assign tickets). `feedback` sends a problem description to OpenAI:

```bash
npx @openai/codex-security feedback SCAN_ID \
  --reason "The scan stopped before it finished" --json
```

Logs are excluded by default; add `--include-logs` only when you can share the included source, prompts, findings, and tool output with OpenAI.

## `validate` and `patch`

```bash
npx @openai/codex-security validate findings.json "Possible SQL injection in src/query.ts:42"
npx @openai/codex-security patch findings.json "Missing authorization check in src/routes.ts:18"
npx @openai/codex-security validate "Possible SQL injection" --effort high
npx @openai/codex-security patch OCCURRENCE_ID
npx @openai/codex-security patch --scan SCAN_ID --severity high --json     # --scan latest = latest completed scan
npx @openai/codex-security patch --scan SCAN_ID --severity high --create-pr
npx @openai/codex-security patch --linear-issue SEC-123 --linear-issue SEC-124
npx @openai/codex-security patch --linear-project "Security backlog" --linear-filter '{"labels":{"name":{"eq":"security"}}}'
```

Each positional argument accepts literal text or a file path (current directory); `--effort` selects reasoning effort. `validate` uses a read-only sandbox to assess source evidence without building or running the target; it accepts `--context`, `--context-file`, `--knowledge-base`, and `--output-schema`, but not `--json`. Comparing scans alone doesn't prove a fix worked; use `validate` to recheck. `patch` supports `--json` for saved findings, literal text, and file inputs. `--create-pr` commits only verified patch files and opens a draft GitHub pull request or GitLab merge request with the corresponding CLI; if push or PR creation fails, run the printed `patch --resume-pr BRANCH` from the same repository. Linear: set `CODEX_SECURITY_LINEAR_API_KEY` or `LINEAR_API_KEY` (personal key) or `LINEAR_ACCESS_TOKEN` (OAuth); the CLI excludes completed and canceled issues unless the filter sets `state` and doesn't change the Linear issues. Verified and already-fixed findings don't trigger `--fail-on-severity`.

## `login`, `logout`, `info`

```bash
npx @openai/codex-security login
npx @openai/codex-security login --device-auth
npx @openai/codex-security login status
npx @openai/codex-security logout
printenv OPENAI_API_KEY | npx @openai/codex-security login --with-api-key
printenv CODEX_ACCESS_TOKEN | npx @openai/codex-security login --with-access-token
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `--auth` | `auto` / `chatgpt` / `api-key` | `auto` | `chatgpt` uses stored credentials; `api-key` uses the environment `OPENAI_API_KEY` / `CODEX_API_KEY` |
| `--provider openrouter` | string | — | Requires `OPENROUTER_API_KEY`; example model `anthropic/claude-sonnet-4.5` |
| `--provider fireworks` | string | — | Requires `FIREWORKS_API_KEY`; example model `accounts/fireworks/models/qwen3-235b-a22b` |
| `--provider amazon-bedrock` | string | — | Uses AWS credentials (`AWS_PROFILE` + `AWS_REGION`, `AWS_BEARER_TOKEN_BEDROCK`, or the standard AWS credential chain; temporary access keys need `AWS_SESSION_TOKEN`); no `--auth`, OpenAI login, or OpenAI API key needed |
| `--model` | string | — | Model ID for the selected provider (Bedrock model ID for `amazon-bedrock`) |

| Bedrock access | Model ID | Region |
|----------------|----------|--------|
| Daybreak Blue | `openai.gpt-daybreak-blue-5.6-sol` | `us-east-2` |
| Daybreak Red | `openai.gpt-5.6-cyber` | `us-east-2` |

## Notes

- Authentication selection (`--auth auto`): when both a ChatGPT sign-in and `OPENAI_API_KEY` / `CODEX_API_KEY` exist, interactive text-output scans ask which to use; CI, JSON and JSONL scans, and other non-interactive scans use the environment API key; dry runs don't prompt or load credentials. `unset OPENAI_API_KEY CODEX_API_KEY` makes stored credentials the automatic default.
- `openrouter` and `fireworks` providers also support `bulk-scan`.
- Daybreak Blue and Daybreak Red require Trusted Access for Cyber approval (enterprise access application or your OpenAI account team), then AWS provisioning on Bedrock; Daybreak Red approval includes GPT-5.6 Cyber. Saved local reports, `scans show`, and `export` work without cloud credentials; uploading to Codex Security Cloud needs a separate ChatGPT sign-in. `info` and `scan --dry-run` don't test AWS credentials or model access; run a scan to check. The CLI supports cost estimates and `--max-cost` for the two Daybreak Bedrock model IDs (AWS Standard prices including the AWS fee; not a billing cap).
- Time limit: when `--max-time` expires discovery stops and the report combines the completed reviews. The cost limit is an estimate: in-progress requests can finish slightly above it; if a deep scan reaches the limit after discovery it can seal a completed result with a budget warning (exit `0`, or `1` if findings meet the threshold), otherwise it returns `2`.
- Result locations: without `--output-dir`, results persist under `$CODEX_HOME/state/plugins/codex-security/scans/<repository>` (`CODEX_HOME` defaults to `~/.codex`); `CODEX_SECURITY_STATE_DIR` moves them to `$CODEX_SECURITY_STATE_DIR/scans/<repository>` and also moves the workbench database (`workbench.sqlite3`). The output directory must be outside the scanned directory and enclosing Git worktree; results can contain source excerpts and vulnerability details.
- Scan output: by default progress, completion summaries, and errors go to stderr; interactive terminals show a live dashboard (phase, reviewed files, activity, token usage, estimated cost) whose session details aren't redacted. The completion summary shows open repository finding count, severity breakdown, elapsed time, report path, result directory, and token usage and estimated cost when available; informational findings count toward the total, but severity policies evaluate only `critical`, `high`, `medium`, `low` findings from the current scan. `CODEX_SECURITY_LOG_LEVEL=debug` (or `LOG_LEVEL=debug` when unset) enables the `--verbose` diagnostics.
- `scan --json` writes one JSON document: `manifest.scan` holds status and scope, `findings` the current findings, `repositoryFindings` also earlier open ones, `review.excludedPaths` the recorded exclusions, plus `scanDir`, `reportPath`, `artifactsDir`, `threatModel` / `threatModelPath`; patching adds patch results and any created pull request. A completed scan still prints the full JSON when a severity policy returns exit `1`. `codex-security scan --json` emits one JSON document, while `codex exec --json` emits a JSON Lines event stream.
- Scan artifacts: `scan-manifest.json` (identity, status, target, scope, producer, sealed artifact records with hashes), `findings.json`, `report.md`, `threatmodel.md` (when available), `artifacts/`, `exports/results.sarif` (when produced). Read `scan.status` for completion, `scan.scope` for the configured scope, and `scan.review.excludedPaths` for exclusions; a completed scan can still leave in-scope files unreviewed. An eligible interrupted deep scan can continue with `scans resume SCAN_ID`.
- Exit codes: `0` scan or bulk campaign completed and passed its severity policy, publication completed without failures, or another command succeeded; `1` a completed scan or bulk campaign meets the severity threshold, `verify-fix` reports an unfixed finding (none inconclusive), or a confirmed import excludes local records or returns a partial Cloud result; `2` input, execution, result-integrity, required-output, or export failure, a publication with failed findings, or an inconclusive `verify-fix`; `130` Ctrl-C; `143` SIGTERM. Coverage gaps don't change a completed scan's exit code or bypass its severity policy; exit `0` doesn't mean every file was reviewed. With structured output, completed scans and partial publications still write available results to stdout.
- Local scan permissions: CLI and SDK scans run with your local OS permissions; the scan profile permits reading the local filesystem and writing to workspace roots. Execution approvals are reviewed automatically and **may grant extra permissions** for an operation; use `--codex 'approval_policy="never"'` (SDK: `codexOverrides.approval_policy: "never"`) to deny permission requests. Host and network restrictions still apply. Scan and workbench processes can inherit your environment (unrelated API tokens, cloud credentials), so remove them first.
- Prerequisites: Node.js 24 or 26, or 22.13.0 or later; scans, bulk scans, exports, scan history, and saved findings also need Python 3.10+ (3.10 needs `tomli`); use `--python` with `scan`, `bulk-scan`, or `export`, or set `PYTHON`. For CI keep the API key scoped to the scan step in a trusted workflow. Set `OPENAI_API_KEY` or `CODEX_API_KEY`, sign in with `login`, or use an existing file-backed Codex sign-in.
- Updated 2026-12-23 against the current reference (`scan`, subcommand sections, and publish commands; option tables are summarized, not exhaustive): `--max-time-hours` is now `--max-time` (minutes), deep-scan defaults moved from `config.toml` to a project configuration file, and `coverage.json` is no longer listed among the artifacts.
- Source: https://learn.chatgpt.com/docs/security/cli/reference (`.md` twin retrieved 2026-12-23).

## Related

- [Codex Security CLI quickstart](./cli-quickstart.md)
- [Run bulk security scans](./cli-bulk-scans.md)
- [Codex Security CLI FAQ](./cli-faq.md)
- [Run Codex Security in CI](./cli-ci.md)
- [Codex Security TypeScript SDK](./sdk.md)
