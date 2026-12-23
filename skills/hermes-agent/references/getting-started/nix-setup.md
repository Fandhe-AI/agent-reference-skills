# Nix & NixOS Setup

Install and deploy Hermes Agent with Nix: quick `nix run`, a Home Manager module, and a declarative NixOS module with optional container mode. Nix and NixOS are Tier 2 (best-effort) platforms.

## Signature / Usage

```bash
# Run the TUI without installing
nix run github:NousResearch/hermes-agent -- setup
nix run github:NousResearch/hermes-agent -- --tui

# Or install into your profile
nix profile install github:NousResearch/hermes-agent
hermes setup
hermes --tui

# Desktop app
nix run github:NousResearch/hermes-agent#desktop
```

Minimal NixOS module configuration:

```nix
# configuration.nix
{ config, ... }: {
  services.hermes-agent = {
    enable = true;
    settings.model.default = "anthropic/claude-sonnet-4";
    environmentFiles = [ config.sops.secrets."hermes-env".path ];
    addToSystemPackages = true;
  };
}
```

## Deployment Levels

| Level | Who it's for | What you get |
|-------|-------------|--------------|
| `nix run` / `nix profile install` | Any Nix user (macOS, Linux) | Pre-built binary with all deps, then the standard CLI workflow |
| Home Manager module | An agent for one person, on any distribution or macOS | Declarative configuration and a user service, without root |
| NixOS module (native) | NixOS server deployments | Declarative config, hardened systemd service, managed secrets |
| NixOS module (container) | Agents that need self-modification | Everything above, plus a persistent Ubuntu container where the agent can `apt`/`pip`/`npm install` |

## Options / Props

Core options of `services.hermes-agent` (NixOS module; the Home Manager module shares the same option set):

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `enable` | `bool` | `false` | Enable the hermes-agent service |
| `package` | `package` | `hermes-agent` | The hermes-agent package to use |
| `user` / `group` | `str` | `"hermes"` | System user / group |
| `createUser` | `bool` | `true` | Auto-create user/group |
| `stateDir` | `str` | `"/var/lib/hermes"` | State directory (`HERMES_HOME` parent) |
| `workingDirectory` | `str` | `"${stateDir}/workspace"` | Agent working directory |
| `addToSystemPackages` | `bool` | `false` | Add `hermes` CLI to system PATH and set `HERMES_HOME` system-wide |
| `settings` | `attrs` (deep-merged) | `{}` | Declarative config rendered as `config.yaml` |
| `configFile` | `null` or `path` | `null` | Existing `config.yaml`; overrides `settings` entirely |
| `environmentFiles` | `listOf str` | `[]` | Env files with secrets, merged into `$HERMES_HOME/.env` at activation |
| `environment` | `attrsOf str` | `{}` | Non-secret env vars (visible in Nix store) |
| `authFile` | `null` or `path` | `null` | OAuth credentials seed, copied on first deploy only |
| `authFileForceOverwrite` | `bool` | `false` | Always overwrite `auth.json` from `authFile` |
| `documents` | `attrsOf (either str path)` | `{}` | Workspace files relative to `workingDirectory` (requires explicit `workingDirectory`) |
| `hermesHomeFiles` | `attrsOf (either str path)` | `{}` | Files installed into `HERMES_HOME` (`SOUL.md`, `memories/`) |
| `mcpServers` | `attrsOf submodule` | `{}` | MCP server definitions, merged into `settings.mcp_servers` |
| `extraArgs` | `listOf str` | `[]` | Extra args for `hermes gateway` |
| `extraPackages` | `listOf package` | `[]` | Extra packages available to the agent |
| `extraPlugins` | `listOf package` | `[]` | Directory plugin packages symlinked into `$HERMES_HOME/plugins/` (each needs `plugin.yaml`) |
| `extraPythonPackages` | `listOf package` | `[]` | Python packages added to the sealed venv for entry-point plugin discovery. Use the selected package’s `python.pkgs` |
| `extraDependencyGroups` | `listOf str` | `[]` | pyproject.toml optional extras added to the groups `package` already ships (e.g. `["mistral"]`) |
| `restart` / `restartSec` | `str` / `int` | `"always"` / `5` | systemd `Restart=` / `RestartSec=` (not used on macOS) |
| `backend.mode` | `enum ["none" "serve" "dashboard"]` | `"none"` | Legacy: runs a separate standalone process alongside the gateway. New deployments should enable the gateway Webapp on port `9120` instead (see "Moving the backend to the gateway"). `serve` gives `/api/ws` and `/api/pty`; `dashboard` also serves the browser panel. Not usable with `container.enable` |
| `backend.host` / `backend.port` | `str` / `port` | `"127.0.0.1"` / `9119` | Bind address (non-loopback starts the authentication gate) / port |
| `backend.extraArgs` | `listOf str` | `[]` | More arguments for the backend command |
| `container.enable` | `bool` | `false` | Enable OCI container mode (NixOS only) |
| `container.backend` | `enum ["docker" "podman"]` | `"docker"` | Container runtime |
| `container.image` | `str` | `"ubuntu:24.04"` | Base image |
| `container.extraVolumes` | `listOf str` | `[]` | Extra mounts (`host:container:mode`) |
| `container.extraOptions` | `listOf str` | `[]` | Extra args passed to `docker create` |
| `container.hostUsers` | `listOf str` | `[]` | Users who get a `~/.hermes` symlink and are added to the `hermes` group |

