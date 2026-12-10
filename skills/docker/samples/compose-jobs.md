---
source: https://docs.docker.com/compose/how-tos/jobs/
---

# Run jobs in Compose (experimental)

Declare one-shot and scheduled workloads as `jobs` in a Compose file, run them on demand with `docker compose run` or on a cron schedule, and check the result of each run.

```yaml
name: jobs-demo

x-db-env: &db-env
  DB_URL: postgresql://postgres:demo@db/shop

services:
  db:
    image: postgres:16-alpine
    environment:
      POSTGRES_PASSWORD: demo
      POSTGRES_DB: shop
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U postgres -d shop"]
      interval: 2s
      timeout: 3s
      retries: 15

jobs:
  # Manual: creates a table and fills it the first time it runs.
  migrate:
    image: postgres:16-alpine
    environment: *db-env
    command:
      - sh
      - -c
      - |
        set -e
        psql "$$DB_URL" -q -v ON_ERROR_STOP=1 \
          -c "CREATE TABLE IF NOT EXISTS orders (id serial PRIMARY KEY, amount numeric(10, 2) NOT NULL)" \
          -c "INSERT INTO orders (amount) SELECT round((random() * 200)::numeric, 2) FROM generate_series(1, 100) WHERE NOT EXISTS (SELECT 1 FROM orders)"
        echo "migration applied"
        psql "$$DB_URL" -c "SELECT count(*) AS orders FROM orders"
    triggers:
      manual: true
    depends_on:
      db:
        condition: service_healthy

  # Scheduled: waits for the database, then writes a timestamped dump to
  # ./backups every minute.
  backup:
    image: postgres:16-alpine
    environment: *db-env
    volumes:
      - ./backups:/backups
    command:
      - sh
      - -c
      - |
        until pg_isready -q -d "$$DB_URL"; do sleep 1; done
        pg_dump --no-owner -f /backups/shop-$$(date +%H%M%S).sql "$$DB_URL"
    triggers:
      schedule:
        - cron: "* * * * *"

  # Manual: fails on purpose because the invoices table doesn't exist.
  report:
    image: postgres:16-alpine
    environment: *db-env
    command: sh -c 'psql "$$DB_URL" -v ON_ERROR_STOP=1 -c "SELECT sum(amount) FROM invoices"'
    triggers:
      manual: true
    depends_on:
      db:
        condition: service_healthy
```

```console
$ docker compose up -d
$ docker compose run migrate
$ docker compose run report
$ docker compose ps -a
$ docker compose down --remove-orphans
```

## Notes

- Jobs are experimental. They need Docker Compose 5.8.0 or later, Docker Engine 29.10.0 or later, and the jobs extension turned on (`extensions.enable` with `org.mobyproject.jobs.v0` in `daemon.json`, then restart the daemon). See the Docker Engine jobs page.
- The Compose file above defines `migrate` (manual), `backup` (scheduled every minute, writes dumps to `./backups`), and `report` (manual, fails on purpose because the `invoices` table doesn't exist). `docker compose up -d` starts `db` and registers `backup`; it warns about `migrate` and `report` because `up` doesn't run manual jobs.
- `docker compose run JOB` starts the services in the job's `depends_on`, waits for their conditions, runs any jobs it depends on to completion, streams the container output, and exits with the run's exit code: succeeded `0`; failed the container's exit code; failed without starting a container `1`; timed out `124`; canceled `130`.
- Every job accepts `docker compose run`, including scheduled jobs. Set `manual: false` to prevent manual runs. A manual job doesn't stay registered with Docker Engine; Compose creates it for the run and removes it afterwards, Docker Engine keeps the run record, and Compose keeps the container of a failed run.
- A scheduled job must already be registered (`docker compose up` or `docker compose create`). `docker compose run` runs it exactly as `up` registered it, so it refuses options that change the job (`-e`, `-v`, `--user`, `--entrypoint`, `--workdir`, `--label`, and a command override). Commands that take service names, such as `up JOB`, `start`, `stop`, and `create`, reject a job name.
- `docker compose up --no-start` registers scheduled jobs without starting any service. Docker Engine doesn't start or wait for the services in `depends_on` when it fires a scheduled job, so make sure those services are running.
- Registered jobs are immutable: after you edit a scheduled job's definition or its image changes, `docker compose up` fails with a `job ... has changed` error; run `docker compose down`, then `docker compose up` again. A manual job isn't registered between runs, so an edit applies to the next `docker compose run`.
- `docker compose down` removes the scheduled jobs of the project from Docker Engine (the run history is kept) and leaves the containers of failed runs; add `--remove-orphans` to remove them. If you remove a scheduled job from the Compose file, the registered job keeps firing until you run `docker compose up --remove-orphans`.
- Troubleshooting: Docker Engine keeps the container of a failed run and removes the container of a successful run of a scheduled job, so `docker compose ps -a` lists only failed runs; read output with `docker logs <CONTAINER>` (`docker compose logs` takes service names, not container names or IDs; the official page uses `docker compose logs <CONTAINER>` in its last troubleshooting step but `docker logs <CONTAINER>` earlier). Compose limits the run history of each job to the five most recent runs (Docker Engine default 10 000). If a schedule doesn't fire, check the extension and daemon restart, that you registered the job, the time zone (UTC without `timezone`), and that `concurrency: forbid` (default) skips runs while the previous one is in progress.
- Jobs don't fit work that must finish before a service starts (use init containers; a service's `depends_on` accepts only other services) or processes that run until stopped (use a service).
- This is a disposable demo: the `postgres` password `demo` is for a local throwaway database only; use secrets for anything real.
- Source: https://docs.docker.com/compose/how-tos/jobs/ (docker/docs @ ae91be2, retrieved 2026-12-10 JST). This page is new relative to the 2026-11-14 pin; the source marks it Experimental.
