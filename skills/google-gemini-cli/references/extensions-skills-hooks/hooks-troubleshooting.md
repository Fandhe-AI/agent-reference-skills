---
source: https://geminicli.com/docs/hooks/best-practices#troubleshooting
---

# Hooks troubleshooting

Diagnose hooks that do not execute, time out, emit invalid JSON, or miss environment variables.

## Signature / Usage

Verify matcher pattern:

```bash
# Test regex pattern
echo "write_file|replace" | grep -E "write_.*|replace"

```

Check the disabled list in `settings.json`:

Adapted (not in the official docs): the source nests the disabled list under `hooks`; the example uses `hooksConfig.disabled`, the key defined in the configuration reference.

```json
{
  "hooksConfig": {
    "disabled": ["my-hook-name"]
  }
}
```

Ensure script is executable:

```bash
ls -la .gemini/hooks/my-hook.sh
chmod +x .gemini/hooks/my-hook.sh
```

Verify script path:

```bash
# Check path expansion
echo "$GEMINI_PROJECT_DIR/.gemini/hooks/my-hook.sh"

# Verify file exists
test -f "$GEMINI_PROJECT_DIR/.gemini/hooks/my-hook.sh" && echo "File exists"
```

Increase timeout:

```json
{
  "name": "slow-hook",
  "timeout": 120000
}
```

Validate JSON before outputting:

```bash
#!/usr/bin/env bash
output='{"decision": "allow"}'

# Validate JSON
if echo "$output" | jq empty 2>/dev/null; then
  echo "$output"
else
  echo "Invalid JSON generated" >&2
  exit 1
fi

```

Check if a variable is set:

```bash
#!/usr/bin/env bash
if [ -z "$GEMINI_PROJECT_DIR" ]; then
  echo "GEMINI_PROJECT_DIR not set" >&2
  exit 1
fi

```

Debug available variables:

Adapted (not in the official docs): the source writes the full `env` output (names and values, including API keys and tokens) to `.gemini/hook-env.log`; the example writes only the names of the exported variables (bash builtin `compgen -e`), never their values.

```bash
compgen -e | sort > .gemini/hook-env.log
```

## Notes

- Hook not executing: check the hook name in `/hooks panel` and that it is enabled; verify the matcher pattern; check the disabled list; ensure the script is executable (on Windows, ensure the execution policy allows running scripts, for example `Get-ExecutionPolicy`); verify the script path in `settings.json` resolves correctly.
- Hook timing out: the default is 60000ms (1 minute); increase it in `settings.json`; move heavy processing to background tasks or use caching.
- Environment variables not available: check the variable is set and debug the available variables.
- Gemini CLI hooks are a separate system from Claude Code hooks (anthropic-claude-code-extend), OpenAI Codex hooks (openai-codex), and OpenCode plugin hooks (opencode-usage).
- Adapted from the official docs: the source debugs environment variables with `env > .gemini/hook-env.log`, which stores every variable value (including `GEMINI_API_KEY` and other tokens) in plain text; the example lists variable names only. Delete `.gemini/hook-env.log` after debugging and do not commit it.
- In the validation examples above, `exit 1` is a non-blocking warning (the CLI continues); a hook that must block the action exits `2` with the reason on `stderr`, or exits `0` with `{"decision": "deny", "reason": "..."}`.
- Corrected from the official docs: the troubleshooting page's disabled-list example uses `hooks.disabled`, while the configuration reference (https://geminicli.com/docs/reference/configuration, v0.72.1) defines the list of disabled hooks as `hooksConfig.disabled` ("List of hook names (commands) that should be disabled") and uses `hooks` only for the per-event hook arrays (`hooks.BeforeTool` etc.); the example uses `hooksConfig.disabled`.
- Source: https://geminicli.com/docs/hooks/best-practices (v0.72.1, retrieved 2026-12-07)

## Related

- [hooks-debugging.md](./hooks-debugging.md)
- [hooks-security.md](./hooks-security.md)