`mcpServers.<name>` sub-options: `command`, `args`, `env` (stdio); `url`, `headers`, `auth` (`"oauth"`) (HTTP); `enabled` (default `true`), `timeout` (default 120 s), `connect_timeout` (default 60 s), `tools` (`include`/`exclude`), `sampling`.

Home Manager only:

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `services.hermes-agent.hermesHome` | `str` | `"${config.home.homeDirectory}/.hermes"` | `HERMES_HOME` directly |
| `services.hermes-agent.gateway.enable` | `bool` | `false` | Run the messaging gateway |
| `programs.hermes-agent.enable` | `bool` | `false` | Add `hermes` CLI to `home.packages`, export `HERMES_HOME` for shells |
| `programs.hermes-agent.desktop.enable` | `bool` | `false` | Add the Hermes Desktop application |

## Optional Dependency Groups

Groups the `default` package already ships (naming one in `extraDependencyGroups` changes nothing; the table lists common groups, `pyproject.toml` is authoritative):

| Group | What it enables |
|-------|-----------------|
| `messaging` | Discord, Telegram, Slack |
| `matrix` | Matrix/Element (Linux only) |
| `feishu` | Feishu/Lark |
| `voice` | Local speech-to-text (faster-whisper) |
| `edge-tts` / `tts-premium` | Edge TTS / ElevenLabs TTS |
| `anthropic` / `bedrock` / `azure-identity` | Native Anthropic SDK / AWS Bedrock / Azure Entra ID |
| `modal` / `daytona` | Terminal backends |
| `exa` / `firecrawl` / `fal` | Web search / web search / image generation |

## Notes

