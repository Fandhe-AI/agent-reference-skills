---
source: https://docs.cloud.google.com/gemini/platform/govern/policies/configure-cel-policies
---

# CEL policies for semantic governance (Preview)

A CEL policy is a deterministic semantic governance policy: its rule is a Common Expression Language (CEL) expression instead of a natural language constraint. It checks the arguments of each call to one MCP tool and returns the same verdict for the same arguments and prompt. Use it for thresholds, allowlists, format checks, flags and cross-argument rules; use a natural language policy when the decision needs judgment about meaning, intent or context.

## Signature / Usage

### Create a CEL policy (REST)

The Google Cloud CLI doesn't support creating or updating CEL policies. Use the console or REST. Provision the policy engine and connect it to Agent Gateway first.

Adapted (not in the official docs): added `--fail-with-body`, so an HTTP error makes `curl` exit non-zero instead of looking like success. The access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; `-q` comes first so that curl does not read `.curlrc`, and the command runs in a subshell that starts with `set +x` and `set +a`, so shell tracing does not print the token, it is not exported to `curl`, and `TOKEN` does not stay in your shell.

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -X POST \
    "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/semanticGovernancePolicies?semanticGovernancePolicyId=POLICY_ID" \
    -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
    -H "Content-Type: application/json" \
    -d '{
      "displayName": "Refund cap",
      "agent": "projects/PROJECT_ID/locations/LOCATION/agents/AGENT_ID",
      "mcpTools": [
        {
          "mcpServer": "projects/PROJECT_ID/locations/LOCATION/mcpServers/MCP_SERVER_ID",
          "tools": ["issue_refund"]
        }
      ],
      "toolCallRule": {
        "expression": "toolCall.amount <= 500",
        "toolDefinition": {
          "name": "issue_refund",
          "description": "Refunds money for a cinema booking.",
          "inputSchema": {
            "type": "object",
            "properties": {
              "booking_id": {"type": "string"},
              "amount": {"type": "number"},
              "currency": {"type": "string", "enum": ["USD", "EUR", "GBP"]},
              "reason": {"type": "string"}
            },
            "required": ["booking_id", "amount", "currency"]
          }
        }
      },
      "agentResponseCustomization": {
        "denialMessage": "Refunds over 500 require manual approval."
      }
    }' )
```

The call returns a long-running operation. When it finishes, get the policy and check the output-only `parameters` and `normalizedExpression`:

```text
"toolCallRule": {
  "expression": "toolCall.amount <= 500",
  "normalizedExpression": "toolCall.amount <= 500.0",
  "parameters": [
    {"name": "amount", "type": "DOUBLE", "required": true}
  ],
  "toolDefinition": { ... }
}
```

### Expression patterns

Each line is a complete expression:

```text
// Numeric cap
toolCall.amount <= 500

// Enumerated allowlist
toolCall.currency in ["USD", "EUR", "GBP"]

// RE2 format check on a string argument
toolCall.booking_id.matches("^BK-[0-9]{8}$")

// Combined conditions
toolCall.amount <= 500 && toolCall.currency in ["USD", "EUR", "GBP"]

// Optional argument guarded with has()
!has(toolCall.reason) || size(toolCall.reason) <= 500

// Format check plus a literal check against the latest user turn
toolCall.booking_id.matches("^BK-[0-9]{8}$") && request.prompt.contains(toolCall.booking_id)
```

### Update the expression only

Adapted (not in the official docs): added `--fail-with-body`, so an HTTP error makes `curl` exit non-zero instead of looking like success. The access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; `-q` comes first so that curl does not read `.curlrc`, and the command runs in a subshell that starts with `set +x` and `set +a`, so shell tracing does not print the token, it is not exported to `curl`, and `TOKEN` does not stay in your shell.

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -X PATCH \
    "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/semanticGovernancePolicies/POLICY_ID?updateMask=toolCallRule.expression" \
    -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
    -H "Content-Type: application/json" \
    -d '{
      "toolCallRule": {
        "expression": "toolCall.amount <= 500 && toolCall.currency in [\"USD\", \"EUR\", \"GBP\"]"
      }
    }' )
```

## Options / Props

### Variables

| Variable | Description |
|---|---|
| `toolCall.<argument>` | A top-level argument of the tool call, named in `inputSchema.properties`. |
| `toolCall.<argument>.<field>` | A property of an object argument, one level deep only. |
| `request.prompt` | Plain text of the latest user turn. `""` if no user turn has plain text; never absent, so it needs no `has()` guard. |

### JSON Schema to CEL types

