---
source: https://geminicli.com/docs/cli/tutorials/automation
---

# Headless Mode: Prompt, Pipe and Script

Run Gemini CLI once with `-p`, pipe data into it, and call it from a shell loop.

## Signature / Usage

Single prompt:

```bash
gemini -p "Write a poem about TypeScript"
```

Pipe a file or a command into the prompt:

```bash
cat error.log | gemini -p "Explain why this failed"
```

```bash
git diff | gemini -p "Write a commit message for these changes"
```

Bulk documentation generator (`generate_docs.sh`):

```bash
#!/bin/bash

# Loop through all Python files
for file in *.py; do
  echo "Generating docs for $file..."

  # Ask Gemini CLI to generate the documentation and print it to stdout
  gemini -p "Generate a Markdown documentation summary for @$file. Print the
  result to standard output." > "${file%.py}.md"
done
```

```bash
chmod +x generate_docs.sh
./generate_docs.sh
```

## Notes

- Headless mode is triggered in a non-TTY environment or when a query is given with `-p` / `--prompt`. A positional prompt without the flag defaults to interactive mode unless input or output is piped or redirected.
- Exit codes: `0` success, `1` general error or API failure, `42` input error, `53` turn limit exceeded. Check them in CI scripts.
- Windows PowerShell variants (`Get-Content error.log | gemini -p ...`, `generate_docs.ps1`) exist in the official tutorial.
- Gemini CLI headless mode is a separate product from Claude Code, OpenAI Codex and OpenCode non-interactive modes.
- Source: https://geminicli.com/docs/cli/tutorials/automation (v0.72.1)
- Source: https://geminicli.com/docs/cli/headless (v0.72.1)

## Related

- [Headless mode](../references/features/headless-mode.md)
- [Automation tutorial](../references/tutorials/automation.md)
