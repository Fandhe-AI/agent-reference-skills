# Docker Terminal

Run agent commands inside an isolated Docker container to prevent destructive operations from affecting the host.

```yaml
# ~/.hermes/config.yaml
terminal:
  backend: docker
  docker_image: "nousresearch/hermes-sandbox:desktop"   # default image
  docker_mount_cwd_to_workspace: false
  docker_forward_env:
    - "GITHUB_TOKEN"
  docker_volumes:
    - "/home/user/projects:/workspace/projects"
    - "/home/user/data:/data:ro"     # :ro = read-only mount
  container_cpu: 2
  container_memory: 4096            # MB
  container_disk: 51200             # MB (requires overlay2 on XFS+pquota)
  container_persistent: true        # true = one shared long-lived container; false = fresh container per session
```

```bash
# In ~/.hermes/.env
TERMINAL_ENV=docker
TERMINAL_DOCKER_IMAGE=nousresearch/hermes-sandbox:desktop
```

## Notes

- Security hardening is applied automatically: `--cap-drop ALL` with `DAC_OVERRIDE`, `CHOWN`, `FOWNER` re-added, plus `SETUID` / `SETGID` unless `docker_run_as_host_user` is in effect; `--security-opt no-new-privileges` unless `docker_snap_compat: true`; `--pids-limit 2048` when the pids cgroup controller is available. This follows `terminal_backends/docker.py` at v1.0.8; the official page lists only the first three capabilities and a limit of 256.
- Dangerous command approval checks are skipped inside containers — the container itself is the security boundary. On Docker Desktop and OrbStack a networked container can still reach services on the host's loopback address; set `terminal.docker_network: false` to cut it off.
- SSH, Modal, Singularity, and Daytona backends follow similar config patterns under `terminal:`.
- The default `docker_image` is `nousresearch/hermes-sandbox:desktop` (includes a display stack for Bot Screen / computer_use / browser). Any other image works for shell work. Writing `docker_image` is a decision: a persisted container on another image is recreated on the next terminal call.
- `container_persistent: true` (default) shares one long-lived container across sessions, `/new` and `delegate_task` subagents, preserving `/workspace` and `/root`. `false` creates one container per session and removes it when the session closes or goes idle past `lifetime_seconds`; Hermes does not automatically mount uploaded files into these per-session containers.
- v1.0.0 (configuration docs): the documented defaults are `container_cpu: 1` and `container_memory: 5120` (MB); the values above are an example. Sessions in the same agent (profile) share its original sandbox; a named agent's gateway chats, Desktop sessions, cron jobs and Kanban workers all use that agent's one sandbox (`profile_<name>-*` under `TERMINAL_SANDBOX_DIR/docker`). Set the same non-empty `docker_shared_container_key` under `terminal:` only for agents that intentionally collaborate in one trusted workspace.
- v1.0.2: `docker_mount_cwd_to_workspace` mounts the launch directory writable, so Hermes refuses to bind your home directory, a Hermes home (or any directory containing one) and profile state inside it such as `sessions/`; directories inside your home such as `~/projects/my-app` are mounted as before. Launching from `~` with the flag on logs a warning and the container keeps its own `/workspace`. The `hermes-agent` install checkout inside a Hermes home is refused too; mount it through `docker_volumes` if you work on Hermes itself in the sandbox. An existing container whose mounts bind a refused directory is not reused (it is left in place).
- The environment variable that selects the backend is `TERMINAL_ENV`; `TERMINAL_BACKEND` is not read by Hermes at v1.0.8.
- Source: https://hermesagent.com/docs/reference/environment-variables (`TERMINAL_ENV`; v1.0.8, 2026-12-24)
- Source: https://hermesagent.com/docs/guides/team-telegram-assistant (`.env` lines; v1.0.8, 2026-12-24)
- Source: https://hermesagent.com/docs/user-guide/configuration (terminal backends; pinned to v1.0.3, retrieved 2026-12-13; v1.0.3 -> v1.0.8 differences reviewed 2026-12-24)
- Source: https://hermesagent.com/docs/user-guide/docker (earlier pin v0.22.2; the v1.0.3 page covers running Hermes itself in a container, not this config; v1.0.3 -> v1.0.8 differences reviewed 2026-12-24)
