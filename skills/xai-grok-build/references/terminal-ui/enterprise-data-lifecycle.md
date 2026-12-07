---
source: https://docs.grok.com/build/enterprise
---

# Enterprise: privacy and data lifecycle

How session data moves through Grok Build, and how Zero Data Retention (ZDR) applies.

## Signature / Usage

Snippet taken from https://docs.grok.com/build/modes-and-commands

```text
/privacy
```

## Notes

- A session moves data through six phases:
  1. User input: prompt and file content assembled locally.
  2. Transport: sent over TLS 1.2/1.3 to the inference proxy.
  3. Inference: the proxy forwards to the model. ZDR organizations route through a dedicated service identity that skips logging.
  4. Tool execution: happens locally in the user's sandboxed environment.
  5. Response: streams back over the same TLS connection.
  6. Session end: no prompts, code, or responses are persisted at the inference layer for ZDR organizations. Local session history is stored in `~/.grok/`.
- Zero data retention: ZDR is enforced at the team level. When enabled for a team or enterprise, zero data retention occurs when using Grok Build. Video tools under ZDR require user-supplied output storage—see the ZDR video storage page.
- `/privacy` shows or toggles privacy and data-retention status.
- Source: https://docs.grok.com/build/enterprise (retrieved 2026-12-07)

## Related

- [ZDR video output storage](https://docs.grok.com/build/settings/zdr-video-storage)
- [Enterprise network](./enterprise-network.md)
