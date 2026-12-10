---
source: https://docs.docker.com/reference/compose-file/workload-spec/#depends_on
---

# services: depends_on / healthcheck / restart / lifecycle hooks

Service startup order, health checks, restart policy, stop behavior, and lifecycle hooks.

## Signature / Usage

```yml
services:
  web:
    build: .
    depends_on:
      db:
        condition: service_healthy
        restart: true
      redis:
        condition: service_started
  redis:
    image: redis
  db:
    image: postgres:18
    environment:
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD:?required}
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U postgres"]
      interval: 5s
      retries: 5
```

## Notes

- The official depends_on / pre_start examples omit a healthcheck on db; one is added here because service_healthy requires it and the postgres image defines none.
- The official examples omit POSTGRES_PASSWORD; it is added here (from a required variable) because the postgres image refuses to initialize without it.

### `depends_on`

Controls the order of service startup and shutdown.

Short syntax only specifies service names. Compose creates services in dependency order (`db` and `redis` before `web` in the example below) and removes them in dependency order (`web` before `db` and `redis`). Compose guarantees dependency services have been started, but with short syntax does not wait for them to be "healthy".

```yml
services:
  web:
    build: .
    depends_on:
      - db
      - redis
  redis:
    image: redis
  db:
    image: postgres:18
    environment:
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD:?required}
```

Long syntax fields:

| Field | Description |
| --- | --- |
| `restart` | When `true`, Compose restarts this service after it updates the dependency service. Applies to an explicit restart controlled by a Compose operation, not to automated restart by the container runtime. Introduced in Docker Compose 2.17.0. |
| `condition` | Condition under which the dependency is considered satisfied: `service_started` (equivalent to short syntax), `service_healthy` (dependency expected to be "healthy" per `healthcheck`), `service_completed_successfully` (dependency expected to run to successful completion). |
| `required` | When `false`, Compose only warns if the dependency service isn't started or available. Default `true`. Introduced in Docker Compose 2.20.0. |

Compose waits for healthchecks to pass on dependencies marked `service_healthy`.

`depends_on` behaves differently for services and jobs:

- A service can only depend on other services. It can't depend on a job.
- A job can depend on services and on other jobs. `docker compose run` starts the services and runs the jobs that a job depends on first. A job that another job depends on runs as a regular container and has no run record. Docker Engine doesn't evaluate `depends_on` when it starts a scheduled job.

### `healthcheck`

Declares a check run to determine whether service containers are "healthy". Works the same way, with the same defaults, as the Dockerfile `HEALTHCHECK` instruction set by the image; the Compose file can override the values.

```yml
healthcheck:
  test: ["CMD", "curl", "-f", "http://localhost"]
  interval: 1m30s
  timeout: 10s
  retries: 3
  start_period: 40s
  start_interval: 5s
```

- `interval`, `timeout`, `start_period`, and `start_interval` are specified as durations. Introduced in Docker Compose 2.20.2.
- `test` can be a string or a list. If a list, the first item must be `NONE`, `CMD` or `CMD-SHELL`. A string is equivalent to `CMD-SHELL` followed by that string. `CMD-SHELL` runs the command with the container's default shell (`/bin/sh` for Linux).

```yml
test: ["CMD-SHELL", "curl -f http://localhost || exit 1"]
```

```yml
test: curl -f https://localhost || exit 1
```

- `NONE` disables the healthcheck (mostly useful to disable the `HEALTHCHECK` set by the image). Alternatively set `disable: true`:

```yml
healthcheck:
  disable: true
```

### `restart`

Defines the policy the platform applies on container termination.

| Value | Behavior |
| --- | --- |
| `no` | Default. Does not restart the container under any circumstances. |
| `always` | Always restarts the container until its removal. |
| `on-failure[:max-retries]` | Restarts if the exit code indicates an error; optionally limits the number of restart retries the Docker daemon attempts. |
| `unless-stopped` | Restarts irrespective of the exit code but stops restarting when the service is stopped or removed. |

```yml
    restart: "no"
    restart: always
    restart: on-failure
    restart: on-failure:3
    restart: unless-stopped
```

### `init`

Runs an init process (PID 1) inside the container that forwards signals and reaps processes. Set to `true` to enable. The init binary used is platform specific.

```yml
services:
  web:
    image: alpine:latest
    init: true
```

### `post_start`

Defines a sequence of lifecycle hooks to run after a container has started. The exact timing is not guaranteed.

- `command`: required; shell form or exec form.
- `user`: the user to run the command; defaults to the main service command's user.
- `privileged`: run with privileged access.
- `working_dir`: working directory; defaults to the main service command's.
- `environment`: variables for the hook command (inherits the service environment; add or override).

