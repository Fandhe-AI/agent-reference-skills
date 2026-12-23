---
source: https://opencode.ai/docs/console/api/management/
---

# Workspace Management Requests

Check what a key may do, read members, invite someone, and change tags safely with the Management API.

```bash
curl --fail-with-body "https://opencode.ai/console/api/v2/me" \
  --header "Authorization: Bearer oc_sk_..."
```

```bash
curl --fail-with-body "https://opencode.ai/console/api/v2/members?role=member&tag=design&limit=50" \
  --header "Authorization: Bearer oc_sk_..."
```

Invite a member (`members:write`; sending `tags` also needs `members:tags:write`):

```bash
curl --fail-with-body --request POST "https://opencode.ai/console/api/v2/invitations" \
  --header "Authorization: Bearer oc_sk_..." \
  --header "Content-Type: application/json" \
  --data '{"email":"grace@example.com","role":"member","tags":["design"]}'
```

Replace a member's tags only if nobody changed them since you read them (`members:tags:write`):

```bash
curl --fail-with-body --request PUT "https://opencode.ai/console/api/v2/members/user_01JC2X7Y8Z9A0B1C2D3E4F5G6H/tags" \
  --header "Authorization: Bearer oc_sk_..." \
  --header "Content-Type: application/json" \
  --data '{"tags":["design","platform","okta-design"],"expected_tags":["design","platform-team","okta-design"]}'
```

## Notes

- `oc_sk_...`, the IDs and the addresses are placeholders. These requests change a live workspace; read the target first.
- Writes need a **Custom** key with the matching rows under **Workspace management**; **Full access** leaves them out.
- `tags` replaces every manual tag. A stale `expected_tags` returns `409 tags_conflict` with `details.current_tags`; merge and retry.
- `next_cursor` is opaque; pass it back unchanged until it is `null`. Branch on `error.code`.
- An address with a pending invitation returns `409 invitation_exists`; resend or revoke that invitation instead.