- Tier 2 platform: the flake and NixOS module are best-effort and commits to `main` may break them. For a supported setup use Docker or an FHS environment (see platform-support.md).
- The default package adds about 700 MB to the closure; `#messaging` adds about 33 MB. Missing messaging deps show up as `No adapter available for discord` (fix: `#messaging` package or `extraDependencyGroups = [ "messaging" ]`).
- Never put API keys in `settings` or `environment`; values in Nix expressions land in the world-readable `/nix/store`. Use `environmentFiles` with sops-nix or agenix.
- Managed mode: under the NixOS module, `hermes setup`, `hermes config edit`, `hermes config set`, `hermes gateway install` and `hermes gateway uninstall` are blocked (detected via the `HERMES_MANAGED` env var and the `.managed` marker file).
- With `container.enable = true` and `addToSystemPackages = true`, every host `hermes` command is routed into the container. `HERMES_DEV=1` bypasses routing (set it in the shell that runs `hermes`; a `HERMES_DEV` line in `$HERMES_HOME/.env` is ignored for routing). The host CLI only routes through `docker` or `podman`, found on its startup `PATH`; a `.container-mode` file naming anything else stops the command with an error. Podman needs passwordless sudo for the podman binary.
- Routing file (v1.0.2): the module also writes a root-owned copy at `/etc/hermes/container-mode` (regular `root:root` `0644`, outside anything the container mounts) whose `hermes_home=` line names the service's Hermes home (`<stateDir>/.hermes`); the copy in `$HERMES_HOME/.container-mode` sits in the container-writable state directory. For a command whose Hermes home is that home, a profile under its `profiles/`, or a link to it (such as the `container.hostUsers` `~/.hermes`), the host CLI reads only the `/etc` copy: a missing or edited home copy, or `HOME` / `HERMES_DATA_DIR_SUFFIX` lines in that home's `.env`, do not change where commands go. On this route an explicit selection is forwarded as `--profile <id>`, and a named profile selected through `HERMES_HOME` or the active profile setting is passed as `-e HERMES_HOME=/data/.hermes/profiles/<id>` (IDs validated against `PROFILE_ID_RE`; no host path is forwarded). Any other Hermes home is routed by its own `.container-mode`. If the `/etc` copy is a link, not owned by root, writable by anyone but root, or lacks an absolute `hermes_home=`, the CLI stops with an error and does not fall back. Don't bind-mount `/etc/hermes` into the container through `container.extraVolumes`.
- The container is recreated only when its identity hash changes (schema version, image, `extraVolumes`, `extraOptions`, entrypoint script); the writable layer (`apt`/`pip`/`npm` installs) is then lost, while `/data` and `/home/hermes` persist.
- On NixOS, set `stateDir` and `workingDirectory` to absolute paths without `.` or `..` segments (repeated and trailing slashes are allowed).
- `documents` requires an explicit `workingDirectory`; `SOUL.md` and `memories/` only work through `hermesHomeFiles`.
- Home Manager: container mode and the NixOS-style `addToSystemPackages` do not apply. Enable linger yourself (`users.users.<name>.linger = true` on NixOS; elsewhere `loginctl enable-linger <name>`, with `sudo` if non-root is denied) or the user service stops at logout. Non-Nix installs using `hermes gateway install` try the non-root command automatically first.
- Nix-declared `settings` keys win over `config.yaml` on disk, but user-added keys Nix does not touch are preserved. `nix build .#configKeys && cat result` lists every leaf config key.
- Upgrading a shared NixOS configuration: the service account now merges `settings` on activation and needs read access to `config.yaml`; if the file is readable only by a member of the service group other than the service user, the next rebuild can fail. Before switching, stop writers and confirm that `$HERMES_HOME/config.yaml` is a regular file, not a link, and belongs to the intended service group. If it is owner-only and you use `addToSystemPackages = true`, have the file owner run `chmod g+rw "$HERMES_HOME/config.yaml"` on that file only.
- NixOS upgrades with nested paths: older versions may have created directories such as `notes/` for `documents."notes/oncall.md"` as root. If the service user cannot write to a parent directory, activation can fail and leave the old file in place. Before switching, check nested paths under both `workingDirectory` and `HERMES_HOME`; stop writers, back up the affected directories, then as the configured service user move each affected real directory aside, recreate it and copy its contents back without preserving root ownership. Rebuild and verify the documents before removing the backups.
- Update with `nix flake update hermes-agent` then `sudo nixos-rebuild switch` (NixOS) or `home-manager switch` (Home Manager). In container mode only the `current-package` symlink changes.
- Dev shell: `nix develop` provides an editable Python venv with the `dev` group on the interpreter `pm/lock.json` pins; `HERMES_PYTHON` and `VIRTUAL_ENV` point at it (no `PYTHONPATH` needed) and the shell hook uses pnpm. `nix flake check` runs the flake checks.
- v1.0.3: MCP OAuth state persists across restarts and Nix rebuilds as long as the Hermes home directory is preserved (v1.0.2 said tokens are stored in `$HERMES_HOME/mcp-tokens/<server-name>.json`). It lives in the active profile's `$HERMES_HOME/mcp-tokens/` (`~/.hermes/mcp-tokens/` for the default profile): `<server>.json` holds tokens, `<server>.client.json` the client registration, `<server>.meta.json` the discovered authorization-server metadata. For a headless server, authorize with `hermes mcp add <name> --url <url> --auth oauth` followed by `hermes mcp login <name>` (in the container via `docker exec -it hermes-agent`, natively via `sudo -u hermes HERMES_HOME=... hermes mcp login <name>`); or complete authorization on a workstation, stop Hermes processes using that server, and `scp` the existing JSON state files (`<server>.json`, `.client`, `.meta`, `.client-binding`) into the server's `mcp-tokens/` directory (owner `hermes`, mode 0600).
- `services.hermes-agent.installPackage` was removed in favor of `programs.hermes-agent` (Home Manager).
- Source: https://hermesagent.com/docs/getting-started/nix-setup (pinned to v1.0.3, retrieved 2026-12-13; the dashboard migration preview command updated to v1.0.8, 2026-12-23; v1.0.3 -> v1.0.8 differences reviewed 2026-12-24)

