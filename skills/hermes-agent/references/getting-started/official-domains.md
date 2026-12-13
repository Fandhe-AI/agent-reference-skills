# Official Domains & Phishing Safety

How to verify that a site, installer, image or account is a genuine Hermes Agent / Nous Research resource, and how to handle impersonation attempts.

## Signature / Usage

Install from the official host only. Adapted (not in the official docs): the official one-liner pipes the script straight into the shell; split here into download, inspect, run.

```bash
# Linux / macOS / WSL2
curl -fsSLo install.sh https://hermesagent.com/install.sh
less install.sh
bash install.sh
```

Adapted (not in the official docs): the official Windows one-liner evaluates the downloaded script directly; split here into download, inspect, run.

```powershell
# Windows (native)
Invoke-WebRequest https://hermesagent.com/install.ps1 -OutFile install.ps1
Get-Content install.ps1
.\install.ps1
```

## Options / Props

Official sources (`hermesagent.com`, plus `nousresearch.com` and its subdomains):

| Address | What it is |
|---|---|
| `hermesagent.com` | The Hermes website: documentation, Desktop downloads, and the `install.sh` / `install.ps1` installers. The docs moved here from `hermes-agent.nousresearch.com` in December 2026 |
| `hermes-agent.nousresearch.com` | The previous address. Its website, documentation, and Desktop pages now redirect to `hermesagent.com`, and it still serves the `install.sh` / `install.ps1` installers |
| `hermes-assets.nousresearch.com` | Release artifacts: Desktop packages and updates, the Termux APT repository, installer mirrors |
| `portal.nousresearch.com` | Nous Portal: account sign-in, subscriptions, billing |
| `inference-api.nousresearch.com` | Nous inference API used by the Nous provider (no web page) |
| `nousresearch.com` | Nous Research website |

Outside `nousresearch.com` (and `hermesagent.com`):

| Source | Official identifier |
|---|---|
| GitHub | `NousResearch` organization and its `hermes-agent` repository (source, releases, Nix flake); `raw.githubusercontent.com/NousResearch/hermes-agent/...` is the same repository |
| Docker Hub | `nousresearch/hermes-agent` (only the `nousresearch` namespace is official; tags containing `-pr<N>-` are pull-request previews, not releases) |
| X (Twitter) | `@NousResearch` |
| Discord | `discord.gg/NousResearch` |

## Notes

- Other supported install routes stay on official sources: Desktop packages from the Hermes website, Termux via the signed APT repository on `hermes-assets.nousresearch.com`, Nix from the GitHub repository, Docker from `nousresearch/hermes-agent`. Some guides fetch `install.ps1` from `raw.githubusercontent.com/NousResearch/hermes-agent/main/scripts/install.ps1`; it is the same script.
- Anything hosted elsewhere (installer, download, image, "portal") is untrusted. Read the whole host name: `hermes-agent.nousresearch.com.example.net` is not a Nous Research subdomain, and `hermesagent.com.example.net` is not ours either.
- Not official: any domain that is not `hermesagent.com`, `nousresearch.com` or a subdomain of `nousresearch.com` (even with "hermes" in the name; only the exact host `hermesagent.com` is official, variations such as an added hyphen or a different ending are not), cryptocurrency tokens (there is no Hermes Agent or Nous Research token), GitHub accounts that mass-mention users with URL-shortener links, and unsolicited emails offering credits or partnerships.
- If a suspicious message arrives: do not click shortened or off-domain links, do not enter credentials or connect wallets, report the account to the platform, and check the host name against the rule above. Impersonation is external abuse handled by platform reports, not code changes.
- Hermes Agent is MIT-licensed and free to self-host; nobody legitimate asks payment for the open-source agent itself.
- Adapted from the official docs: the official `install.sh` / `install.ps1` one-liners run the downloaded script directly; the snippets above split them into download, inspect, run.
- Source: https://hermesagent.com/docs/getting-started/official-domains (pinned to v1.0.3, retrieved 2026-12-13)

## Related

- [Installation](./installation.md)
- [Termux](./termux.md)
- [Nix Setup](./nix-setup.md)
