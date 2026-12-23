# Run Codex Security in CI

Run Codex Security in CI to review pull or merge requests, scan your default branch, and save findings and coverage reports. Choose the Codex Security GitHub Action, the GitLab pipeline, or the CLI on another CI system.

## Signature / Usage

Store an OpenAI API key with Codex Security access in the CI secret store as `CODEX_SECURITY_API_KEY` and map it to the scan process's `OPENAI_API_KEY`. Scheduled repository scan with the GitHub Action (`.github/workflows/codex-security-repository.yml`):

```yaml
name: Codex Security repository

on:
  workflow_dispatch:
  schedule:
    - cron: "23 7 * * 1" # Mondays at 07:23 UTC

permissions:
  contents: read

jobs:
  security:
    runs-on: ubuntu-24.04
    timeout-minutes: 120
    steps:
      - name: Check out the repository
        uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false

      - name: Scan the repository
        id: security
        uses: openai/codex-security@a98b35d7eef9f85c298c86229445bb64ac427aaf # action-v0.9.1
        with:
          scope: repository
          model: gpt-5.6-sol
          # For approved Daybreak Blue access, uncomment the next input.
          # cyber-access-program: daybreak_blue
          effort: high
          fail-on-severity: none
          upload-artifacts: "true"
        env:
          OPENAI_API_KEY: ${{ secrets.CODEX_SECURITY_API_KEY }}
```

Scan cost: these workflows use your API key and may incur charges. This scheduled example omits `max-cost`; the linked pull-request template sets an estimated $5 threshold per scan (requests in progress can exceed it).

Pull requests: copy the official pull-request workflow (`https://github.com/openai/codex-security/blob/a98b35d7eef9f85c298c86229445bb64ac427aaf/github-action/examples/pull-request.yml`) to `.github/workflows/codex-security-pr.yml` and replace `REPLACE_WITH_REVIEWED_COMMIT` with `a98b35d7eef9f85c298c86229445bb64ac427aaf` (`action-v0.9.1`). The scan job skips fork PRs.

Optional SARIF upload needs these permissions, plus GitHub Code Security for private or internal repositories:

```yaml
permissions:
  contents: read
  security-events: write
  actions: read # Required for private repositories
  pull-requests: read # Required only in the PR workflow
```

```yaml
- name: Upload security findings
  if: ${{ always() && steps.security.outputs.sarif-upload-ready == 'true' }}
  uses: github/codeql-action/upload-sarif@b96794f015dfd88f77b49b1c93e0fa7110f94c63 # v4.38.0
  with:
    sarif_file: ${{ steps.security.outputs.sarif-path }}
    sha: ${{ steps.security.outputs.scanned-sha }}
    ref: ${{ steps.security.outputs.analysis-ref }}
    category: codex-security-repository
```

For the PR workflow use `category: codex-security-pr`. The following gate applies to the pull-request workflow only (its expressions use pull-request event data and it does not work with the scheduled workflow above). To require a successful, completed scan (a skipped job otherwise counts as success), add `outputs: { scan-status: "${{ steps.security.outputs.scan-status }}" }` to the `security` job of the pull-request workflow and add this job:

```yaml
security-gate:
  name: ${{ github.event.action == 'edited' && github.event.changes.base == null && 'metadata / ' || '' }}Codex Security gate / ${{ github.event.pull_request.base.ref }}
  needs: security
  if: always() && (github.event.action != 'edited' || github.event.changes.base != null)
  runs-on: ubuntu-24.04
  steps:
    - name: Require a successful, completed scan
      env:
        SCAN_RESULT: ${{ needs.security.result }}
        SCAN_STATUS: ${{ needs.security.outputs.scan-status }}
      run: test "$SCAN_RESULT" = success && test "$SCAN_STATUS" = completed
```

On other CI systems install `@openai/codex-security`, run it with `--auth api-key` on a repository or diff target, and write the output to a private directory outside the Git worktree.

## Options / Props

| Exit | Action result |
|------|---------------|
| `0` | `scan-status: completed`, `policy-status: passed` |
| `1` | `scan-status: completed`, `policy-status: failed` (findings at or above `fail-on-severity`) |
| `2` or interrupted | `scan-status: failed`, `policy-status: not-evaluated` |

Action inputs used above: `scope` (`repository`), `paths` (newline-separated literal paths, repository scope only), `model`, `cyber-access-program` (`standard`, `daybreak_blue`, `daybreak_red`), `effort`, `fail-on-severity` (`none` for report-only), `max-cost`, `upload-artifacts`.

## Notes

- Run the workflow only for repositories and pull requests you trust: scans use the runner's local permissions and don't pause for approval. Keep unrelated credentials and deployment steps in separate jobs, and keep `persist-credentials: false` with the scan immediately after checkout.
- On self-hosted runners and in job containers provide a working sandbox, Linux x64, Node.js 24, and Python 3.11 or later.
- The scanner reads applicable `SECURITY.md` guidance from the checkout, including changes made in the PR, so review those with the code.
- Saved reports can contain source snippets and vulnerability details (default retention seven days); don't recursively upload the Action's `results-directory`.
- Check scan completeness separately from the severity policy: an incomplete scan can report no findings.
- To invoke the plugin through `codex exec` see code-changes.md.
- Updated 2026-12-23: the earlier hand-written CLI workflow was replaced by the official GitHub Action workflow.
- Source: https://learn.chatgpt.com/docs/security/cli/ci and https://learn.chatgpt.com/docs/security/cli/ci/github (`.md` twins retrieved 2026-12-23).

## Related

- [Codex Security CLI reference](./cli-reference.md)
- [Run Codex Security in GitLab CI/CD](./cli-ci-gitlab.md)
- [Review code changes for security](./code-changes.md)