### Changes in v0.23 (from v0.22.2)

- `extraDependencyGroups` / `extraPythonPackages` (and `pkgs.hermes-agent.override { extraDependencyGroups = [ ... ]; }`) only add to the groups the selected package ships. The `default` package already ships `messaging`, `voice`, `exa` and the other listed groups, so naming those changes nothing. For a smaller build use `package = inputs.hermes-agent.packages.${system}.minimal;` (or `#messaging`), or `.override { defaultDependencyGroups = [ ]; }` to drop the shipped groups. The official troubleshooting table still suggests `extraDependencyGroups = [ "messaging" ]` for `No adapter available for discord`; with the `default` package that has no effect, so prefer the `#messaging` / `minimal` package route.
- Dev shell: `hermes` stays your installed Hermes; `hermes-checkout` runs the checkout's code with the same arguments. Use a separate `HERMES_HOME` when a change touches stored state, because both read the same one by default.
- A Desktop running on the same host attaches to the gateway itself via `hermes gateway ensure`; `backend.mode` is legacy (see the options table).
- Webapp: the package ships the Webapp prebuilt. Enable it with `settings.webapp = { enabled = true; host = "127.0.0.1"; port = 9120; }` (with `gateway.enable = true`) and open it with `hermes webapp`. A non-loopback `host` or a `public_url` needs one of the Webapp sign-in providers (see the Webapp auth page). The wrapper points `HERMES_WEBAPP_DIST` at the bundle, so `hermes webapp --force-build` has nothing to rebuild. `nix build .#webapp` builds it alone.
- After a `pnpm-lock.yaml` change that adds, removes or re-resolves a package, run `nix run .#update-pnpm-lockfile` from the checkout to refresh `nix/pnpm-deps-hash` (otherwise every frontend build fails with a hash mismatch).

### Changes in v1.0

