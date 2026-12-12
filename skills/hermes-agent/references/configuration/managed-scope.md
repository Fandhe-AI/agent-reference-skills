# Managed Scope

Managed scope lets an administrator push a baseline of configuration and secrets that a standard (non-root) user cannot override, via a system-level directory (default `/etc/hermes` on Linux and macOS; native Windows has no default).

## Signature / Usage

Administrator setup:

```bash
sudo mkdir -p /etc/hermes

# Pin some config values for every user on this machine
sudo tee /etc/hermes/config.yaml >/dev/null <<'YAML'
model:
  provider: nous
security:
  redact_secrets: true
YAML

# Optionally pin a shared, non-sensitive env value
sudo tee /etc/hermes/.env >/dev/null <<'ENV'
OPENAI_API_BASE=https://inference.example.com/v1
ENV

sudo chmod 0755 /etc/hermes
sudo chmod 0644 /etc/hermes/config.yaml /etc/hermes/.env
```

Inspecting and relocating:

```bash
hermes config        # shows a header naming the managed source + the pinned keys
hermes doctor        # reports the resolved managed dir + pinned key counts
export HERMES_MANAGED_DIR=/opt/org/hermes-policy
```

## Options / Props

Layout (root-owned, directory `0755`, files `0644`):

| Path | Description |
|------|-------------|
| `/etc/hermes/config.yaml` | Managed config layer (wins over `~/.hermes/config.yaml`) |
| `/etc/hermes/.env` | Managed env layer (wins over `~/.hermes/.env` and shell) |
| `HERMES_MANAGED_DIR` | Env var relocating the managed directory (required on native Windows) |

Precedence (highest wins, for pinned keys only):

| Tier | config.yaml | .env |
|------|-------------|------|
| 1 | `<managed directory>/config.yaml` (managed) | `<managed directory>/.env` (managed) |
| 2 | `~/.hermes/config.yaml` (user) | `~/.hermes/.env` (user) |
| 3 | built-in defaults | pre-existing shell environment |

## Notes

- Enforcement is filesystem permissions only; either file is optional, and a missing directory means no managed scope.
- Merging is leaf-level: pinning `model.default` leaves other `model.*` keys (e.g. `model.fallback`) user-controlled.
- Managed values win over the shell environment for pinned keys, inverting the usual "env var overrides config.yaml" rule.
- `hermes config set` on a managed key is refused with an error naming the source (e.g. `Cannot set 'model.default': it is managed by your administrator (/etc/hermes/config.yaml) and cannot be changed.`). Same for env keys pinned by the managed `.env`.
- Distinct from a package-manager-locked install, which blocks all config mutation; the two can coexist.
- Native Windows (v1.0.2): Hermes does not probe a default directory, because `/etc/hermes` has no drive and would resolve to `\etc\hermes` on the current drive (for example `C:\etc\hermes`), a folder a standard account can ordinarily create. Set `HERMES_MANAGED_DIR` to an absolute path in the environment of the administrator-controlled launcher or service that starts Hermes, pointing at a folder where only administrators can create, change or replace the folder, its files and its parent folders; check its permissions instead of relying on inherited defaults (folders created under `C:\ProgramData` typically inherit an entry that lets standard users add files). A deployment that relied on `C:\etc\hermes` being read implicitly should move its files to such a folder, or restrict the existing folder's permissions first, then set the variable; an explicit `HERMES_MANAGED_DIR` is read as before. A machine-wide environment variable alone does not pin the value for interactive sessions, because a per-user variable of the same name takes precedence.
- A user who can set `HERMES_MANAGED_DIR` can defeat managed scope; fix it administratively (service unit / container image). Hermes ignores the variable (in any letter case) in every `.env`, secret source and top-level `config.yaml` key, and logs a warning when it skips one: set it in the launch environment (service unit `Environment=`, container image), not in `~/.hermes/.env`. On NixOS and Home Manager, `services.hermes-agent.environment` is written to `.env` and cannot carry it; use `systemd.services.hermes-agent.environment` (or the user-unit / launchd equivalents) instead.
- Changes take effect on next Hermes start. A malformed managed file is logged and ignored (never blocks startup); verify with `hermes doctor`.
- v1 limitations: the managed `.env` is world-readable (`0644`), so use it for non-sensitive values only; the agent's own subprocess shell can set a different env value; root or a user with write access makes it advisory.
- Out of scope for v1: hard boundary against the agent, native macOS/Windows locations, `managed.d/` drop-ins, signed files, MDM delivery, group-scoped secret permissions.
- When the managed `config.yaml` pins a non-empty `terminal.backend`, an agent `.env` or `.op.env` that exists but cannot be read (a sandbox launcher withholds them and passes the keys as environment) loads as absent with a warning; without that pin the read error still stops Hermes.
- Source: https://hermesagent.com/docs/user-guide/managed-scope (pinned to v1.0.2, retrieved 2026-12-12)

## Related

- [Configuration](./configuration.md)
