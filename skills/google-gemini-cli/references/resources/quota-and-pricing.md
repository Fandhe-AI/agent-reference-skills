---
source: https://geminicli.com/docs/resources/quota-and-pricing
---

# Quotas and pricing

Quotas and pricing applicable to Gemini CLI for each authentication method (Google account, Gemini API key, Vertex AI, Google Workspace), plus how to check usage.

## Signature / Usage

Check current token usage and applicable limits:

```text
/stats model
```

## Options / Props

Maximum requests per user per day:

| Authentication method | Tier / Subscription | Maximum requests per user per day |
| --- | --- | --- |
| Google account | Gemini Code Assist (Individual) | 1,000 requests |
| Google account | Google AI Pro | 1,500 requests |
| Google account | Google AI Ultra | 2,000 requests |
| Gemini API key | Free tier (Unpaid) | 250 requests |
| Gemini API key | Pay-as-you-go (Paid) | Varies |
| Vertex AI | Express mode (Free) | Varies |
| Vertex AI | Pay-as-you-go (Paid) | Varies |
| Google Workspace | Code Assist Standard | 1,500 requests |
| Google Workspace | Code Assist Enterprise | 2,000 requests |
| Google Workspace | Workspace AI Ultra | 2,000 requests |

## Notes

- Three categories: Free Usage (experimentation and light use); Paid Tier (fixed price; more generous daily quotas and predictable costs); Pay-As-You-Go (most flexible option for professional use, long-running tasks, or full control over usage).
- Requests are limited per user per minute and are subject to the availability of the service in times of high demand.
- For a high-level comparison of subscriptions, see the Plans page: https://geminicli.com/plans/

### Free usage

- Log in with Google (Gemini Code Assist for individuals): 1000 maximum model requests / user / day; model requests are made across the Gemini model family as determined by Gemini CLI.
- Log in with Gemini API Key (unpaid): 250 maximum model requests / user / day; Flash model only.
- Log in with Vertex AI (Express Mode): 90 days before you need to enable billing; quotas and models are specific to your account and their limits vary.

### Paid tier (fixed cost)

- Individuals (personal account): Google AI Pro and AI Ultra are recommended for individual developers; quotas and pricing are based on a fixed price subscription. Tiers not listed, including Google AI Plus, are not supported.
- Through your organization (Google Workspace account): Workspace AI Ultra Access, or a Gemini Code Assist subscription purchased through Google Cloud. Gemini Code Assist Standard edition: 1500 maximum model requests / user / day; Enterprise edition: 2000. Tiers not listed, including Workspace AI Standard/Plus and AI Expanded, are not supported.

### Pay as you go

- Vertex AI (regular mode): quota is governed by a dynamic shared quota system or pre-purchased provisioned throughput; cost is based on model and token usage.
- Gemini API key: quota and cost vary by pricing tier and model/token usage. When using an API key, you pay per token/call; this can be more expensive for many small calls with few tokens, but it is the only way to ensure your workflow isn't interrupted by reaching a limit on your quota.

### Gemini for workspace plans

- These plans currently apply only to Gemini web-based products (for example, the Gemini web app or the Flow video editor). They do not apply to the API usage which powers the Gemini CLI. Supporting these plans is under active consideration for future support.

### Check usage and limits

- `/stats model` provides a snapshot of the current session's token usage and information about the limits associated with your current quota. A summary of model usage is also presented on exit at the end of a session.

### Tips to avoid high costs

- Be selective with suggestions before accepting a computationally intensive task.
- Use precise prompts; you are paying per call.
- Monitor your usage with `/stats model`.
- Gemini CLI (`gemini`) quotas are separate from Claude Code, OpenAI Codex, and OpenCode plans (anthropic-claude-code-* / openai-codex / opencode-usage skills).
- Account status: the repository README at v0.72.1 states that free individual access and Google AI Pro / Ultra (Google One) moved to Antigravity CLI (`agy`) on June 18, 2026, and that Gemini CLI is designed for Gemini Code Assist Standard / Enterprise licenses and Code Assist for GitHub on Google Cloud. The guidance for individual Google accounts on this page is reproduced from the v0.72.1 docs as written; for Antigravity CLI see the google-antigravity skill.
- Source: https://geminicli.com/docs/resources/quota-and-pricing (v0.72.1, retrieved 2026-12-07)
- Source: https://github.com/google-gemini/gemini-cli/blob/v0.72.1/README.md (v0.72.1)

## Related

- [FAQ](./faq.md)
- [License, Terms of Service, and Privacy Notices](./tos-privacy.md)
