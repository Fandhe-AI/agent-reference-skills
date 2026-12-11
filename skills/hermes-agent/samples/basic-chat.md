# Basic Chat

Install Hermes Agent and start an interactive session with a configured LLM provider.

```bash
# Install: download the installer, review it, then run it
curl -fsSLo hermes-install.sh https://hermes-agent.nousresearch.com/install.sh
less hermes-install.sh
bash hermes-install.sh

# Select provider and model interactively
hermes model

# Start a chat session
hermes

# Resume the most recent session
hermes -c

# Resume a named session
hermes -r "my-project"
```

## Notes

- Adapted (not in the official docs): the official quickstart pipes the installer from `https://hermes-agent.nousresearch.com/install.sh` straight into `bash`; this sample downloads it first so it can be reviewed before running.
- Windows requires WSL2 before running the installer.
- Provider and model can be changed at any time with `/model` inside a session.
- v1.0.0: on a fresh install `hermes setup` asks one question, "How do you want to power Hermes?": Free (no account or key, the free `nous/welcome` model, once per OS user, only when you answer in a terminal and when available), Sign in to Nous Portal (OAuth, 300+ models plus the Tool Gateway tools), Use my own API key or a subscription (the `hermes model` picker), Full Setup, or Blank Slate. The first three skip the terminal backend, messaging and service screens; add them later with `hermes setup terminal`, `hermes setup gateway` and `hermes tools`. Qwen OAuth is discontinued (free tier ended 2026-04-15).
- Resume: `hermes --continue` / `hermes -c` for the most recent session; `--resume <session>` / `-r <session>` by ID or title (`latest` also works).
- Use `Alt+Enter` or `Ctrl+J` for multi-line input (e.g. pasting code blocks).
- `hermes doctor` runs diagnostics if the session fails to start.
- Source: https://hermes-agent.nousresearch.com/docs/getting-started/quickstart (pinned to v1.0.0, retrieved 2026-12-09)
