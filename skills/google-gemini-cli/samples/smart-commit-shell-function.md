---
source: https://geminicli.com/docs/cli/tutorials/automation
---

# Smart Commit Shell Function

Wrap `git commit` in a shell function that asks Gemini CLI to write the message from the staged diff.

## Signature / Usage

Add to `~/.zshrc` (or `.bashrc`):

```bash
function gcommit() {
  # Get the diff of staged changes
  diff=$(git diff --staged)

  if [ -z "$diff" ]; then
    echo "No staged changes to commit."
    return 1
  fi

  # Ask Gemini to write the message
  echo "Generating commit message..."
  msg=$(echo "$diff" | gemini -p "Write a concise Conventional Commit message for this diff. Output ONLY the message.")

  # Commit with the generated message
  git commit -m "$msg"
}
```

Reload the shell config:

```bash
source ~/.zshrc
```

## Notes

- The function commits without a review step; inspect the staged diff (and the generated message) before relying on it. Staged diffs are sent to the model, so do not use it on secrets.
- Windows PowerShell version (`function gcommit { ... }` in `$PROFILE`) is in the official tutorial.
- Source: https://geminicli.com/docs/cli/tutorials/automation (v0.72.1)

## Related

- [Automation tutorial](../references/tutorials/automation.md)
- [Headless mode](../references/features/headless-mode.md)