- `extraPythonPackages`: the package and its Python dependencies join the sealed venv, so Hermes imports them however it is started, and `hermes plugins enable` admits a plugin that needs them. `importlib.metadata` discovers the entry point at session start. A package that ships a distribution the venv already has fails the build: remove it from `extraPythonPackages`.
- The `dingtalk` group is no longer in the shipped-groups table (DingTalk is a Hermes Labs plugin in v1.0.0), and the `google-meet` extra no longer exists: drop it from `extraDependencyGroups`. Meet support is the `google-meet` catalog plugin (https://github.com/NousResearch/hermes-official-plugins/tree/main/google-meet), which brings its own Python dependencies (Playwright, `websockets`); on Nix add the plugin through `extraPlugins` and Playwright through `extraPythonPackages` (`websockets` already ships with Hermes), e.g. `extraPythonPackages = with config.services.hermes-agent.package.python.pkgs; [ playwright ];`. The official examples that used `google-meet` now use `mistral`.

### Moving the backend to the gateway

The `hermes-backend` unit (or launchd agent) that `backend.mode` runs is a second copy of Hermes beside the gateway: chats started in it run in its own process. The gateway's Webapp can serve the backend's address instead, so every chat runs in the gateway. `hermes gateway migrate --backends --apply` does not do this on Nix: the unit is generated by Nix and the configuration is declarative (`hermes config set` is blocked), so it exits 6 and changes nothing; an exit 3 means something blocks the move, and it prints no steps until you fix what it names. Make the change in your Nix configuration instead. Turn the backend off and give its address to the Webapp:

```nix
{
  services.hermes-agent = {
    enable = true;
    backend.mode = "none";      # was "serve" or "dashboard"; removes the hermes-backend unit
    settings.webapp = {
      enabled = true;
      host = "127.0.0.1";       # the old backend.host
      port = 9119;              # the old backend.port
      # public_url = "https://dashboard.example.com";  # only when the backend had one (below)
    };
  };
}
```

On Home Manager, keep `gateway.enable = true` (the NixOS module always runs the gateway). Then rebuild, and restart the gateway: a changed `config.yaml` alone does not restart it, and it reads `webapp` when it starts.

```bash
# NixOS
sudo nixos-rebuild switch
sudo systemctl restart hermes-agent

# Home Manager on Linux
home-manager switch
systemctl --user restart hermes-agent

# Home Manager on macOS
home-manager switch
launchctl kickstart -k gui/$(id -u)/org.nix-community.home.hermes-agent
```

Check it with `hermes webapp --status` (a gateway that has just restarted takes a few seconds to serve the address: if it prints "The gateway is not running", wait 5 seconds and run it again) and `hermes gateway migrate --backends` (no backend left), then open the old address in a browser (the public `https://` one when there is one) and sign in.

- **A public address.** A backend reached through a proxy or tunnel at its own `https://` hostname has that address in `HERMES_DASHBOARD_PUBLIC_URL` or `settings.dashboard.public_url`. The Webapp reads neither: it builds its sign-in callback on `webapp.public_url`. When `settings.webapp.public_url` is unset, set it to the address the backend actually used, the first of these that is an `http://` or `https://` URL (a blank or malformed value is skipped): `HERMES_DASHBOARD_PUBLIC_URL` (from `environment` or `environmentFiles`, which the module writes into the Hermes home's `.env`), then `settings.dashboard.public_url`. `settings.dashboard.trusted_proxies` already applies to the Webapp.

- **Sign-in.** Keep the sign-in the backend used, in `environmentFiles` (`HERMES_DASHBOARD_BASIC_AUTH_*`, `HERMES_DASHBOARD_OAUTH_CLIENT_ID`, `HERMES_DASHBOARD_OIDC_*`) or in `settings.dashboard`: the Webapp signs in with the same providers, and a non-loopback `host` needs one.
- **The address.** `settings.webapp.host` takes `127.0.0.1`, `::1`, `localhost`, `0.0.0.0`, `::` or one IP address of this machine, not a hostname. A backend bound to a name (such as a Tailscale MagicDNS name) moves to that name's IP address. `settings.webapp` has no counterpart to `backend.waitFor` or `backend.interfaceName`: the gateway service waits up to 20 seconds for the address to be assigned to an interface, then keeps running without the Webapp until it restarts.
- **Desktop.** With `backend.mode = "none"`, the `programs.hermes-agent.desktop` wrapper no longer points the app at the backend (`HERMES_DESKTOP_REMOTE_URL`), and `backend.sessionTokenFile` has no effect. The app attaches to the gateway on this machine instead.

See "What clients notice after the move" on the Web Dashboard page.

## Related

- [Installation](./installation.md)
- [Platform Support](./platform-support.md)
- [Updating & Uninstalling](./updating.md)
