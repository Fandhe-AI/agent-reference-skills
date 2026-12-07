---
source: https://docs.grok.com/build/agents-window/bugbot
---

# Bugbot troubleshooting and FAQ

Steps for diagnosing Bugbot problems and answers to common questions.

## Signature / Usage

Enable verbose mode by commenting on the PR:

```text
cursor review verbose=true
bugbot run verbose=true
```

## Notes

### Troubleshooting

- If Bugbot isn't working: (1) enable verbose mode for detailed logs, which Bugbot rules loaded, and a request ID; (2) check permissions to verify Bugbot has repository access; (3) verify installation to confirm your repository provider integration is installed and enabled. Include the request ID from verbose mode when reporting issues.

### FAQ

- Does Bugbot read PR comments? Yes. It reads both top-level and inline pull request comments from connected providers and includes them as context, avoiding duplicate suggestions and building on prior reviewer feedback.
- How do I see which rules Bugbot used? Comment `bugbot run verbose=true` or `cursor review verbose=true` on the pull request. Bugbot posts a table of every rule included in that run and flags any that were truncated or omitted.
- Is Bugbot privacy-mode compliant? Yes, Bugbot follows the same privacy compliance as Grok Build and processes data identically to other Grok Build requests.
- Does Bugbot read credential files? Bugbot doesn't read the contents of files whose path looks like a credential file, such as `.env`, key files like `id_rsa` or `*.pem`, `credentials.json`, `*.tfvars`, and Terraform state. Templates such as `.env.example` are reviewed normally. Other files are reviewed as usual, including source code that hardcodes a key.
- What happens when I use all included Bugbot usage? Additional reviews bill from your prepaid credit, or from on-demand spend on a legacy Grok Build plan.
- Self-hosted source control: see the setup and networking guides on the GitHub Enterprise Server, GitLab Self-Hosted, and Bitbucket Data Center integration pages (setup sections).
- Source page also links to Bugbot help (/build/agents-window/help/ai-features/bugbot).
- Grok Build Bugbot is separate from Claude Code and OpenAI Codex review tooling.
- Source: https://docs.grok.com/build/agents-window/bugbot (retrieved 2026-12-07)

## Related

- [bugbot-rules.md](./bugbot-rules.md)
- [bugbot-overview.md](./bugbot-overview.md)
