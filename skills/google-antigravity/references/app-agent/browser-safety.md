---
source: https://antigravity.google/docs/browser
---

# Browser permissions and safety guardrails

Browser subagents combine your permission preset with dedicated site, upload, download, and page-isolation protections.

## Signature / Usage

To allow every port on `localhost`, enter the following without a port in **Browser Actuation Rules**:

```text
localhost
```

## Options / Props

| Rule type | Behavior |
| --- | --- |
| Site navigation approvals (`execute_url`) | Under the **Request Review** and **Auto** presets, navigating to an unapproved site pauses with **Allow executing actions on this URL?** so you can choose **Yes, allow this time**, **Yes, allow** _domain_ **in this conversation**, or **Yes, always allow** _domain_ (or edit the domain target before approving). Every cross-origin redirect hop is checked before the agent reads or interacts with the destination. |
| File download approvals (`download_url`) | Pre-configure **Download files** rules in **Browser Actuation Rules** (`v2.30.0+`). When the built-in browser subagent triggers a file download (`v2.31.0+`), the download pauses on **Allow the browser agent to download a file?**, showing the file name, origin, any redirect source, MIME type, and destination folder. You can allow downloads from that domain for the current run, for the conversation, or always (`data:` and `blob:` downloads require one-time approval, including under **Turbo**). |
| One-time file upload confirmation | A browser subagent cannot attach arbitrary files from disk. Only files staged for the task (up to 20 files, 50 MiB each, 100 MiB total) can be selected, and every upload pauses with **Allow uploading** _files_ **to** _origin_**?** (**Yes, allow this time**), even under the **Turbo** preset. |
| **Turbo** preset | Automatically approves general `execute_url` site navigation and standard HTTP(S) `download_url` downloads, except for sites on your Deny list or outside your administrator's allowed domains. File uploads, `data:`/`blob:` downloads, sign-in pages, payment surfaces, and blocked file types remain gated or blocked even in **Turbo**. |

## Notes

- Available on: Antigravity App built-in browser on eligible accounts (see the **Surface or mode** table in the browser-use page); Chrome-based `/browser` behavior is described in the browser-use page.
- Per-port `localhost` isolation: loopback addresses (`localhost`, `127.0.0.1`, `[::1]`) are isolated by port; approving `localhost:3000` doesn't grant access to `localhost:8080`.
- Sensitive Google subdomains: sensitive Google properties, such as `mail.google.com`, `docs.google.com`, `drive.google.com`, `calendar.google.com`, `chat.google.com`, and `console.cloud.google.com`, are never covered by a general `google.com` or `cloud.google.com` grant and always require their own explicit rule.
- Approved downloads save to your configured **Download Location**, appear with an **Agent** badge in the **Downloads** drawer (**Show in folder** only, so agent downloads cannot be launched with a click).
- Executable, installer, script, and active markup downloads, including `.exe`, `.dmg`, `.pkg`, `.msi`, `.bat`, `.cmd`, `.ps1`, `.sh`, `.dll`, `.so`, `.dylib`, `.html`, `.svg`, `.xml`, and `.wasm`, are automatically blocked for agent-controlled tabs.
- Always-on protections:
  - No credential, payment, or CAPTCHA entry: identity provider pages (`accounts.google.com`, `myaccount.google.com`, Microsoft, Apple, Okta, Auth0) and payment processors (such as Stripe, PayPal, Adyen, Braintree, and Google Pay) are blocked from agent actuation. Payment, sign-in, and unapproved cross-origin iframes are automatically masked out of screenshots and snapshots before reaching the model.
  - Isolated browser actions and scrubbed logs: in the built-in browser, the subagent acts through structured browser actions inside an isolated worker with no workspace/shell tools and no arbitrary in-page JavaScript evaluation, and network diagnostics strip cookies, `Authorization` headers, and OAuth/JWT tokens.
  - No fullscreen, pointer lock, or local-network hijacks: agent-controlled pages cannot enter fullscreen, lock your mouse pointer or keyboard (`v2.31.0+`), redirect external sites to `localhost` or private LAN IPs, or reach cloud metadata and link-local addresses.
- Source: https://antigravity.google/docs/browser (retrieved 2026-12-26); covers only the permissions and safety guardrails section

## Related

- [browser-use.md](./browser-use.md)
- [browser-built-in-manual.md](./browser-built-in-manual.md)
- Antigravity docs (plain text, other scopes): Agent permissions (https://antigravity.google/docs/permissions), Allowlist and denylist (https://antigravity.google/docs/ide/allowlist-denylist)
