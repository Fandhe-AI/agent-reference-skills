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
# Switch to Docker backend for the current invocation only
TERMINAL_BACKEND=docker hermes

# Or set permanently in .env
echo "TERMINAL_BACKEND=docker" >> ~/.hermes/.env
```

## Notes

- Security hardening is applied automatically: `--cap-drop ALL` with only `DAC_OVERRIDE`, `CHOWN`, `FOWNER` re-added; `--security-opt no-new-privileges`; `--pids-limit 256`.
- Dangerous command approval checks are skipped inside containers — the container itself is the security boundary.
- SSH, Modal, Singularity, and Daytona backends follow similar config patterns under `terminal:`.
- The default `docker_image` is `nousresearch/hermes-sandbox:desktop` (includes a display stack for Bot Screen / computer_use / browser). Any other image works for shell work. Writing `docker_image` is a decision: a persisted container on another image is recreated on the next terminal call.
- `container_persistent: true` (default) shares one long-lived container across sessions, `/new` and `delegate_task` subagents, preserving `/workspace` and `/root`. `false` creates one container per session and removes it when the session closes or goes idle past `lifetime_seconds`.
- v1.0.0 (configuration docs): the documented defaults are `container_cpu: 1` and `container_memory: 5120` (MB); the values above are an example. Sessions in the same agent (profile) share its original sandbox; a named agent's gateway chats, Desktop sessions, cron jobs and Kanban workers all use that agent's one sandbox (`profile_<name>-*` under `TERMINAL_SANDBOX_DIR/docker`). Set the same non-empty `docker_shared_container_key` under `terminal:` only for agents that intentionally collaborate in one trusted workspace.
- v1.0.2: `docker_mount_cwd_to_workspace` mounts the launch directory writable, so Hermes refuses to bind your home directory, a Hermes home (or any directory containing one) and profile state inside it such as `sessions/`; directories inside your home such as `~/projects/my-app` are mounted as before. Launching from `~` with the flag on logs a warning and the container keeps its own `/workspace`. The `hermes-agent` install checkout inside a Hermes home is refused too; mount it through `docker_volumes` if you work on Hermes itself in the sandbox. An existing container whose mounts bind a refused directory is not reused (it is left in place).
- Source: https://hermesagent.com/docs/user-guide/configuration (terminal backends; pinned to v1.0.2, retrieved 2026-12-12)
- Source: https://hermesagent.com/docs/user-guide/docker (earlier pin v0.22.2; the v1.0.2 page covers running Hermes itself in a container, not this config)
