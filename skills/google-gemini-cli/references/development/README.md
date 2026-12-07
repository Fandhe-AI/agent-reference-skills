# development

| Name | Description | Path |
| --- | --- | --- |
| Contribution guide: process and pull requests | CLA, issue selection, code review with the automated review tool, self-assignment, and PR guidelines | [contributing-guide.md](./contributing-guide.md) |
| Development setup and workflow | Prerequisites, build, run, test, lint, debug, and manual publish for a source checkout | [contributing-dev-setup.md](./contributing-dev-setup.md) |
| Sandboxing for development | Seatbelt profiles on macOS, container-based sandboxing, and proxied networking from source | [contributing-sandboxing.md](./contributing-sandboxing.md) |
| Documentation contribution | Process, structure, style, and linting rules for contributing to the docs | [contributing-docs.md](./contributing-docs.md) |
| Local development: tracing | OpenTelemetry traces for model calls and tool calls, viewed with Genkit, Jaeger, or Google Cloud | [local-tracing.md](./local-tracing.md) |
| Integration tests | End-to-end tests that run the built gemini bundle and verify behavior against the file system | [integration-tests.md](./integration-tests.md) |
| Memory and performance regression tests | Nightly suites comparing heap growth, wall-clock, CPU, and event loop delay against baselines | [memory-and-perf-tests.md](./memory-and-perf-tests.md) |
| Behavioral evaluations and the Eval Development Kit (EDK) | Tests asserting on agent behavior such as tool calls, call ordering, and avoiding destructive commands | [behavioral-evals.md](./behavioral-evals.md) |
| Issue and PR automation | GitHub workflows that triage issues, audit and label PRs, unassign inactive assignees, and size-label PRs | [issue-and-pr-automation.md](./issue-and-pr-automation.md) |
| Package overview | The @google/gemini-cli and @google/gemini-cli-core packages managed as npm workspaces | [npm-packages.md](./npm-packages.md) |
| Release channels and cadence | nightly, preview, and stable npm channels, promoted weekly, in dev and prod environments | [release-channels.md](./release-channels.md) |
| Manual releases, rollback and patching | GitHub Actions workflows for manual releases, dist-tag rollback, and automated patch releases via /patch | [release-patching.md](./release-patching.md) |
| Release validation, dry runs and release internals | Smoke-testing a published release, dry-running the publish pipeline, and how release artifacts are built | [release-process-internals.md](./release-process-internals.md) |
| Release confidence strategy | Three-level checklist and go/no-go gate for promoting a preview release to stable | [release-confidence.md](./release-confidence.md) |
| Example proxy script | Example HTTPS allowlist proxy for GEMINI_SANDBOX_PROXY_COMMAND that allows CONNECT on port 443 only | [sandbox-proxy-script.md](./sandbox-proxy-script.md) |
