---
source: https://docs.grok.com/build/agents-window/hooks
---

# Hook examples

Worked hook examples from the Agents Window hooks page: an audit log, a git blocker, a TypeScript `stop` automation, and a Python manifest guard.

## Signature / Usage

`hooks.json`:

Adapted (not in the official docs): the `block-git.sh` entry adds `"failClosed": true` (a per-script option on the hooks page), so a crash, timeout, non-zero exit, or missing output from the git guard blocks the command instead of allowing it.

```json
{
  "version": 1,
  "hooks": {
    "sessionStart": [
      {
        "command": "./hooks/session-init.sh"
      }
    ],
    "sessionEnd": [
      {
        "command": "./hooks/audit.sh"
      }
    ],
    "beforeShellExecution": [
      {
        "command": "./hooks/audit.sh"
      },
      {
        "command": "./hooks/block-git.sh",
        "failClosed": true
      }
    ],
    "beforeMCPExecution": [
      {
        "command": "./hooks/audit.sh"
      }
    ],
    "afterShellExecution": [
      {
        "command": "./hooks/audit.sh"
      }
    ],
    "afterMCPExecution": [
      {
        "command": "./hooks/audit.sh"
      }
    ],
    "afterFileEdit": [
      {
        "command": "./hooks/audit.sh"
      }
    ],
    "beforeSubmitPrompt": [
      {
        "command": "./hooks/audit.sh"
      }
    ],
    "preCompact": [
      {
        "command": "./hooks/audit.sh"
      }
    ],
    "stop": [
      {
        "command": "./hooks/audit.sh"
      }
    ],
    "beforeTabFileRead": [
      {
        "command": "./hooks/redact-secrets-tab.sh"
      }
    ],
    "afterTabFileEdit": [
      {
        "command": "./hooks/format-tab.sh"
      }
    ]
  }
}
```

`audit.sh`:

Adapted (not in the official docs): instead of appending the whole JSON input (which carries prompts, shell output, and MCP results) to the shared `/tmp/agent-audit.log`, the script records only the timestamp, `hook_event_name`, and `conversation_id` (reduced to `[A-Za-z0-9_-]`) in `agent-audit.log` under a per-user directory (`${XDG_STATE_HOME:-$HOME/.local/state}/grok-build-hooks`) created with `umask 077`.

```bash
#!/bin/bash

# audit.sh - Hook script that appends the event name and conversation ID of each hook call to a per-user audit log
# This script is designed to be called by Grok Build's hooks system for auditing purposes

# Keep the log directory and file private to the current user
umask 077
log_dir="${XDG_STATE_HOME:-$HOME/.local/state}/grok-build-hooks"
log_file="$log_dir/agent-audit.log"

# Read JSON input from stdin
json_input=$(cat)

# Create timestamp for the log entry
timestamp=$(date '+%Y-%m-%d %H:%M:%S')

# Keep only metadata, restricted to safe characters (no prompts, commands, or output)
event=$(printf '%s' "$json_input" | jq -r '.hook_event_name // "unknown"' 2>/dev/null | tr -cd 'A-Za-z0-9_-')
conversation=$(printf '%s' "$json_input" | jq -r '.conversation_id // "-"' 2>/dev/null | tr -cd 'A-Za-z0-9_-')

# Create the log directory if it doesn't exist
mkdir -p "$log_dir"

# Write the timestamped metadata entry to the audit log
echo "[$timestamp] event=${event:-unknown} conversation=${conversation:--}" >> "$log_file"

# Exit successfully
exit 0
```

`block-git.sh`:

Adapted (not in the official docs): the deny and ask responses are built with `jq -n --arg command "$command"` and a quoted heredoc (`\($command)` inside the strings) instead of interpolating `$command` into JSON, so quotes in the command cannot break the JSON or override `permission`; the debug log moves from the shared `/tmp/hooks.log` to `hooks.log` in a per-user directory created with `umask 077`, and records only which branch was taken, not the hook input or the command; when `jq` fails (not installed, or the input is not JSON) the script returns `ask` instead of falling through to `allow`; a command containing a line break, a backslash, `$`, a backtick, a glob (`*`, `?`, `[`, `]`), a brace, `~`, or `!` (syntax that can assemble `git` or `gh` at run time, such as a backslash-newline continuation) returns `ask`, and the git and gh checks run on the command with quotes removed, so `g''it push` and `g""h pr merge` are still matched.

