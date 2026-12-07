---
source: https://geminicli.com/docs/get-started/gemini-3
---

# Gemini 3 Pro and Gemini 3 Flash on Gemini CLI

How to use Gemini 3 Pro and Gemini 3 Flash on Gemini CLI, including fallback, routing, and Gemini Code Assist enablement.

## Signature / Usage

Upgrade Gemini CLI to the latest version:

```bash
npm install -g @google/gemini-cli@latest
```

If your version is 0.21.1 or later: run `/model`, then select **Auto (Gemini 3)**.

Launch Gemini 3.1 Pro Preview directly with the `-m` flag (if you have access): `gemini -m gemini-3.1-pro-preview`

## Options / Props

Routing types:

| Type | Behavior |
| --- | --- |
| Auto routing | Determines whether a prompt involves a complex or simple operation. Simple prompts use Gemini 2.5 Flash. Complex prompts use Gemini 3 Pro if enabled, otherwise Gemini 2.5 Pro. Default. |
| Pro routing | Select **Pro** with `/model`. Prioritizes the most capable model available, including Gemini 3 Pro if enabled. |

## Notes

- Gemini 3.1 Pro Preview is rolling out. To determine whether you have access, use `/model` and select **Manual**; if you have access you will see `gemini-3.1-pro-preview`. With access, it is included in model routing when you select **Auto (Gemini 3)**.
- Usage limits: Gemini CLI tells you when you reach your Gemini 3 Pro daily usage limit and offers to switch to Gemini 2.5 Pro, upgrade for higher limits, or stop. When you reach the daily limit for Gemini 2.5 Pro, you are prompted to fall back to Gemini 2.5 Flash. Plans: https://geminicli.com/plans/
- Capacity errors: when Gemini 3 Pro is overloaded, you choose whether to keep trying Gemini 3 Pro or fall back to Gemini 2.5 Pro. **Keep trying** uses exponential backoff; if the retry does not happen immediately, wait a few minutes.
- Gemini Code Assist Standard or Enterprise: enabling Gemini 3 Pro needs two steps, administrative enablement and user enablement (see Configure Gemini Code Assist release channels: https://developers.google.com/gemini-code-assist/docs/configure-release-channels).
  - Administrator (Google Cloud Settings Admin permissions): go to the Google Cloud Project used with Gemini CLI, then **Admin for Gemini** > **Settings**; under **Release channels for Gemini Code Assist in local IDEs** select **Preview**; click **Save changes**.
  - User: wait two to three minutes after the administrator enabled **Preview**, open Gemini CLI, use `/settings`, set **Preview Features** to `true`, restart Gemini CLI.
- Support: search existing GitHub issues at https://github.com/google-gemini/gemini-cli/issues, create a new issue, or open a GitHub discussion.
- This page covers Gemini models inside Gemini CLI only; for the Gemini Developer API see the google-gemini-api skill.
- Source: https://geminicli.com/docs/get-started/gemini-3 (v0.72.1)

## Related

- [CLI cheatsheet](./cli-cheatsheet.md)
- [Authentication](./authentication.md)
