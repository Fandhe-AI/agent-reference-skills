<!-- source: https://platform.claude.com/docs/en/manage-claude/inference-hooks / last verified: 2026-12-10 -->

# Inference hooks

Send governed prompts and tool calls, and (beta) details of some uploaded files, to your organization's AI security server for an allow or deny verdict before Claude acts on them.

## Signature / Usage

```json
// Verdict shape
{"action": "allow"}
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `prompt` | hook event | Fires once per governed inference request, before inference begins (needs **Check prompts and tool calls**, on by default) |
| `tool_call` | hook event | Fires when Claude's response contains tool calls, before any runs; one verdict covers all calls (needs **Validate tool calls**) |
| `file` | hook event (beta) | Fires for an upload that a file check covers, before the file is stored (needs **Check files**); see inference-hooks-file-checks |
| allow | verdict | Inference proceeds normally |
| deny | verdict | Request rejected; user sees `deny_reason` plus a standing message |
| shadow mode | rollout tool | Observes verdicts on live traffic without blocking |
| rollout percentage | rollout tool | Inspects a chosen fraction of requests |
| exclusions | rollout tool | Exempts members of chosen roles entirely |

## Notes

- Beta, available to Claude Enterprise organizations only; configuring requires the `organization:manage` permission, which only the Owner and Primary owner roles hold (Admin does not)
- Prompt and tool call frames carry transcript text, tool calls/results, and text extracted from attachments; never raw file/image bytes, system prompts, or tool definitions. A file frame carries metadata and sensitivity labels, and the whole file only if an Owner turns on **Send file content**
- Default verdict timeout is 5 seconds; unreachable/erroring/timed-out servers fall back to the organization's failure handling setting (block or allow)
- Governs conversations across all Claude products in the organization (claude.ai, Cowork, Claude Code, Claude for Microsoft 365, Claude Tag, Claude in Chrome); not available on Amazon Bedrock or Google Cloud; not available to Platform organizations. Voice mode: prompts and most tool calls are sent, but do not rely on hooks alone, and a deny reason is not shown
- Features Anthropic runs with its own model calls (Claude Approvals, Claude Security scans, Code Review, smart reports) are not governed requests
- File checks cover only some claude.ai uploads, are in beta, and are unavailable to some organizations (for example HIPAA-ready plans)
- After a deny, later requests resend the denied content; the user must edit/remove it (claude.ai: edit the message; Claude Code: `/rewind` or `/clear`; Claude Tag: edit then `@Claude !restart`)
- Verdicts are allow/deny only; rewriting or redacting a prompt is not supported
- Source: https://platform.claude.com/docs/en/manage-claude/inference-hooks (retrieved 2026-12-10)
- Differs from the Compliance API by acting inline before inference (vs. after the fact)

## Related

- [inference-hooks-configuration](./inference-hooks-configuration.md)
- [inference-hooks-endpoint](./inference-hooks-endpoint.md)
- [inference-hooks-file-checks](./inference-hooks-file-checks.md)
