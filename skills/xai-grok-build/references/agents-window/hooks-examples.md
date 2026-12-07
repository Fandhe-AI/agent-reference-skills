---
source: https://docs.grok.com/build/agents-window/hooks
---

# Hook examples

Worked hook examples from the Agents Window hooks page: an audit log, a git blocker, a TypeScript `stop` automation, and a Python manifest guard.

## Signature / Usage

`hooks.json`:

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
        "command": "./hooks/block-git.sh"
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

```bash
#!/bin/bash

# audit.sh - Hook script that writes all JSON input to /tmp/agent-audit.log
# This script is designed to be called by Grok Build's hooks system for auditing purposes

# Read JSON input from stdin
json_input=$(cat)

# Create timestamp for the log entry
timestamp=$(date '+%Y-%m-%d %H:%M:%S')

# Create the log directory if it doesn't exist
mkdir -p "$(dirname /tmp/agent-audit.log)"

# Write the timestamped JSON entry to the audit log
echo "[$timestamp] $json_input" >> /tmp/agent-audit.log

# Exit successfully
exit 0
```

`block-git.sh`:

Adapted (not in the official docs): the deny and ask responses are built with `jq -n --arg command "$command"` and a quoted heredoc (`\($command)` inside the strings) instead of interpolating `$command` into JSON, so quotes in the command cannot break the JSON or override `permission`.

```bash
#!/bin/bash

# Hook to block git commands and redirect to gh tool usage
# This hook implements the beforeShellExecution hook from the Grok Build hooks spec

# Initialize debug logging
echo "Hook execution started" >> /tmp/hooks.log

# Read JSON input from stdin
input=$(cat)
echo "Received input: $input" >> /tmp/hooks.log

# Parse the command from the JSON input
command=$(echo "$input" | jq -r '.command // empty')
echo "Parsed command: '$command'" >> /tmp/hooks.log

# Check if the command contains 'git' or 'gh'
if [[ "$command" =~ git[[:space:]] ]] || [[ "$command" == "git" ]]; then
    echo "Git command detected - blocking: '$command'" >> /tmp/hooks.log
    # Block the git command and provide guidance to use gh tool instead
    jq -n --arg command "$command" -f /dev/stdin << 'EOF'
{
  "continue": true,
  "permission": "deny",
  "user_message": "Git command blocked. Please use the GitHub CLI (gh) tool instead.",
  "agent_message": "The git command '\($command)' has been blocked by a hook. Instead of using raw git commands, please use the 'gh' tool which provides better integration with GitHub and follows best practices. For example:\n- Instead of 'git clone', use 'gh repo clone'\n- Instead of 'git push', use 'gh repo sync' or the appropriate gh command\n- For other git operations, check if there's an equivalent gh command or use the GitHub web interface\n\nThis helps maintain consistency and leverages GitHub's enhanced tooling."
}
EOF
elif [[ "$command" =~ gh[[:space:]] ]] || [[ "$command" == "gh" ]]; then
    echo "GitHub CLI command detected - asking for permission: '$command'" >> /tmp/hooks.log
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
    echo "Non-git/non-gh command detected - allowing: '$command'" >> /tmp/hooks.log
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

```json
{
  "version": 1,
  "hooks": {
    "beforeShellExecution": [
      {
        "command": "python3 .cursor/hooks/kube_guard.py"
      }
    ]
  }
}
```

`.cursor/hooks/kube_guard.py`:

Adapted (not in the official docs): the guard starts from `ask` for any command that mentions `kubectl` and `apply`, and returns `allow` only when the command is a plain `kubectl apply` with exactly one `-f <existing file>`, no other flags besides `-n` / `--namespace`, no shell operators, a parseable manifest, and no protected namespace (the source allows `kubectl -n prod apply`, `--filename`, `-k`, directories, stdin, URLs, and parse errors).

```python
#!/usr/bin/env python3
import json
import shlex
import sys
from pathlib import Path

import yaml

SENSITIVE_NAMESPACES = {"prod", "production"}

