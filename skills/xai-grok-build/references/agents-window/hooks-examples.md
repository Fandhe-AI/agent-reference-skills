---
source: https://docs.grok.com/build/agents-window/hooks
---

# Hook examples

Worked hook examples from the Agents Window hooks page: an audit log and a TypeScript `stop` automation. The page's git blocker (`block-git.sh`) and Python manifest guard (`kube_guard.py`) are omitted (see Notes).

## Signature / Usage

`hooks.json`:

Adapted (not in the official docs): the `./hooks/block-git.sh` entry under `beforeShellExecution` is removed together with the `block-git.sh` example (see Notes).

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

## Notes

- The examples use `./hooks/...` paths, which work for user hooks (`~/.cursor/hooks.json`) where scripts run from `~/.cursor/`. For project hooks (`<project>/.cursor/hooks.json`) use `.cursor/hooks/...` paths since scripts run from the project root.
- The TypeScript hook is Bun-powered: it tracks per-conversation failure counts on disk, forwards structured telemetry to an internal API, and can schedule a retry when the agent fails twice in a row. Set `AGENT_TELEMETRY_URL` to the internal endpoint that should receive run summaries.
- Adapted from the official docs: the source `audit.sh` appends the full hook input (prompts from `beforeSubmitPrompt`, terminal output from `afterShellExecution`, MCP results from `afterMCPExecution`) to `/tmp/agent-audit.log`, so tokens or passwords in them end up in a shared, predictable path. The script here writes to `${XDG_STATE_HOME:-$HOME/.local/state}/grok-build-hooks/` with `umask 077` and records only metadata (time, event name, and conversation ID).
- Omitted: the source's `block-git.sh` (deny `git`, ask for `gh`) and `kube_guard.py` (ask before `kubectl apply` to a protected namespace) `beforeShellExecution` examples, and the `hooks.json` that registers `kube_guard.py`. Both return `"permission": "allow"` for every command they do not recognize, so matching the command string decides whether a command runs without approval; shell syntax such as quotes, backslash-newline continuations, redirections (`git</dev/null push`), globs, and interpreters (`python3 -c` building the name from pieces) lets `git`, `gh`, or `kubectl` through, and a command-string check cannot be made safe. Use the permission settings or the sandbox to restrict commands, and see the source page for the original scripts: https://docs.grok.com/build/agents-window/hooks
- The source text still contains Cursor names and paths (`.cursor/hooks/`).
- Distinct from Claude Code hooks, OpenAI Codex hooks, and OpenCode plugin hooks; this page describes Grok Build only.
- Source: https://docs.grok.com/build/agents-window/hooks (retrieved 2026-12-07)
- See also: Hooks (https://docs.grok.com/build/agents-window/hooks)

## Related

- [Hook events reference](./hooks-events.md)