```yaml
services:
  test:
    post_start:
      - command: ./do_something_on_startup.sh
        user: root
        privileged: true
        environment:
          - FOO=BAR
```

### `pre_start`

Defines a sequence of init containers to run before the service container is started. Each step runs to completion, in declared order, and the service container only starts once every step has exited `0`. A non-zero exit fails the bring-up of the service and its dependents.

Unlike `post_start` and `pre_stop`, each `pre_start` step runs in its own ephemeral container, created after the service container is created but before it is started.

A `pre_start` step is a full container specification, so you can declare any container attribute on the step. The step inherits every attribute it doesn't declare from the service. A `pre_start` container is the service container with the image, the command, and anything else the step declares replaced. In particular:

- `image`: if omitted, the parent service's image is used.
- `command`: optional when the chosen image's entrypoint already runs the intended command.
- `environment`: the step inherits the environment of the service's main command. Declared values are appended to the inherited ones or override them.
- `volumes`: if omitted, the step shares the service's declared volume mounts. Re-declaring a mount overrides how the step mounts it, for example read-write where the service mounts it read-only.

Re-declaring an inherited attribute follows the same rules as merging Compose files: mappings merge, scalars replace, sequences append, and the `!reset` and `!override` tags are available.

Attributes that only apply to an orchestrated workload aren't part of the container specification, so you can't declare them on a step. These include `ports`, `healthcheck`, `depends_on`, and `build`. The workload specification defines them.

In addition to container attributes, a step supports:

- `per_replica`: whether the step runs once per service replica (`true`), or once for the service as a whole before any replica starts (`false`, the default). Set it to `true` for per-instance work, such as initializing a replica's anonymous volumes or registering a per-replica network identity.

Behavior: steps run only once the service's `depends_on` conditions are satisfied; the container joins the same networks as the service and shares its declared volume mounts. With `per_replica: false` and a scaled service, only shared mounts (named volumes, bind mounts) are usable; per-instance mounts (`tmpfs`, anonymous volumes) are not accessible (not an error). A step that already succeeded for its current definition is not re-run on a subsequent `up` or on restart under the `restart` policy; it runs again when its definition changes, when the previous run did not succeed, or when the service is recreated.

```yaml
services:
  app:
    image: myapp:latest
    depends_on:
      db:
        condition: service_healthy
    pre_start:
      - command: ["./manage.py", "migrate"]
      - image: busybox
        command: sh -c 'chown -R 1000:1000 /data'
    volumes:
      - data:/data

  db:
    image: postgres:16
    environment:
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD:?required}
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U postgres"]
      interval: 5s
      retries: 5

volumes:
  data:
```

### `pre_stop`

Defines a sequence of lifecycle hooks to run before the container is stopped. These hooks won't run if the container stops by itself or is terminated suddenly. Configuration is equivalent to `post_start`.

### `stop_grace_period`

How long Compose waits when attempting to stop a container that doesn't handle SIGTERM (or the signal set with `stop_signal`) before sending SIGKILL. Specified as a duration. Default is 10 seconds.

```yml
    stop_grace_period: 1s
    stop_grace_period: 1m30s
```

### `stop_signal`

The signal Compose uses to stop the service containers. If unset, `SIGTERM` is sent.

```yml
stop_signal: SIGUSR1
```

### `attach`

When `attach` is `false`, Compose does not collect service logs until you explicitly request it. The default is `attach: true`.

### `stdin_open`

Runs the container with an allocated stdin (same as `-i`). Supported values are `true` or `false`.

### `tty`

Runs the container with a TTY (same as `-t` / `--tty`). Supported values are `true` or `false`.

### Other notes

- Docker Compose (container orchestration), not Jetpack Compose: see android-compose-ui / android-compose-components / android-compose-graphics-animation.
- Source: https://docs.docker.com/reference/compose-file/workload-spec/ (docker/docs @ ae91be2, retrieved 2026-12-10 JST). The official `services` page was split: its attributes are now documented on the Container specification (`/reference/compose-file/container-spec/`, attributes shared by services, jobs and `pre_start` init containers), the Workload specification (`/reference/compose-file/workload-spec/`, `build` / `depends_on` / `expose` / `extends` / `healthcheck` / `ports` / `profiles` / `stdin_open` / `tty`) and `/reference/compose-file/services/` (`attach`, `container_name`, `deploy`, `develop`, `external_links`, `links`, `post_start`, `pre_start`, `pre_stop`, `provider`, `restart`, `scale`). Earlier `source:` anchors under `/services/#...` no longer resolve to these attributes.

## Related

- [services: image / build / command / identity attributes](./services-image-command.md)
- [Compose Develop Specification](./develop.md)
- [Compose Deploy Specification](./deploy.md)
