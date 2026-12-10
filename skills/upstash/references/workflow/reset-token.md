# Reset Your QStash Token

Upstash Workflow uses your QStash token, so resetting the QStash token also resets the token your workflows use. You can switch to a new token without downtime: the console gives you a next token that already works, you update `QSTASH_TOKEN` in your applications, and then you rotate so the old token stops working.

## Signature / Usage

Snippet taken from https://upstash.com/docs/qstash/howto/reset-token (the Workflow page is a pointer to it): roll to the next token with the Developer API.

```bash
NEXT_TOKEN_HASH=$(printf '%s' "$NEXT_QSTASH_TOKEN" | shasum -a 256 | cut -d' ' -f1)

curl -X POST "https://api.upstash.com/v2/qstash/roll-token/$QSTASH_ID" \
  -u "$UPSTASH_EMAIL:$UPSTASH_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"next_token_hash\": \"$NEXT_TOKEN_HASH\"}"
```

## Notes

- Source: https://upstash.com/docs/workflow/howto/reset-token (fetched 2026-12-10 from upstash/docs `cf874bcd`; no version pin on the site). The page is new in 2026-12 and only points to the QStash guide
- Flow: open the QStash region in the console, Settings tab, Reset Token card; copy the next token into `QSTASH_TOKEN` of every application; then click **Rotate Tokens**. Rotate only after all applications use the new token. The full step-by-step guide and the Developer API endpoints (`POST /v2/qstash/next-token/{id}`, `roll-token`, and `rotate-token` for an immediate reset of a leaked token) are in the QStash category (`../qstash/security.md`, Source: https://upstash.com/docs/qstash/howto/reset-token, fetched 2026-12-10)
- This is the token of the QStash service Workflow runs on; it is not the Upstash Developer API key used in the snippet's `-u` credentials

## Related

- [tokens](./tokens.md)
- [security](./security.md)
