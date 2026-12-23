<!-- source: https://platform.claude.com/docs/en/cli-sdks-libraries/cli/apply / last verified: 2026-12-23 -->

# Manage resources as code with ant apply

`ant apply` creates and updates Claude API resources (agents, environments, skills, memory stores, deployments, vaults) from files in your repository, shows a plan for approval, and records created IDs in `claude-lock.json`.

## Signature / Usage

```bash
# Apply a single file (kind inferred from path, here agents/)
ant apply agents/summarizer.md

# Apply a whole project directory
ant apply .

# Print the detailed plan only
ant apply --dry-run .

# CI: apply without confirmation
ant apply --yes .
```

```markdown
---
name: Summarizer
model: claude-opus-5-6
tools:
  - type: agent_toolset_20260401
---

You are a helpful assistant that writes concise summaries.
```

Run in CI with GitHub Actions and Workload Identity Federation, applying on every push to `main`. Before you turn the workflow on, run the first `ant apply` on your machine and commit `claude-lock.json`: the last step commits changes only to a lockfile that Git already tracks, and if a run's lockfile never reaches the default branch, the next run creates the resources again.

Adapted (not in the official docs): `actions/checkout` is pinned to a commit SHA instead of `@v5`, and the CLI is installed in a user-writable directory instead of with `sudo` in `/usr/local/bin`.

```yaml
name: ant apply
on:
  push:
    branches: [main]
    paths-ignore: [claude-lock.json] # so the lockfile commit doesn't start this workflow again

jobs:
  apply:
    runs-on: ubuntu-latest
    environment: agents-prod # protect it in GitHub: required reviewers, main only
    concurrency: ant-apply # one apply at a time
    permissions:
      id-token: write # to request the identity token
      contents: write # to push the lockfile commit
    env:
      ANTHROPIC_FEDERATION_RULE_ID: fdrl_...
      ANTHROPIC_ORGANIZATION_ID: 00000000-0000-0000-0000-000000000000
      ANTHROPIC_SERVICE_ACCOUNT_ID: svac_...
      ANTHROPIC_IDENTITY_TOKEN_FILE: /tmp/gha-jwt
    steps:
      - uses: actions/checkout@fbc6f3992d24b796d5a048ff273f7fcc4a7b6c09 # v5.1.0
        with:
          ref: main # the tip of main, so a queued run has the previous run's lockfile commit
      - name: Install the ant CLI
        run: |
          VERSION=2.24.0
          mkdir -p "$RUNNER_TEMP/bin"
          curl -fsSL "https://github.com/anthropics/anthropic-cli/releases/download/v${VERSION}/ant_${VERSION}_linux_amd64.tar.gz" \
            | tar -xz -C "$RUNNER_TEMP/bin" ant
          echo "$RUNNER_TEMP/bin" >> "$GITHUB_PATH"
      - name: Fetch GitHub OIDC token
        run: |
          curl -fsS -H "Authorization: Bearer $ACTIONS_ID_TOKEN_REQUEST_TOKEN" \
            "$ACTIONS_ID_TOKEN_REQUEST_URL&audience=https://api.anthropic.com" \
            | jq -r .value > "$ANTHROPIC_IDENTITY_TOKEN_FILE"
      - name: Apply
        run: ant apply --yes .
      - name: Commit the lockfile
        if: always() # a partial apply still records what it created
        run: |
          git diff --quiet claude-lock.json && exit 0 # nothing changed
          git config user.name "github-actions[bot]"
          git config user.email "github-actions[bot]@users.noreply.github.com"
          git commit -am "Update claude-lock.json [skip ci]"
          git pull --rebase # main can move during the apply, and a plain push would then be rejected
          git push
```

## Options / Props

| Flag | Effect |
|------|--------|
| `--dry-run` | Print the plan and exit without applying or writing the lockfile. Exits 0 even when the plan is blocked. |
| `--yes` | Apply without asking for confirmation. Required when there's no terminal. |
| `--force` | Apply even where a resource was changed, archived, or deleted outside these files. |
| `--prune` | Remove resources that are in the lockfile but no longer declared in a file. |
| `--upgrade` | Re-resolve skills referenced by GitHub URL, which otherwise stay pinned to the commit recorded in the lockfile. |
| `--lock-file <path>` | Use this lockfile instead of searching upward from the current directory. Keep one for each organization or workspace: `ant apply` refuses a lockfile whose organization or workspace doesn't match your credentials. |
| `--verbose`, `-v` | Show unchanged resources and full field values in the plan. |

