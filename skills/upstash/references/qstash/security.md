# Security, Tokens and Signing Keys

QStash API requests are authorized with `QSTASH_TOKEN`; deliveries to your endpoint carry an `Upstash-Signature` JWT signed with your current signing key.

## Signature / Usage

```bash
curl https://qstash.upstash.io/v2/publish/... \
  -H "Authorization: Bearer <QSTASH_TOKEN>"
```

```bash
curl https://qstash.upstash.io/v2/publish/...?qstash_token=<QSTASH_TOKEN>
```

```typescript
import { Receiver } from "@upstash/qstash";

const receiver = new Receiver({
  currentSigningKey: "YOUR_CURRENT_SIGNING_KEY",
  nextSigningKey: "YOUR_NEXT_SIGNING_KEY",
});

// ... in your request handler, with a Fetch API `request`

const signature = request.headers.get("upstash-signature") ?? "";
const body = await request.text(); // the raw body, not parsed JSON

const isValid = await receiver.verify({
  body,
  signature,
  url: "YOUR-SITE-URL",
});
```

## Options / Props

JWT claims in `Upstash-Signature` (HS256, signed with the current signing key):

| Claim | Description |
| --- | --- |
| `iss` | Always `Upstash` |
| `sub` | URL of your endpoint the request is sent to |
| `exp` | Unix timestamp (seconds) after which to reject; lifetime 5 minutes by default |
| `iat` | Unix timestamp (seconds) when the JWT was created |
| `nbf` | Unix timestamp (seconds) before which to reject |
| `jti` | Unique token id |
| `body` | Base64url (RFC 4648 section 5) SHA-256 hash of the request body |

### Token management

| Action | Where | Effect |
| --- | --- | --- |
| Read-only token | Console, QStash tab, Quickstart section | Can read logs, messages, schedules and other resources; cannot publish, create or modify |
| Reset token | Console, QStash region, Settings tab, Reset Token card (**Reset...**); or Developer API `POST /v2/qstash/next-token/{id}` then `POST /v2/qstash/roll-token/{id}` | Zero-downtime rotation: every region has a current and a next token and both are accepted; move applications to the next token, then **Rotate Tokens** invalidates the old token (and old read-only token) |
| Roll signing keys | Console, "Roll keys" button; or Upstash MCP server tool `qstash_roll_signing_keys` | `currentKey = nextKey`, `nextKey = generateNewKey()` |

## Notes

- Manual verification: split the JWT, verify the signature, then check `iss` is `Upstash`, `sub` is the destination URL you published to (even if QStash followed a redirect), `exp` / `nbf`, and that the SHA-256 hash of the raw body equals `body`
- Always verify with both keys (current and next) so rotation causes no downtime; rolling twice without updating applications makes them reject all requests
- Use the raw body string: re-serializing parsed JSON can break verification
- A read-only token can still read sensitive logs and messages; combine with redact-fields.md to hide sensitive data
- Keep signing keys in a secure location; anyone holding them can forge requests to your API
- The MCP tool `qstash_roll_signing_keys` is annotated **destructive**: it rolls the region's signing keys, shared by QStash and Workflow. It returns no keys; `qstash_list_users` returns the new pair when called with `include_credentials`
- Reset token flow: the dialog shows the next token (check **Read-only token** for the next read-only token); the current token keeps working until you click **Rotate Tokens**, and the next token stays the same until you rotate. Rotate only after every application uses the new token, since requests with the old token are rejected afterwards. QStash and Upstash Workflow share the same token. With the Vercel Marketplace integration the next token is written to the project's `QSTASH_TOKEN` when the dialog opens, and Vercel does not redeploy on its own, so redeploy before you rotate. Developer API: `roll-token` takes `next_token_hash` (hex SHA-256 of the next token or next read-only token you deployed); a hash that does not match returns `409`. To invalidate a leaked token right away, `POST /v2/qstash/rotate-token/{id}` replaces the current token and read-only token at once and discards the next token; all requests with the old tokens are rejected immediately (Source: https://upstash.com/docs/qstash/howto/reset-token, re-fetched 2026-12-10 from upstash/docs `cf874bcd`)
- The `qstash_token` query parameter is for environments where setting the header is not possible; keep tokens safe and reset them if compromised
- Source: https://upstash.com/docs/qstash/features/security (fetched 2026-11-14; no version pin on the site)
- Source: https://upstash.com/docs/qstash/howto/signature (fetched 2026-11-14; no version pin on the site)
- Source: https://upstash.com/docs/qstash/howto/readonly-token (fetched 2026-11-14; no version pin on the site)
- Source: https://upstash.com/docs/qstash/howto/reset-token (fetched 2026-11-14; no version pin on the site)
- Source: https://upstash.com/docs/qstash/howto/roll-signing-keys (fetched 2026-11-14; no version pin on the site)
- Source: https://upstash.com/docs/qstash/api/authentication (fetched 2026-11-14; no version pin on the site)
- Source: https://upstash.com/docs/agent-resources/mcp (fetched 2026-12-24 from upstash/docs `1edb649b`)

## Related

- [receiver.md](./receiver.md)
- [redact-fields.md](./redact-fields.md)
- [overview.md](./overview.md)
