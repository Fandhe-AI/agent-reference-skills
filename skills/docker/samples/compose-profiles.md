---
source: https://docs.docker.com/compose/how-tos/profiles/
---

# Using profiles with Compose

Activate optional services (debug tools, one-off jobs) only when a profile is enabled.

```yaml
services:
  frontend:
    image: frontend
    profiles: [frontend]

  phpmyadmin:
    image: phpmyadmin
    depends_on: [db]
    profiles: [debug]

  backend:
    image: backend

  db:
    image: mysql
    environment:
      MYSQL_ROOT_PASSWORD: ${MYSQL_ROOT_PASSWORD:?required}
```

```console
$ docker compose --profile debug up
$ COMPOSE_PROFILES=frontend,debug docker compose up
$ docker compose --profile "*" up
$ docker compose --profile debug down
```

Run a profiled one-off service without enabling its profile:

```yaml
services:
  backend:
    image: backend

  db:
    image: mysql
    environment:
      MYSQL_ROOT_PASSWORD: ${MYSQL_ROOT_PASSWORD:?required}

  db-migrations:
    image: backend
    command: myapp migrate
    depends_on:
      - db
    profiles:
      - tools
```

```console
$ docker compose run db-migrations
```

## Notes

- Services without `profiles` are always enabled; keep core services unprofiled.
- Profile names match `[a-zA-Z0-9][a-zA-Z0-9_.-]+`.
- A service targeted explicitly on the command line runs regardless of its profile, along with its `depends_on` dependencies; dependencies that are themselves gated by a different profile must be enabled separately.
- Adapted: the official example omits MYSQL_ROOT_PASSWORD; it is added from a required variable because the mysql image refuses to start without it (or MYSQL_ALLOW_EMPTY_PASSWORD / MYSQL_RANDOM_ROOT_PASSWORD).
- Jobs also support the `profiles` attribute and follow the same rules as services: a job with `profiles` is only active when one of its profiles is active, unless you target it with `docker compose run`.
- A profiled service that you only ever start with `docker compose run`, such as `db-migrations` above, is often better expressed as a job (experimental): Compose doesn't record whether that work succeeded once its container is removed, and nothing runs it on a schedule, while a job keeps a run record with its exit code and Docker Engine can fire it on a cron schedule.
- Source: https://docs.docker.com/compose/how-tos/profiles/ (docker/docs @ ae91be2, retrieved 2026-12-10 JST)