## Notes

- Requires CLI version 1.30.0 or later; vault files need 1.34.0 or later.
- Run from the repository root: the first apply writes `claude-lock.json` in the current directory. Commit it; it records each resource's ID, `version`, `hash` and `remote_hash`, plus the `origin` (`base_url`, `organization_id`, `workspace_id`). To detect an edit made outside the files it compares an agent's or skill's recorded version, and for other resources the `updated_at` timestamp recorded in `stamp`.
- File layout by kind: environment = YAML in `environments/`; memory store = YAML in `memory_stores/`; deployment = Markdown in `deployments/` (frontmatter is the request body, prose is the first message of each session); skill = directory with `SKILL.md` at its root (conventionally under `skills/`); vault = YAML in `vaults/` with only `display_name` and optional `metadata`.
- Any resource except a skill can be YAML, JSON, or Markdown. In Markdown the frontmatter is the body and the prose fills the kind's text field (agent `system`, environment / memory store `description`, deployment first message). A vault Markdown file with prose is refused.
- Resources refer to each other by relative path wherever the API expects an ID (e.g. `../skills/pr-summary`, `./reviewer.md`); `ant apply` creates them in dependency order and pins agent and skill references to the version just applied. To point at an unmanaged resource, write its ID (`agent_...`, `skill_...`). A skill reference can also be `https://github.com/<owner>/<repo>/tree/<branch>/<dir>` (set `GITHUB_TOKEN` for private repositories).
- A path can also be a glob. Under `skills` a glob references every skill it matches and skips other matches; under an agent's `tools` a path or glob names YAML/JSON files whose contents (one tool or a list) are inserted at that position (keep them in a subdirectory such as `agents/tools/`). A path or glob that matches nothing is an error. A path under `multiagent.subagents.predefined_agents` or `multiagent.workflows.predefined_agents` needs CLI 1.40.0 or later.
- Kind inference order: (1) top-level `type` field, (2) the directory the file is directly in (`agents/`, `environments/`, `memory_stores/`, `deployments/`, `vaults/`), (3) a file name starting with the kind (not for vaults; keep vault files in `vaults/` or set `type: vault`). Unmatched files are skipped unless named on the command line; a named unmatched Markdown file is treated as an agent, a named unmatched YAML/JSON file is an error.
- `ant apply` with no arguments reconciles every file the lockfile tracks. At a terminal it also lists untracked resource files under the lockfile's directory and offers to add them. Deleting a field clears it if the API allows. If a resource was edited, archived, or deleted outside these files, the plan ends with `This plan cannot be applied:` and exits with `refusing to apply`; use `--force`. Some older CLI versions refuse an unedited deployment because they read the response `async_tools` field as an edit; update to 2.18.0 or later, which instead refuses a deployment paused or unpaused since its last apply (check nothing else changed, then `--force` that once).
- Deleting a file leaves its resource in place with a warning; `--prune` removes it (archive, or delete for a skill). Renaming a file declares a new resource.
- It cannot adopt resources created in the Console or with `ant beta:agents create`; applying a file for an existing agent creates a second one. Console **Export as code** downloads include their own `claude-lock.json`.
- CI: without a terminal it stops with `cannot ask for confirmation without a terminal; re-run with --yes to apply, or --dry-run to see the plan only`. Run `ant apply --yes .` on the default branch (a bare `ant apply --yes` skips newly added files), `ant apply --dry-run .` on pull requests, commit the updated `claude-lock.json` even after a partial failure, run one apply at a time (a second run is stopped only for the same user, machine, and lockfile), and authenticate with Workload Identity Federation as an identity that reaches the organization and workspace in the lockfile.
- Adapted from the official workflow: the `actions/checkout` ref is pinned to the commit SHA of its `v5.1.0` tag, and the CLI archive is extracted into `$RUNNER_TEMP/bin`, which is added to `$GITHUB_PATH`, instead of into `/usr/local/bin` with `sudo`, because the install doesn't need administrator rights.
- Source: https://platform.claude.com/docs/en/cli-sdks-libraries/cli/apply (retrieved 2026-12-23).
- This is the CLI for the Claude API (platform.claude.com), distinct from the Claude Code CLI (see anthropic-claude-code). The "skill" resource here is a Managed Agents skill bundle, not a Claude Code Agent Skill.

## Related

- [CLI quickstart](./cli-quickstart.md)
- [CLI scripting and automation](./cli-scripting.md)
- [Connect to a Managed Agents session](./cli-sessions-connect.md)