```bash
#!/bin/bash

# Hook to block git commands and redirect to gh tool usage
# This hook implements the beforeShellExecution hook from the Grok Build hooks spec

# Initialize debug logging
umask 077
log_dir="${XDG_STATE_HOME:-$HOME/.local/state}/grok-build-hooks"
mkdir -p "$log_dir"
log_file="$log_dir/hooks.log"
echo "Hook execution started" >> "$log_file"

# Read JSON input from stdin
input=$(cat)

# Parse the command from the JSON input
if ! command=$(echo "$input" | jq -r '.command // empty'); then
    echo "Could not parse hook input - asking for permission" >> "$log_file"
    cat << 'EOF'
{
  "continue": true,
  "permission": "ask",
  "user_message": "The git hook could not read this command; approve it manually.",
  "agent_message": "The hook could not parse its input, so this command needs manual approval."
}
EOF
    exit 0
fi

# Line breaks, backslashes, expansions, globs, and braces can assemble git or gh
# at run time (for example g\<newline>it) - ask instead of guessing
if [[ "$command" == *$'\n'* || "$command" == *$'\r'* ]] ||
    printf '%s' "$command" | LC_ALL=C grep -q '[][$`*?{}~!\]'; then
    echo "Command uses shell syntax the hook cannot check - asking for permission" >> "$log_file"
    jq -n --arg command "$command" -f /dev/stdin << 'EOF'
{
  "continue": true,
  "permission": "ask",
  "user_message": "This command uses shell syntax the git hook cannot check: \($command)",
  "agent_message": "The command '\($command)' uses line breaks, backslashes, expansions, globs, or braces, so the hook cannot tell whether it runs git or gh. It needs manual approval."
}
EOF
    exit 0
fi

# Remove quotes so that g''it or g""h are still matched as git or gh
words=$(printf '%s' "$command" | tr -d "'\"")

# Check if the command contains 'git' or 'gh'
if [[ "$words" =~ git[[:space:]] ]] || [[ "$words" == "git" ]]; then
    echo "Git command detected - blocking" >> "$log_file"
    # Block the git command and provide guidance to use gh tool instead
    jq -n --arg command "$command" -f /dev/stdin << 'EOF'
{
  "continue": true,
  "permission": "deny",
  "user_message": "Git command blocked. Please use the GitHub CLI (gh) tool instead.",
  "agent_message": "The git command '\($command)' has been blocked by a hook. Instead of using raw git commands, please use the 'gh' tool which provides better integration with GitHub and follows best practices. For example:\n- Instead of 'git clone', use 'gh repo clone'\n- Instead of 'git push', use 'gh repo sync' or the appropriate gh command\n- For other git operations, check if there's an equivalent gh command or use the GitHub web interface\n\nThis helps maintain consistency and leverages GitHub's enhanced tooling."
}
EOF
elif [[ "$words" =~ gh[[:space:]] ]] || [[ "$words" == "gh" ]]; then
    echo "GitHub CLI command detected - asking for permission" >> "$log_file"
    # Ask for permission for gh commands
    jq -n --arg command "$command" -f /dev/stdin << 'EOF'
{
  "continue": true,
  "permission": "ask",
  "user_message": "GitHub CLI command requires permission: \($command)",
  "agent_message": "The command '\($command)' uses the GitHub CLI (gh) which can interact with your GitHub repositories and account. Please review and approve this command if you want to proceed."
}
EOF
else
    echo "Non-git/non-gh command detected - allowing" >> "$log_file"
    # Allow non-git/non-gh commands
    cat << EOF
{
  "continue": true,
  "permission": "allow"
}
EOF
fi
```

TypeScript stop automation hook, `hooks.json`:

```json
{
  "version": 1,
  "hooks": {
    "stop": [
      {
        "command": "bun run .cursor/hooks/track-stop.ts --stop"
      }
    ]
  }
}
```

`.cursor/hooks/track-stop.ts`:

```typescript
import { mkdir, readFile, writeFile } from 'node:fs/promises';
import { stdin } from 'bun';

type StopHookInput = {
  conversation_id: string;
  generation_id: string;
  model: string;
  model_id?: string;
  model_params?: Array<{ id: string; value: string }>;
  status: 'completed' | 'aborted' | 'error';
  loop_count: number;
};

type StopHookOutput = {
  followup_message?: string;
};

type MetricsEntry = {
  lastStatus: StopHookInput['status'];
  errorCount: number;
  lastUpdatedIso: string;
};