| In `inputSchema` | CEL type | Notes |
|---|---|---|
| `integer` | `INT` | Whole numbers only |
| `number`, or a choice of `integer` and `number` | `DOUBLE` | Whole numbers up to 2^53 work in comparisons; write decimals elsewhere |
| `string` with `"format": "date-time"` | `TIMESTAMP` | Compare with `timestamp(...)`; the call must send an RFC 3339 timestamp |
| Any other `string` | `STRING` | Convert with `timestamp()` (full RFC 3339 only), `duration()` or `int()` |
| `boolean` | `BOOL` | |
| `array` of T | `LIST` of T | No lists of objects |
| `object` with `properties` | `MESSAGE` | One nesting level; the object itself can't be compared |
| `enum` | Base type | Not enforced automatically; write `in [...]` |
| T or `null` | T (optional) | Guard with `has()` |

### Evaluation errors in the log (`celEvaluations[].errorClass`)

| errorClass | Meaning |
|---|---|
| `MISSING_ARGUMENT` | A required argument that the expression reads is missing or `null` |
| `ARGUMENT_MISMATCH` | An argument doesn't match its declared type |
| `MISSING_FIELD` | The expression read an optional argument that the call didn't supply, without a `has()` guard |
| `BUDGET_EXCEEDED` | The evaluation used up its loop-step or work budget |

## Notes

- Scope: one agent and one MCP tool. `mcpTools` lists one entry with one tool name. The engine matches calls by tool name, not by MCP server, so a tool of the same name on another server is governed too.
- `true` allows the call as far as this policy is concerned (user intent matching and other policies can still deny it); `false` denies it. An evaluation error blocks the call when the policy is enforced.
- `toolCallRule.toolDefinition` is the tool's single entry from the MCP server's `tools/list` result, with `name` and `inputSchema`. When the tool's arguments change, update it too (add `toolCallRule.toolDefinition` to `updateMask`).
- Schema drift: calls are checked against the stored `toolDefinition`, not the live server. If an optional argument is renamed or removed, it reads as absent, so a rule such as `!has(toolCall.reason) || ...` then allows every call; a missing required argument blocks the call.
- Reading an optional argument without a `has()` guard is rejected on save. CEL optional syntax (`toolCall.?reason`) is rejected. Argument names must be valid CEL identifiers, so `booking-id` can't be read.
- `enum`, `minimum` and `maximum` of the schema aren't enforced; write those limits in the expression. `request.prompt.contains(...)` is true for any short substring, so pair it with a format check.
- User intent matching is on by default, so an AI model still checks a turn that CEL policies allow. No model checks it only if user intent matching is `DISABLED`, no natural language policy applies (a dry-run one still sends the turn to a model, only to log its verdict), and an enforcing CEL policy covers every tool call. The model check also runs if the model calls a tool that the agent didn't declare in its request. Turning it off means calls the user didn't ask for are no longer caught.
- Limits: policy ID up to 63 characters, expression up to 5,000, tool definition up to 65,536 bytes serialized in the API (65,536 characters in the console), denial message up to 1,000. The size and evaluation limits "are provisional for the Preview and can change". A policy's type can't be changed after creation.
- Test with `dryRun: true` first. It evaluates every matching tool call and logs the verdicts without blocking. The results are in the `celEvaluations` list of the same log entry, with `dryRun: true`; there is no separate entry marked `sgpDryRunPolicyEvaluation=true`, so a filter on that field misses them. To find them, filter on `logName="projects/PROJECT_ID/logs/semantic-governance-policy"` and `jsonPayload.celEvaluations.dryRun=true`. When the whole engine is in dry run mode ([semantic-governance-overview.md](./semantic-governance-overview.md)), the log entries with CEL denials carry `sgpEnforcementMode: "DRY_RUN"`. The log records verdicts, not the expression or argument values, and keeps up to 20 CEL evaluations for each turn.
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` in a subshell without tracing or export and pass it as a header file (`-H @file`, curl 7.55.0 or later; `<(...)` needs bash or zsh). `-q` skips `.curlrc`. Adapted from the official docs: `--fail-with-body` (curl 7.76.0 or later) is added, so an HTTP error exits non-zero.
- Preview: subject to the "Pre-GA Offerings Terms".
- The source also covers the console steps, size and evaluation limits, and the other `errorClass` values.
- Source: https://docs.cloud.google.com/gemini/platform/govern/policies/configure-cel-policies (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [semantic-governance-overview.md](./semantic-governance-overview.md)
- [iam-overview-uap.md](./iam-overview-uap.md)
- [govern.md](./govern.md)
