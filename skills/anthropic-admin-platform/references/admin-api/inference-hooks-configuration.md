<!-- source: https://platform.claude.com/docs/en/manage-claude/inference-hooks-configuration / last verified: 2026-12-10 -->

# Configure Inference hooks

Allow Inference hooks for your Claude Enterprise organization, connect your AI security server, and control enforcement, failure handling, and rollout.

## Signature / Usage

```text
claude.ai > Organization settings > Data and privacy > Inference hooks
1. Allow for your organization
2. Configure endpoint (https:// URL, up to 16 custom headers)
3. Test connection
4. Save (reveals signing secret once)
5. Choose failure handling (Block / Allow / Shadow mode) + prompt verdict timeout (1-10000ms, default 5000ms)
6. (beta) Turn on Check files; set File verdict timeout (1-10000ms, default 10000ms) and Largest file size (1-30 MB, default 30)
7. Choose rollout percentage (0-100)
8. Turn on Enforce verdicts
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| Endpoint URL | string | `https://` URL only, receives verdict requests |
| Custom request headers | up to 16 | Static headers for authenticating the caller; values write-only after save |
| Block the request | failure mode | Fail closed while AI security server unreachable |
| Allow the request | failure mode | Fail open (default: `Allow the request`, 5000ms) |
| Shadow mode | failure mode | Runs hook against live traffic without blocking anything |
| Requests inspected (%) | rollout | 0-100, each request rolls once per conversation turn |
| Exclusions | roles | Custom roles only (not built-in); excluded members' prompts never sent to the AI security server |
| Custom blocked prompt message | string | Up to 500 characters appended after `deny_reason` (also for denied files) |
| Check prompts and tool calls | switch | Sends each prompt; on by default |
| Validate tool calls | switch | Also sends each tool call (one verdict per response); on by default; works only while Check prompts and tool calls is on |
| Check files (beta) | switch | Sends a file frame per covered upload; off by default |
| Send file content (beta) | switch | Adds the whole file (base64) to file frames; off by default; needs Check files; frames can reach 64 MiB |
| File verdict timeout (ms) | 1-10000 | Default 10000; covers sending the frame |
| Largest file size (MB) | 1-30 | Default 30; 1 MB = 1,048,576 bytes |
| Files over the limit | Block (default) / Allow with no check | Block does not apply in shadow mode or outside the rollout percentage |
| Limit by role / Inspect | switch | Everyone except excluded roles, or Only selected roles (custom roles only; not both at once) |

## Notes

- Requires `organization:manage` permission, which only the Owner and Primary owner roles hold (Admin does not)
- Turning on "Allow for your organization" always forces "Enforce verdicts" off
- Signing secret is generated and revealed once on first save; cannot be retrieved later, only rotated
- Circuit breaker trips on sustained webhook failures (prompt, tool call and file frames share one breaker; HTTP 413 counts) and stops enforcement. It can reset itself: from 3 minutes after the trip, about once a minute, a synthetic prompt is sent and a valid verdict resets it (only while settings are unchanged since the trip); otherwise an Owner turns Enforce verdicts back on. A server that handles only files must still answer prompts. Each trip is recorded as `inference_hooks_circuit_breaker_tripped` in the Activity Feed
- Rotating the signing secret is an immediate cutover; requests signed with the previous secret may still arrive briefly afterward
- Toggling "Enforce verdicts" (and the check switches) takes about a minute to propagate across Anthropic servers
- Shadow mode has no file-only variant: it also stops blocking prompts and tool calls. A few files can still be refused in shadow mode (for example if Anthropic cannot read the organization's settings)
- A server not updated for file frames normally answers `allow` to them, so it allows every file; add file rules before turning on Check files
- Sensitivity labels (Microsoft Purview MIP) come in `file.sensitivity_labels.type`: `found`, `unreadable`, `not_applicable`, `not_checked`; your rule must say what to do with `not_checked` and `unreadable`. A label is only text in the file and can be edited, so do not allow a file only because no label was found
- Test connection sends a synthetic prompt (no file frame) to the URL and headers in the form; custom header values are write-only and cleared when the URL changes
- Exclusions apply only to members set to Custom roles; built-in roles cannot be excluded
- Source: https://platform.claude.com/docs/en/manage-claude/inference-hooks-configuration (retrieved 2026-12-10)

## Related

- [inference-hooks](./inference-hooks.md)
- [inference-hooks-endpoint](./inference-hooks-endpoint.md)
- [inference-hooks-file-checks](./inference-hooks-file-checks.md)