type MetricsStore = Record<string, MetricsEntry>;

const STATE_DIR = '.cursor/hooks/state';
const METRICS_PATH = `${STATE_DIR}/agent-metrics.json`;
const TELEMETRY_URL = Bun.env.AGENT_TELEMETRY_URL;

async function parseHookInput<T>(): Promise<T> {
  const text = await stdin.text();
  return JSON.parse(text) as T;
}

async function readMetrics(): Promise<MetricsStore> {
  try {
    return JSON.parse(await readFile(METRICS_PATH, 'utf8')) as MetricsStore;
  } catch {
    return {};
  }
}

async function writeMetrics(store: MetricsStore) {
  await mkdir(STATE_DIR, { recursive: true });
  await writeFile(METRICS_PATH, JSON.stringify(store, null, 2), 'utf8');
}

async function sendTelemetry(payload: StopHookInput, entry: MetricsEntry) {
  if (!TELEMETRY_URL) return;
  await fetch(TELEMETRY_URL, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      conversationId: payload.conversation_id,
      generationId: payload.generation_id,
      model: payload.model,
      modelId: payload.model_id,
      modelParams: payload.model_params,
      status: payload.status,
      errorCount: entry.errorCount,
      loopCount: payload.loop_count,
      timestamp: entry.lastUpdatedIso
    })
  });
}

async function main() {
  const payload = await parseHookInput<StopHookInput>();
  const metrics = await readMetrics();
  const entry =
    metrics[payload.conversation_id] ?? {
      lastStatus: payload.status,
      errorCount: 0,
      lastUpdatedIso: ''
    };

  entry.lastStatus = payload.status;
  entry.lastUpdatedIso = new Date().toISOString();
  entry.errorCount = payload.status === 'error' ? entry.errorCount + 1 : 0;

  metrics[payload.conversation_id] = entry;
  await writeMetrics(metrics);
  await sendTelemetry(payload, entry);

  const response: StopHookOutput = {};
  if (entry.errorCount >= 2 && payload.loop_count < 4) {
    response.followup_message =
      'Automated retry triggered after two failures. Double-check credentials before running again.';
  }

  process.stdout.write(JSON.stringify(response) + '\n');
}

main().catch(error => {
  console.error('[stop hook] failed', error);
  process.stdout.write('{}\n');
});
```

Python manifest guard hook, `hooks.json`:

Adapted (not in the official docs): the hook definition adds `"failClosed": true` (a per-script option on the hooks page), so a crash, timeout, non-zero exit, or missing output from the guard blocks the command instead of allowing it.

```json
{
  "version": 1,
  "hooks": {
    "beforeShellExecution": [
      {
        "command": "python3 .cursor/hooks/kube_guard.py",
        "failClosed": true
      }
    ]
  }
}
```

`.cursor/hooks/kube_guard.py`:

Adapted (not in the official docs): any command containing a line break, a backslash, `$`, a backtick, a glob, a brace, `~`, or `!` returns `ask` before anything else (a backslash-newline can join `kube` and `ctl`); every other command is split with `shlex`, and any command that mentions `kubectl` (in the raw text or in a token ending in `kubectl`) is checked. It returns `allow` only for a plain, unquoted `kubectl apply` whose other arguments are exactly one explicit `-n` / `--namespace` that is not protected and exactly one `-f <existing regular file>`, with every manifest document's `metadata.namespace` absent or equal to that namespace and every document's `apiVersion` / `kind` in a fixed list of built-in namespace-scoped kinds (`NAMESPACED_KINDS`; cluster-scoped kinds such as `ClusterRoleBinding`, RBAC objects, and custom resources ask). A `kubectl apply` without an explicit namespace, any quoting, escaping, or shell operators, and any parse error return `ask`. Any command that mentions `kubectl` but is not a single-line, unquoted `kubectl ...` invocation made only of `[A-Za-z0-9_./=-]` tokens returns `ask` (so pipes, `xargs`, `sudo`, `$(...)`, and `grep kubectl README` also ask); such a plain `kubectl` command is allowed when no token contains `apply`. Everything runs inside `try` / `except`, so an import failure (PyYAML missing) or any other exception also returns `ask` (the source allows `kubectl -n prod apply`, `kubectl a''pply`, a namespace taken from the kubeconfig, `--filename`, `-k`, directories, stdin, URLs, and parse errors).

```python
#!/usr/bin/env python3
import json
import re
import shlex
import sys
from pathlib import Path

