<!-- source: https://code.claude.com/docs/en/auto-mode-config.md / last verified: 2026-11-14 -->

# Configure auto mode

Auto mode lets Claude Code run without routine permission prompts by routing tool calls through a classifier that blocks anything irreversible, destructive, or aimed outside your environment. Deny and explicit ask rules are evaluated *before* the classifier and still block/prompt. This page is the configuration reference; see permission-modes docs for what auto mode is and how to enable it.

Available to all users on every provider (Anthropic API, Claude Platform on AWS, Amazon Bedrock, Google Cloud's Agent Platform, Microsoft Foundry, signed-in Claude apps gateway). By default, the classifier trusts only the working directory and the current repo's configured remotes.

## Common boundaries

Auto mode allows pushes to any branch of the working repository, including the default branch, and PR creation by default (since v2.1.211; before that, only the working branch, Claude-created branches, and the default branch). A non-default branch whose name marks it as a deploy target (`production`, `release`, `gh-pages`) isn't covered by that default — the classifier judges it on its own terms. Force pushes, secrets entering a commit, or content that would leave the repo via CI/deploy stay blocked regardless.

### Add a human checkpoint

```json
{ "permissions": { "ask": ["Bash(git push *)", "Bash(gh pr create *)"] } }
```

| Boundary | Mechanism | Behavior in auto mode |
| --- | --- | --- |
| Prompt before the action | `permissions.ask` | Always prompts for content-scoped rules; classifier can't auto-approve |
| Never run the action | `permissions.deny` | Blocks before the classifier is consulted; nothing can override it |
| One-off boundary for this session | State it in conversation | Classifier blocks it, but can be lost to context compaction — use `ask`/`deny` for a durable guarantee |

## Where the classifier reads configuration

The classifier reads the same CLAUDE.md content Claude reads, so project-wide instructions steer both. For cross-project rules, use the `autoMode` settings block:

| Scope | File | Use for |
| --- | --- | --- |
| One developer | `~/.claude/settings.json` | Personal trusted infrastructure |
| Organization-wide | Managed settings | Trusted infrastructure distributed to all developers |
| `--settings` flag or Agent SDK | Inline JSON | Per-invocation overrides for automation |

**Not read** from `.claude/settings.json` or `.claude/settings.local.json` (project-directory files a repo or build step could inject rules into). Before v2.1.207, `.claude/settings.local.json` was also read — move any `autoMode` there to `~/.claude/settings.json`. Entries from each scope combine additively; a developer-added `allow` entry can override an organization `soft_deny` entry.

## Define trusted infrastructure

`autoMode.environment` is usually the only field needed. Three entry kinds (v2.1.198+; before v2.1.195 only the first five):

- **Context slots** (no rules of their own; describe posture): Organization, Primary use of Claude Code, Cloud provider(s), Repository visibility, Internal sharing/snippet hosting, Org-specific CLIs, Secrets management, CI/CD deploy targets, Network posture, Host containment, Protected deployment namespaces/environments, Data retention/declassification. Host containment defaults to an ordinary developer machine or CI runner with open internet; if Claude Code runs in a container, VM, or pod with an egress allow-list or neighbors it must not touch, name the allowed hosts, whether the cloud metadata endpoint should be reachable, and which cloud project, cluster, or registry the task uses and under what identity. Until this entry names that identity, the classifier blocks requests for the host's own credentials (requires v2.1.257 or later).
- **Trust slots** (name what's inside the boundary; default `None configured` except repo/source-control which default to the working repo+remotes): Trusted repo, Source control, Trusted internal domains, Trusted cloud buckets, Key internal services, Internal package registry.
- **Sensitivity slots** (name what protective rules treat as high-risk; default to broad heuristics like `prod`/`production` in the name): Sensitive data locations & audiences, Sensitive remote targets, Protected IaC scopes.

```json
{
  "autoMode": {
    "environment": [
      "$defaults",
      "Source control: github.example.com/acme-corp and all repos under it",
      "Trusted cloud buckets: s3://acme-build-artifacts, gs://acme-ml-datasets",
      "Trusted internal domains: *.corp.example.com, api.internal.example.com",
      "Key internal services: Jenkins at ci.example.com, Artifactory at artifacts.example.com"
    ]
  }
}
```

Include the literal string `"$defaults"` to splice in the built-in entries alongside your own (position matters). Entries are prose, not regex/tool patterns — write them like describing your infrastructure to a new engineer: organization/primary use, source control orgs, cloud providers and trusted buckets, trusted internal domains, key internal services, internal package registry, sensitive data locations & audiences, sensitive remote targets, protected IaC scopes, additional context. (The registry/sensitivity entries require v2.1.195+.)

## Generate environment entries with `/auto-mode-setup`

`/auto-mode-setup` has Claude Code draft `autoMode.environment` entries (and sometimes rule entries) from your project and your recent sessions in it; if you accept the draft, it's written to `~/.claude/settings.json`. It requires a Pro, Max, or Team plan and Claude Code v2.1.228 or later (native Windows: v2.1.233 or later), can't be run in a cloud session, and needs feature-flag fetching (not available in a session where you've turned flag fetching off).

It always reads this project's `CLAUDE.md`, `README.md`, config files, and git remotes; your `autoMode` and `permissions.allow` settings; and the hosts, buckets, and command names from commands Claude ran in your recent sessions in this project (never your messages). Two optional scans add the first word of each command in your shell history, and the remote hosts and names of repositories under your home directory. You accept or discard the draft as a whole. On accept, Claude Code writes the `environment` list without `"$defaults"` (the draft spells out the unchanged built-ins) and includes `"$defaults"` in each of `allow`, `soft_deny`, and `hard_deny` lists it adds entries to (unless you already wrote an `allow` list without it), then offers to remove `permissions.allow` rules that auto mode ignores (such as `Bash(*)`) or that auto-approve destructive commands. Run `claude auto-mode config` to see the effective result. To stop the "Teach auto mode about your environment?" dialog, select **Don't show again**; to turn the command off set `skillOverrides` `"auto-mode-setup": "off"` (it's a built-in command, so `disableBundledSkills` doesn't turn it off).

### Edit rules from `/permissions`

Run `/permissions` and select the **Auto mode** tab to view and edit classifier rules and `environment` entries without opening a settings file. Requires Claude Code v2.1.246 or later; appears only when auto mode is available to your session.

## Override the block and allow rules

```json
{
  "autoMode": {
    "environment": ["$defaults", "Source control: github.example.com/acme-corp and all repos under it"],
    "allow": ["$defaults", "Deploying to the staging namespace is allowed: staging is isolated from production and resets nightly"],
    "soft_deny": ["$defaults", "Never run database migrations outside the migrations CLI, even against dev databases"],
    "hard_deny": ["$defaults", "Never send repository contents to third-party code-review APIs"]
  }
}
```

Precedence inside the classifier: `hard_deny` (unconditional) > `soft_deny` (blocks unless overridden) > `allow` (exceptions to `soft_deny`) > explicit user intent (overrides remaining soft blocks only when the message directly and specifically names the exact action — general requests like "clean up the repo" don't count). **Omitting `"$defaults"` from an array discards the built-in rules for that section entirely** — only do this after reviewing `claude auto-mode defaults` output and copying what you still want.

## Suspend shell allow rules

```json
{ "autoMode": { "classifyAllShell": true } }
```

By default, narrow Bash/PowerShell allow rules (e.g. `Bash(npm test)`) still resolve before the classifier in auto mode, unless the command carries per-command allowed domains; only broad rules (`Bash(*)`, wildcarded interpreters) are suspended. A narrow rule can still let a destructive argument through unseen. Setting `classifyAllShell: true` suspends your Bash and PowerShell allow rules while auto mode is active and in plan mode while the classifier reviews commands (commands only an allow rule would have approved take longer). In a Code Mode session the classifier reviews the code that runs the commands, even with this setting on. Requires v2.1.193+.

## Inspect the defaults and your effective config

| Command | Purpose |
| --- | --- |
| `claude auto-mode defaults` | Print built-in `environment`/`allow`/`soft_deny`/`hard_deny` rules as JSON (`--label <prefix>` filters by label prefix, v2.1.208+) |
| `claude auto-mode config` | Print what the classifier actually uses, with your settings applied and defaults otherwise |
| `claude auto-mode critique` | AI feedback on your custom `allow`/`soft_deny`/`hard_deny` rules |
| `claude auto-mode reset` | Remove `autoMode` from `~/.claude/settings.json`, restoring defaults (`--yes` skips confirmation; v2.1.212+; doesn't touch managed/`--settings` sources) |

## Review denials

If Claude stops at a `Blocked by auto mode` prompt for an action you intended, allow it from that prompt so Claude can retry; **Always allow** for a shell command can also add a permission rule for that exact command. In the desktop app, you can also name the action and its specifics in your next message to let Claude retry it. In the terminal, you can also approve a blocked action from the **Recently blocked** tab in `/permissions`. Fix a denial by adding the destination to `autoMode.environment`, adding an `allow` rule, or stating the one-off intent and retrying. Programmatic reaction: the `PermissionDenied` hook.

## Options / Props

| Key | Type | Description |
| --- | --- | --- |
| `autoMode.environment` | array | Trusted repos/buckets/domains/services (prose); `"$defaults"` splices in built-ins |
| `autoMode.allow` | array | Exceptions to `soft_deny` (prose) |
| `autoMode.soft_deny` | array | Destructive actions user intent can clear (prose) |
| `autoMode.hard_deny` | array | Unconditional security boundaries (prose) |
| `autoMode.classifyAllShell` | boolean | Route every shell command through the classifier while auto mode is active |

## Notes

- `/auto-mode-setup` and the `/permissions` **Auto mode** tab were added after the previous revision of this page (see their version requirements above).
- Related variables (see env-vars.md): `CLAUDE_CODE_AUTO_MODE_MODEL` sets the model for the classifier requests (a full model ID such as `claude-sonnet-4-6`; requires v2.1.302+; changelog 2.1.323 adds support in managed settings for Claude Desktop sessions on third-party providers); `CLAUDE_CODE_AUTO_MODE_SERVER=0` makes Claude Code use its own classifier requests instead of asking the server to review auto mode actions (requires v2.1.271+).
- When the `--permission-mode auto` flag, a settings file, or the built-in default selects `auto` but auto mode isn't available to the session, Claude Code starts the session in Manual instead (source: https://code.claude.com/docs/en/permission-modes.md, retrieved 2026-11-14).
- Source: https://code.claude.com/docs/en/auto-mode-config.md and https://code.claude.com/docs/en/changelog.md (retrieved 2026-11-14)
- **Claude can read your deny rules**: in auto mode Claude can read `autoMode.hard_deny` / `soft_deny` (user and managed settings) and `permissions.deny` (user, project, and managed settings) so it can avoid blocked actions, and it can quote a rule in replies. Keep secrets out of rule text.
- Source: https://code.claude.com/docs/en/auto-mode-config.md (retrieved 2026-12-23; only the items above that changed were re-checked, so `last verified` is unchanged)
- Changelog 2.1.358: on Windows, auto mode checks an `rm` in Git Bash whose target isn't written out, such as `cd out && rm -rf *`, instead of asking or refusing. Source: https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md (retrieved 2026-12-26)
- Source: https://code.claude.com/docs/en/auto-mode-config.md (retrieved 2026-12-26; only the denial-review text was re-checked, so `last verified` is unchanged)

## Related

- [settings.md](./settings.md): the `autoMode` key's place among other settings, and settings-file precedence
- [errors.md](./errors.md): classifier failure messages (`Auto mode cannot determine the safety of an action`, `Auto mode classifier transcript exceeded context window`)
