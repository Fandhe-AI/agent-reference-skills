---
source: https://developers.cloudflare.com/workers/wrangler/install-and-update/
---

# Install and Update Wrangler

Wrangler is installed locally into each project so a team uses the same version and can roll back.

## Signature / Usage

```sh
npm i -D wrangler@latest
# yarn add -D wrangler@latest
# pnpm add -D wrangler@latest
# bun add -d wrangler@latest

npx wrangler --version
# or
npx wrangler -v
```

## Notes

- Requires Node.js and npm. Wrangler CLI supports the Current, Active, and Maintenance versions of Node.js. Workers always execute in `workerd`.
- Supported OSes: macOS 13.5+, Windows 11, and Linux distros that support glib 2.35 (follows workerd's policy).
- Updating uses the same install command (`wrangler@latest`).
- If Wrangler is not installed, `npx wrangler` uses the latest version.
- The docs suggest Vite+ (`vp env`) to manage Node.js versions.
- wrangler 4.173.0 and later require Node.js 22.19.0 or later. Source: https://github.com/cloudflare/workers-sdk/releases/tag/wrangler%404.173.0
- From 4.173.0 the Wrangler banner recommends `cf`, the Cloudflare CLI, in place of the major-upgrade warning; 4.173.1 shows it on each invocation in coding-agent sessions. Set `WRANGLER_HIDE_BANNER=true` to hide the banner. Sources: https://github.com/cloudflare/workers-sdk/releases/tag/wrangler%404.173.0 , https://github.com/cloudflare/workers-sdk/releases/tag/wrangler%404.173.1

### Certificate errors

If your network uses TLS inspection (for example, a corporate proxy or VPN), Wrangler does not trust the certificate the network presents and commands fail with `Wrangler detected that a corporate proxy or VPN might be enabled on your machine, resulting in API calls failing due to a certificate mismatch`, `fetch failed`, or (when a login has expired) `Your auth token has expired and could not be refreshed because the Cloudflare auth server could not be reached`. Other Node.js tools report `SELF_SIGNED_CERT_IN_CHAIN` or `UNABLE_TO_VERIFY_LEAF_SIGNATURE`.

Obtain your organization's CA certificate in PEM format (if your organization uses Cloudflare Gateway, download the Cloudflare root certificate) and set `NODE_EXTRA_CA_CERTS` to its path before you run Wrangler. Node.js reads the variable only at startup. It applies to every Wrangler command in that session, including `wrangler dev`, where it also lets `fetch()` requests from your Worker trust the certificate.

```sh
export NODE_EXTRA_CA_CERTS="/path/to/company-ca.pem"
```

```powershell
$env:NODE_EXTRA_CA_CERTS="C:\path\to\company-ca.pem"
```

```txt
set NODE_EXTRA_CA_CERTS=C:\path\to\company-ca.pem
```

To keep the setting for new sessions, add the line to your shell profile (`~/.zshrc`, `~/.bashrc`, or the PowerShell profile shown by `echo $PROFILE`); in Command Prompt, run `setx NODE_EXTRA_CA_CERTS C:\path\to\company-ca.pem` (`setx` does not change the current window). Verify with `npx wrangler whoami`. Do not set `NODE_TLS_REJECT_UNAUTHORIZED=0`: it disables certificate verification entirely.
- Source: https://developers.cloudflare.com/workers/wrangler/install-and-update/ (cloudflare-docs production `e254aca`, fetched 2026-12-10)

## Related

- [migration-v3-to-v4.md](./migration-v3-to-v4.md)
- [overview.md](./overview.md)