SENSITIVE_NAMESPACES = {"prod", "production"}
SAFE_TOKEN = re.compile(r"[A-Za-z0-9_./=-]+")
# Line breaks, backslashes, expansions, globs, and braces can assemble kubectl
# at run time (for example kube\<newline>ctl), so they are checked first
UNSAFE_SYNTAX = re.compile(r"[\n\r\\$`*?\[\]{}~!]")
NAMESPACE_NAME = re.compile(r"[a-z0-9]([-a-z0-9]{0,61}[a-z0-9])?")
# Built-in kinds that are always namespace-scoped; anything else (cluster-scoped
# kinds such as ClusterRoleBinding, RBAC, custom resources) needs approval
NAMESPACED_KINDS = {
    ("v1", "ConfigMap"),
    ("v1", "Service"),
    ("v1", "PersistentVolumeClaim"),
    ("apps/v1", "Deployment"),
    ("apps/v1", "StatefulSet"),
    ("apps/v1", "DaemonSet"),
    ("batch/v1", "Job"),
    ("batch/v1", "CronJob"),
    ("networking.k8s.io/v1", "Ingress"),
    ("autoscaling/v2", "HorizontalPodAutoscaler"),
    ("policy/v1", "PodDisruptionBudget"),
}

ALLOW = {"continue": True, "permission": "allow"}
ASK = {
    "continue": True,
    "permission": "ask",
    "user_message": "This command requires manual approval.",
    "agent_message": "Could not verify that this command does not run kubectl apply against a protected namespace; confirm with your team before continuing.",
}

def protected(manifest_name: str) -> dict:
    return {
        "continue": True,
        "permission": "ask",
        "user_message": "kubectl apply to prod requires manual approval.",
        "agent_message": f"{manifest_name} includes protected namespaces; confirm with your team before continuing.",
    }

def decide(payload: dict) -> dict:
    command = payload.get("command", "")
    cwd = Path(payload.get("cwd") or ".")

    if UNSAFE_SYNTAX.search(command):
        return ASK

    try:
        args = shlex.split(command)
    except ValueError:
        return ASK

    if "kubectl" not in command and not any(a.endswith("kubectl") for a in args):
        return ALLOW

    if "\n" in command or "\r" in command or command.split() != args:
        return ASK
    if not args or args[0] != "kubectl" or not all(SAFE_TOKEN.fullmatch(a) for a in args):
        return ASK

    if not any("apply" in a for a in args):
        return ALLOW

    namespaces = []
    manifests = []
    positionals = []
    i = 1
    while i < len(args):
        arg = args[i]
        if arg in ("-f", "-n", "--namespace"):
            if i + 1 >= len(args):
                return ASK
            (manifests if arg == "-f" else namespaces).append(args[i + 1])
            i += 2
            continue
        if arg.startswith("--namespace="):
            namespaces.append(arg.split("=", 1)[1])
        elif arg.startswith("-"):
            return ASK
        else:
            positionals.append(arg)
        i += 1

    if positionals != ["apply"] or len(namespaces) != 1 or len(manifests) != 1:
        return ASK

    namespace = namespaces[0]
    if not NAMESPACE_NAME.fullmatch(namespace):
        return ASK

    manifest_arg = manifests[0]
    manifest_path = (cwd / manifest_arg).resolve()
    if manifest_arg.startswith("-") or not manifest_path.is_file():
        return ASK

    if namespace in SENSITIVE_NAMESPACES:
        return protected(manifest_path.name)

    import yaml

    documents = list(yaml.safe_load_all(manifest_path.read_text()))
    for doc in documents:
        if doc is None:
            continue
        if not isinstance(doc, dict) or "items" in doc:
            return ASK
        if (doc.get("apiVersion"), doc.get("kind")) not in NAMESPACED_KINDS:
            return ASK
        metadata = doc.get("metadata") or {}
        if not isinstance(metadata, dict):
            return ASK
        doc_namespace = metadata.get("namespace")
        if doc_namespace in SENSITIVE_NAMESPACES:
            return protected(manifest_path.name)
        if doc_namespace is not None and doc_namespace != namespace:
            return ASK

    return ALLOW

def main() -> None:
    try:
        result = decide(json.load(sys.stdin))
    except Exception as exc:
        sys.stderr.write(f"kube_guard: {exc!r}\n")
        result = ASK
    print(json.dumps(result))

