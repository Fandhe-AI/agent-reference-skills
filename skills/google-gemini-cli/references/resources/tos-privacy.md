---
source: https://geminicli.com/docs/resources/tos-privacy
---

# License, Terms of Service, and Privacy Notices

Gemini CLI software is licensed under the Apache 2.0 license; the Terms of Service and Privacy Notices of the Google service you authenticate with apply to your use.

## Signature / Usage

The page has no code. Snippet taken from https://geminicli.com/docs/reference/configuration#usage-statistics (the "Usage statistics" section this page links to for opting out; set `usageStatisticsEnabled` to `false` under `privacy` in `settings.json`):

```json
{
  "privacy": {
    "usageStatisticsEnabled": false
  }
}
```

Snippet taken from https://geminicli.com/docs/reference/commands (the `/privacy` command displays the Privacy Notice and lets you choose whether to consent to data collection for service improvement):

```text
/privacy
```

## Options / Props

| Authentication Method | Service(s) | Terms of Service | Privacy Notice |
| --- | --- | --- | --- |
| Google Account | Gemini Code Assist services | https://developers.google.com/gemini-code-assist/resources/privacy-notices | https://developers.google.com/gemini-code-assist/resources/privacy-notices |
| Gemini Developer API Key | Gemini API - Unpaid Services | https://ai.google.dev/gemini-api/terms#unpaid-services | https://policies.google.com/privacy |
| Gemini Developer API Key | Gemini API - Paid Services | https://ai.google.dev/gemini-api/terms#paid-services | https://policies.google.com/privacy |
| Vertex AI GenAI API Key | Vertex AI GenAI API | https://cloud.google.com/terms/service-terms/ | https://cloud.google.com/terms/cloud-privacy-notice |

## Notes

- License: Apache 2.0 (https://github.com/google-gemini/gemini-cli/blob/main/LICENSE).
- Directly accessing the services powering Gemini CLI (for example, the Gemini Code Assist service) using third-party software, tools, or services (for example, using OpenClaw with Gemini CLI OAuth) is a violation of applicable terms and policies. Such actions may be grounds for suspension or termination of your account.
- Gemini CLI Usage Statistics are handled in accordance with Google's Privacy Policy. You may opt out of sending usage statistics to Google (Usage Statistics Configuration: https://github.com/google-gemini/gemini-cli/blob/main/docs/reference/configuration.md#usage-statistics).
- Supported authentication methods: logging in with your Google account to Gemini Code Assist; an API key with Gemini Developer API; an API key with Vertex AI GenAI API.
- If you log in with your Google account and have no Gemini Code Assist account, you are directed to the sign up flow for Gemini Code Assist for individuals. If your account is managed by your organization, your administrator may not permit access to Gemini Code Assist for individuals.

### Google account to Gemini Code Assist

- Gemini Code Assist for individuals: Google Terms of Service (https://policies.google.com/terms) and the Gemini Code Assist for individuals Privacy Notice (https://developers.google.com/gemini-code-assist/resources/privacy-notice-gemini-code-assist-individuals).
- Gemini Code Assist with Google AI Pro or Ultra subscription: Google Terms of Service, Google One Additional Terms of Service (https://one.google.com/terms-of-service) and Google Privacy Policy. If the account is also associated with an active Gemini Code Assist Standard or Enterprise subscription, the terms and privacy policy of that edition apply to all your use of Gemini Code Assist.
- Gemini Code Assist Standard and Enterprise editions: Google Cloud Platform Terms of Service (https://cloud.google.com/terms) and Google Cloud Privacy Notice.

### Gemini API key (Gemini Developer API)

- Governed by the Gemini API Terms of Service (https://ai.google.dev/gemini-api/terms), which differ for unpaid and paid services; data use is described in the Google Privacy Policy.

### Vertex AI GenAI API

- Governed by the Google Cloud Platform Service Terms; data use is described in the Google Cloud Privacy Notice.
- Gemini CLI's terms are Google's and are separate from Claude Code, OpenAI Codex, and OpenCode (anthropic-claude-code-* / openai-codex / opencode-usage skills).
- Account status: the repository README at v0.72.1 states that free individual access and Google AI Pro / Ultra (Google One) moved to Antigravity CLI (`agy`) on June 18, 2026, and that Gemini CLI is designed for Gemini Code Assist Standard / Enterprise licenses and Code Assist for GitHub on Google Cloud. The guidance for individual Google accounts on this page is reproduced from the v0.72.1 docs as written; for Antigravity CLI see the google-antigravity skill.
- Source: https://geminicli.com/docs/resources/tos-privacy (v0.72.1, retrieved 2026-12-07)
- Source: https://github.com/google-gemini/gemini-cli/blob/v0.72.1/README.md (v0.72.1)
- Source: https://geminicli.com/docs/reference/configuration (v0.72.1, retrieved 2026-12-07)
- Source: https://geminicli.com/docs/reference/commands (v0.72.1, retrieved 2026-12-07)

## Related

- [Quotas and pricing](./quota-and-pricing.md)
- [FAQ](./faq.md)