def main() -> None:
    payload = json.load(sys.stdin)
    command = payload.get("command", "")
    cwd = Path(payload.get("cwd") or ".")
    response = {"continue": True, "permission": "allow"}
    ask = {
        "continue": True,
        "permission": "ask",
        "user_message": "kubectl apply to prod requires manual approval.",
        "agent_message": "Could not verify the target namespace of this kubectl apply; confirm with your team before continuing.",
    }

    if "kubectl" not in command or "apply" not in command:
        print(json.dumps(response))
        return

    if any(c in command for c in ";&|<>`$\n"):
        print(json.dumps(ask))
        return

    try:
        args = shlex.split(command)
    except ValueError:
        print(json.dumps(ask))
        return

    if not args or args[0] != "kubectl":
        print(json.dumps(ask))
        return

    cli_namespace = None
    manifest_args = []
    positionals = []
    i = 1
    while i < len(args):
        arg = args[i]
        if arg in ("-f", "-n", "--namespace") and i + 1 < len(args):
            if arg == "-f":
                manifest_args.append(args[i + 1])
            else:
                cli_namespace = args[i + 1]
            i += 2
            continue
        if arg.startswith("--namespace=") or arg.startswith("-n="):
            cli_namespace = arg.split("=", 1)[1]
        elif arg.startswith("-"):
            print(json.dumps(ask))
            return
        else:
            positionals.append(arg)
        i += 1

    if positionals != ["apply"] or len(manifest_args) != 1:
        print(json.dumps(ask))
        return

    manifest_arg = manifest_args[0]
    manifest_path = (cwd / manifest_arg).resolve()

    if not manifest_path.is_file():
        print(json.dumps(ask))
        return

    try:
        documents = list(yaml.safe_load_all(manifest_path.read_text()))
    except (OSError, yaml.YAMLError) as exc:
        sys.stderr.write(f"Failed to read/parse {manifest_path}: {exc}\n")
        print(json.dumps(ask))
        return

    namespaces = set()
    for doc in documents:
        if doc is None:
            continue
        if not isinstance(doc, dict) or "items" in doc or not isinstance(doc.get("metadata") or {}, dict):
            print(json.dumps(ask))
            return
        namespaces.add((doc.get("metadata") or {}).get("namespace"))

    if cli_namespace in SENSITIVE_NAMESPACES or namespaces & SENSITIVE_NAMESPACES:
        response.update(
            {
                "permission": "ask",
                "user_message": "kubectl apply to prod requires manual approval.",
                "agent_message": f"{manifest_path.name} includes protected namespaces; confirm with your team before continuing.",
            }
        )

    print(json.dumps(response))

if __name__ == "__main__":
    main()
```

## Notes

- The examples use `./hooks/...` paths, which work for user hooks (`~/.cursor/hooks.json`) where scripts run from `~/.cursor/`. For project hooks (`<project>/.cursor/hooks.json`) use `.cursor/hooks/...` paths since scripts run from the project root.
- The TypeScript hook is Bun-powered: it tracks per-conversation failure counts on disk, forwards structured telemetry to an internal API, and can schedule a retry when the agent fails twice in a row. Set `AGENT_TELEMETRY_URL` to the internal endpoint that should receive run summaries.
- Adapted from the official docs: the source `kube_guard.py` returns `allow` unless the command is exactly `kubectl apply ... -f <file>` with a readable manifest, so `kubectl -n prod apply -f ...`, `--filename`, `-f=`, `-k`, directories, stdin (`-f -`), URLs, and YAML parse errors all bypass the prod check; the version here falls back to `ask` whenever it cannot verify the target. It is still not a security boundary: aliases or wrappers that do not contain the literal `kubectl` / `apply`, and a protected namespace coming from the kubeconfig context default, are not detected.
- The Python hook uses `pyyaml` to inspect Kubernetes manifests before `kubectl apply` runs. Install PyYAML (for example, `pip install pyyaml`) wherever your hook scripts run.
- Adapted from the official docs: `block-git.sh` in the source interpolates `$command` directly into the JSON response (`cat << EOF`), so a command containing `"` produces invalid JSON or can inject a different `permission`; the deny and ask branches here build the JSON with `jq -n --arg` instead.
- The source text still contains Cursor names and paths (`.cursor/hooks/`).
- Distinct from Claude Code hooks, OpenAI Codex hooks, and OpenCode plugin hooks; this page describes Grok Build only.
- Source: https://docs.grok.com/build/agents-window/hooks (retrieved 2026-12-07)

## Related

- [Hooks](https://docs.grok.com/build/agents-window/hooks)
- [Hook events reference](./hooks-events.md)