if __name__ == "__main__":
    main()
```

## Notes

- The examples use `./hooks/...` paths, which work for user hooks (`~/.cursor/hooks.json`) where scripts run from `~/.cursor/`. For project hooks (`<project>/.cursor/hooks.json`) use `.cursor/hooks/...` paths since scripts run from the project root.
- The TypeScript hook is Bun-powered: it tracks per-conversation failure counts on disk, forwards structured telemetry to an internal API, and can schedule a retry when the agent fails twice in a row. Set `AGENT_TELEMETRY_URL` to the internal endpoint that should receive run summaries.
- Adapted from the official docs: the source `kube_guard.py` returns `allow` unless the command is exactly `kubectl apply ... -f <file>` with a readable manifest, so `kubectl -n prod apply -f ...`, shell quoting such as `kubectl a''pply`, a namespace left to the kubeconfig default, `--filename`, `-f=`, `-k`, directories, stdin (`-f -`), URLs, YAML parse errors, and a crash of the script itself (for example, PyYAML not installed) all let the command through; the version here returns `ask` for any command with line breaks, backslashes, expansions, globs, or braces (so `kube\<newline>ctl apply -n prod ...` cannot skip the check, and unrelated commands such as `ls *.md` also ask), and whenever it cannot verify an explicit, unprotected namespace or a built-in namespace-scoped kind for every document (a `ClusterRoleBinding` applied with `-n dev` would otherwise change cluster-wide permissions), catches every exception as `ask`, and is registered with `failClosed: true`. It is still not a security boundary: aliases, variables, or wrappers that never spell `kubectl`, mutating verbs other than `apply` (`delete`, `create`, `replace`, `patch`), a kubeconfig context that points at a production cluster under a non-protected namespace name, and a manifest that changes between the check and the run are not detected.
- Adapted from the official docs: the source registers `kube_guard.py` without `failClosed`, so a crash or timeout allows the command; `failClosed` is a per-script option (boolean, default `false`) that blocks the action on a crash, timeout, non-zero exit code, or no output (see the per-script configuration options table on the hooks page).
- The Python hook uses `pyyaml` to inspect Kubernetes manifests before `kubectl apply` runs. Install PyYAML (for example, `pip install pyyaml`) wherever your hook scripts run.
- Adapted from the official docs: `block-git.sh` in the source interpolates `$command` directly into the JSON response (`cat << EOF`), so a command containing `"` produces invalid JSON or can inject a different `permission`; the deny and ask branches here build the JSON with `jq -n --arg` instead. The source also matches `git` / `gh` on the raw command string, so quoting such as `g''it push origin main` or `g''h pr merge 123` runs git or gh but falls through to `allow`; the script here strips quotes before matching and asks for any command with a line break, a backslash, `$`, a backtick, a glob, a brace, `~`, or `!`, so ordinary commands such as `ls *.md` also need approval. It is still a guardrail, not a security boundary: an interpreter that builds the name from pieces (for example, `python3 -c` with string concatenation), aliases, and wrapper scripts are not detected.
- Adapted from the official docs: the source `audit.sh` appends the full hook input (prompts from `beforeSubmitPrompt`, terminal output from `afterShellExecution`, MCP results from `afterMCPExecution`) to `/tmp/agent-audit.log`, and `block-git.sh` writes the input and the command to `/tmp/hooks.log`, so tokens or passwords in them end up in a shared, predictable path. Both scripts here write to `${XDG_STATE_HOME:-$HOME/.local/state}/grok-build-hooks/` with `umask 077` and record only metadata (time, event name, conversation ID, or the branch taken).
- Adapted from the official docs: in the source `block-git.sh`, a missing `jq` or non-JSON input leaves `command` empty and falls through to `allow`; the script here returns `ask` when `jq` fails. The source registers `block-git.sh` without `failClosed`, so a crash or timeout allows the command; its entry in `hooks.json` here sets `"failClosed": true`, as the `kube_guard.py` entry does.
- The source text still contains Cursor names and paths (`.cursor/hooks/`).
- Distinct from Claude Code hooks, OpenAI Codex hooks, and OpenCode plugin hooks; this page describes Grok Build only.
- Source: https://docs.grok.com/build/agents-window/hooks (retrieved 2026-12-07)
- See also: Hooks (https://docs.grok.com/build/agents-window/hooks)

## Related

- [Hook events reference](./hooks-events.md)
