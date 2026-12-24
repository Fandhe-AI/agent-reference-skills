# Guide: Self-Host Paperclip with a Public URL

Host Paperclip in a keep-alive box and sign in from any browser through a public URL that asks for a login.

## Signature / Usage

Create a keep-alive box and a public URL for port `3100`:

```typescript box.ts
import { Box } from "@upstash/box"

const box = await Box.create({ runtime: "node", keepAlive: true })

const { url } = await box.getPublicURL(3100)
// → https://<box-id>-3100.preview.box.upstash.com
```

```python box.py
from upstash_box import Box

box = Box.create(runtime="node", keep_alive=True)

url = box.get_public_url(3100).url
# -> https://<box-id>-3100.preview.box.upstash.com
```

Install, run first-time setup with login required, and register the init command:

```typescript box.ts
await box.exec.command(
  `mkdir paperclip && cd paperclip && npm install paperclipai
   PAPERCLIP_PUBLIC_URL=${url} nohup npx paperclipai onboard --yes --bind lan > paperclip.log 2>&1 &`,
)

await box.setInitCommand(
  `cd paperclip && PAPERCLIP_PUBLIC_URL=${url} nohup npx paperclipai run > paperclip.log 2>&1 &`,
)
```

```python box.py
box.exec.command(
    f"""mkdir paperclip && cd paperclip && npm install paperclipai
    PAPERCLIP_PUBLIC_URL={url} nohup npx paperclipai onboard --yes --bind lan > paperclip.log 2>&1 &"""
)

box.set_init_command(
    f"cd paperclip && PAPERCLIP_PUBLIC_URL={url} nohup npx paperclipai run > paperclip.log 2>&1 &"
)
```

Create a one-time invite for the first admin:

```typescript box.ts
const invite = await box.exec.command(
  `until curl -sf localhost:3100/api/health > /dev/null; do sleep 2; done
   cd paperclip && npx paperclipai auth bootstrap-ceo --base-url ${url}`,
)

console.log(invite.stdout)
// → Invite URL: https://<box-id>-3100.preview.box.upstash.com/invite/pcp_bootstrap_...
```

```python box.py
invite = box.exec.command(
    f"""until curl -sf localhost:3100/api/health > /dev/null; do sleep 2; done
    cd paperclip && npx paperclipai auth bootstrap-ceo --base-url {url}"""
)

print(invite.stdout)
# -> Invite URL: https://<box-id>-3100.preview.box.upstash.com/invite/pcp_bootstrap_...
```

## Options / Props

| Setting | Effect |
| --- | --- |
| `keepAlive: true` | The box stays on |
| `--bind lan` | Login required and listening on the public URL |
| `PAPERCLIP_PUBLIC_URL` | The box's public URL |
| Init command | Starts Paperclip again after a restart |

## Notes

- Keep-alive boxes require a paid plan; on the free plan `keepAlive: true` fails with a `403` error (Source: https://upstash.com/docs/box/overall/keep-alive, fetched 2026-12-24 from upstash/docs `1edb649b`)
- The public URL has no bearer or basic auth; access control is Paperclip's login, so keep `--bind lan` and treat the invite URL as a secret
- Other visitors see a sign-in page; new members join by invitation from Paperclip
- If Claude runs fail with "requires Claude Code 2.1.280 or newer", add `CLAUDE_CODE_EXECUTABLE=/opt/runner/bin/claude` as a plain environment variable under the agent's **Secrets & variables** and send a new message
- `invite.stdout` is the raw stdout of the command, as in the official guide; other pages of this skill read `result`, which holds stdout on success and stderr (or stdout) on failure (`Run` in the `@upstash/box` 0.8.3 type definitions, checked 2026-12-24)
- Source: https://upstash.com/docs/box/guides/paperclip-setup (fetched 2026-12-24 from upstash/docs `1edb649b`)

## Related

- [Keep Alive](./keep-alive.md)
- [Public URLs](./preview.md)
