---
source: https://geminicli.com/docs/release-confidence
---

# Release confidence strategy

Three-level checklist and go/no-go gate the release manager uses before promoting a `preview` release to `stable`.

## Signature / Usage

Preview dogfooding and CUJ setup commands:

```bash
npm install -g @google/gemini-cli@preview
```

```text
npm uninstall -g @google/gemini-cli
```

```text
npm cache clean --force
```

```text
gemini --version
```

```text
gemini "Tell me a joke"
```

```text
echo "Summarize this" | gemini
```

## Options / Props

| Level | Gate | Requirement |
| --- | --- | --- |
| 1 | CI/CD health | All workflows in `.github/workflows/ci.yml` pass on `main` (nightly) or the release branch (preview/stable); Linux and macOS; lint, typecheck, unit tests in `packages/core` and `packages/cli`, build and bundle. |
| 1 | E2E tests | All workflows in `.github/workflows/chained_e2e.yml` pass on Linux, macOS and Windows; `sandbox:none` and `sandbox:docker` on Linux. |
| 1 | Post-deployment smoke tests | `smoke-test.yml` runs after npm publish; `npx -y @google/gemini-cli@<tag> --version` must return the correct version; currently `ubuntu-latest`. |
| 2 | Dogfooding via `preview` | Maintainers use the `preview` release for at least one week before promotion to `stable`. |
| 2 | CUJ checklist | Manual run by a release manager before promoting preview to stable. |
| 2 | Pre-launch bug bash | Required for Tier 1 and 2 launches; scheduled at least 72 hours in advance. |
| 3 | Dashboard health | The team's internal monitoring dashboard, "Tool Call" tab: no spikes in errors. |
| 3 | Model evaluation | The team's internal offline evals dashboard: the release's recurring run is within average eval runs. |

## Notes

- The source names the two Level 3 dashboards by Google-internal short links; they are not reachable outside Google and are omitted here.
- Level 1 failures mean the release is a no-go.
- CUJ checklist: setup (uninstall any existing global version, optionally clear npx cache, install preview, verify version); authentication (`/auth` in interactive mode: Sign in with Google, API Key, Vertex AI); basic prompting (`gemini "Tell me a joke"` and an interactive follow-up); piped input; context management (`@file`); settings (`/settings`); function calling (ask gemini to create a file named hello.md with the content 'hello world'). If any CUJ fails, the release is a no-go until a patch is applied to the `preview` channel.
- Bug bash tiers: Tier 1 Industry-Moving News; Tier 2 Important News for Our Users; Tier 3 Relevant, but Not Life-Changing; Tier 4 Bug Fixes. Consider a bug bash for any release with a blog post, coordinated social media announcements, press outreach or a "Turbo" launch event.
- Go/no-go before triggering the `Release: Promote` workflow: Level 1 green for the commit of the current `preview` tag; Level 2 preview out for one week with CUJ checklist complete and no blocking issues; Level 3 dashboard and model evaluation show no regressions.
- The `go/...` dashboards are Google-internal links referenced as-is by the source.
- Source: https://geminicli.com/docs/release-confidence (v0.72.1, retrieved 2026-12-07)

## Related

- [Release channels and cadence](./release-channels.md)
- [Integration tests](./integration-tests.md)
