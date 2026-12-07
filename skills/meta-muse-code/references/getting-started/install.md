---
source: https://dev.meta.ai/docs/muse-code#install
---

# Install

Install Muse Code with the one-line installer. It puts a native `muse` binary on your path.

## Signature / Usage

The official one-line installers are `curl -fsSL https://dev.meta.ai/install.sh | bash` (macOS and Linux) and `irm https://dev.meta.ai/install.ps1 | iex` (Windows).

**macOS and Linux**

Adapted (not in the official docs): the official piped one-liner is split into download, inspect, and run steps so the script can be reviewed before execution.

```bash
curl -fsSL -o install.sh https://dev.meta.ai/install.sh
less install.sh
bash install.sh
```

**Windows**

Adapted (not in the official docs): the official piped one-liner is split into download, inspect, and run steps so the script can be reviewed before execution.

```powershell
irm https://dev.meta.ai/install.ps1 -OutFile install.ps1
Get-Content install.ps1
.\install.ps1
```

Confirm it's on your path:

```bash
muse --version
```

## Notes

- Adapted from the official docs: the piped one-liners were replaced by a download, inspect, run sequence. The Windows variant (`irm ... -OutFile`) was not executed and is not in the official docs.
- Source: https://dev.meta.ai/docs/muse-code (retrieved 2026-12-07)

## Related

- [Muse Code Overview](./overview.md)
- [Authentication](./authentication.md)
