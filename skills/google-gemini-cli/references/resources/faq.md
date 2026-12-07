---
source: https://geminicli.com/docs/resources/faq
---

# Frequently asked questions (FAQ)

Answers to common questions and solutions to frequent problems encountered while using Gemini CLI (general issues, installation and updates, platform-specific issues, configuration, Google AI Pro/Ultra subscriptions).

## Signature / Usage

Set the Google Cloud project ID (macOS/Linux):

```bash
export GOOGLE_CLOUD_PROJECT="your-project-id"
```

Set it on Windows (PowerShell):

```powershell
$env:GOOGLE_CLOUD_PROJECT="your-project-id"
```

Check the installed version and update:

```text
gemini --version
gemini -v
npm list -g @google/gemini-cli
pnpm list -g @google/gemini-cli
yarn global list @google/gemini-cli
bun pm ls -g @google/gemini-cli
brew list --versions gemini-cli
/about
npm install -g @google/gemini-cli@latest
npm run build
```

## Notes

### General issues

- Third-party software: using third-party software, tools, or services to harvest or piggyback on Gemini CLI's OAuth authentication to access the backend services is a direct violation of the applicable terms and policies. Doing so bypasses the intended authentication and security structures, and such actions may be grounds for immediate suspension or termination of your account. To use a third-party coding agent with Gemini, the supported and secure method is to use a Vertex AI or Google AI Studio API key (the FAQ names Claude Code, OpenClaw, and OpenCode as examples).
- `API error: 429 - Resource exhausted`: you have exceeded your API request limit. Check your usage in Google AI Studio or your Google Cloud project dashboard; batch prompts or introduce delays between requests; request a quota increase from Google.
- `ERR_REQUIRE_ESM` when running `npm run start`: a mismatch between CommonJS and ES Modules. Ensure `package.json` has `"type": "module"` and `tsconfig.json` has `"module": "NodeNext"` or a compatible setting in `compilerOptions`. If the problem persists, delete `node_modules` and `package-lock.json`, then run `npm install` again.
- Cached token counts in stats output: cached token information is only displayed when cached tokens are being used. This is available for API key users (Gemini API key or Google Cloud Vertex AI) but not for OAuth users (Google Personal/Enterprise accounts), because the Gemini Code Assist API does not support cached content creation. Total token usage is still visible with `/stats`.

### Installation and updates

- Update: if installed globally via `npm`, use `npm install -g @google/gemini-cli@latest`. If compiled from source, pull the latest changes and rebuild with `npm run build`.

### Platform-specific issues

- Windows crash on `chmod +x`: commands like `chmod` are specific to Unix-like operating systems. Use Windows-equivalent commands (`icacls` instead of `chmod`) or a compatibility layer such as Git Bash or Windows Subsystem for Linux (WSL).

### Configuration

- To make `GOOGLE_CLOUD_PROJECT` permanent, add the line to your shell's startup file (for example, `~/.bashrc`, `~/.zshrc`).
- Storing API keys securely: use a `.env` file in your project's `.gemini` directory (`.gemini/.env`), which Gemini CLI automatically loads, or use your operating system's secret management tool (macOS Keychain, Windows Credential Manager, or a secret manager on Linux) and load the key at runtime.
- Settings files: `~/.gemini/settings.json` (home directory) and `./.gemini/settings.json` (project root).

### Google AI Pro/Ultra and subscription FAQs

- Manage the subscription in the subscription settings at https://one.google.com.
- Subscribers to Google AI Pro or Ultra automatically have higher limits to Gemini Code Assist and Gemini CLI, shared across Gemini CLI and agent mode in the IDE.
- The higher limits are for Gemini 2.5 across both Gemini 2.5 Pro and Flash, as shared quota across Gemini CLI and agent mode in Gemini Code Assist IDE extensions.
- Google does not use your data to improve Google's machine learning models if you purchase a paid plan. If you remain on the free Gemini Code Assist for individuals, you can also opt out of using your data to improve Google's machine learning models.
- Privacy and terms: https://developers.google.com/gemini-code-assist/resources/privacy-notices ; quotas: https://developers.google.com/gemini-code-assist/resources/quotas
- Further questions: search or start a discussion in the Gemini CLI Q&A discussions on GitHub (https://github.com/google-gemini/gemini-cli/discussions/categories/q-a).
- Gemini CLI (`gemini`) is a different product from Claude Code (anthropic-claude-code-* skills), OpenAI Codex (openai-codex skill), and OpenCode (opencode-usage skill).
- Account status: the repository README at v0.72.1 states that free individual access and Google AI Pro / Ultra (Google One) moved to Antigravity CLI (`agy`) on June 18, 2026, and that Gemini CLI is designed for Gemini Code Assist Standard / Enterprise licenses and Code Assist for GitHub on Google Cloud. The guidance for individual Google accounts on this page is reproduced from the v0.72.1 docs as written; for Antigravity CLI see the google-antigravity skill.
- Source: https://geminicli.com/docs/resources/faq (v0.72.1, retrieved 2026-12-07)
- Source: https://github.com/google-gemini/gemini-cli/blob/v0.72.1/README.md (v0.72.1)

## Related

- [Quotas and pricing](./quota-and-pricing.md)
- [License, Terms of Service, and Privacy Notices](./tos-privacy.md)
- [Troubleshooting guide](./troubleshooting.md)
- [Uninstalling the CLI](./uninstall.md)
