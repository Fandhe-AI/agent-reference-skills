---
source: https://docs.docker.com/reference/compose-file/jobs/
---

# Jobs top-level element (experimental)

The top-level `jobs` element declares containers that run to completion, such as database migrations and backups. A job runs when you start it with `docker compose run`, on a cron schedule, or both. Docker Engine records every execution of a job with its state and exit code.

## Signature / Usage

```yaml
jobs:
  migrate:
    image: example/migrations
    triggers:
      manual: true

  sync:
    image: example/sync
    triggers:
      schedule:
        - cron: "*/5 * * * *"
          concurrency: queue
          missed_fires: skip
```

## Options / Props

| Attribute | Description |
| --- | --- |
| `triggers` | Required. When the job runs. Must set `manual` or `schedule`. |
| `triggers.manual` | Boolean. Not set: the job can be started with `docker compose run` (default). `true`: manual invocation is the job's trigger; rejected together with `schedule`. `false`: `docker compose run` fails, including when another job depends on this one; pair it with a `schedule`. |
| `triggers.schedule` | List of schedules on which Docker Engine runs the job. Compose supports one entry for each job. An entry is a cron expression string, or a mapping with the attributes below. |
| `cron` | Required in the mapping form. Crontab expression with five fields: minute (0-59), hour (0-23), day of month (1-31), month (1-12), day of week (0-7, where 0 and 7 are Sunday). |
| `timezone` | IANA time zone name used to evaluate `cron`, for example `Europe/Paris`. Default UTC. |
| `concurrency` | What happens when the schedule fires while the previous run is still in progress: `forbid` skips the new run (default); `queue` waits for the current run to finish and then starts a single new run. |
| `missed_fires` | What happens to runs due while Docker Engine was stopped: `one` starts a single catch-up run when Docker Engine starts again (default); `skip` drops the missed runs. |

## Notes

- Jobs is experimental and needs the jobs extension turned on in Docker Engine (see [Manage jobs in Docker Engine](../engine-daemon-logging/daemon-jobs.md)).
- `jobs` is a map whose keys are job names and whose values are job definitions. Job names can contain letters, digits, `.`, `_`, and `-`.
- Jobs and services share one namespace. A name can't belong to both a service and a job, so a name always refers to a single element, for example as the target of a `depends_on` entry or of `docker compose run`. Compose returns an error when a service and a job have the same name.
- A job accepts the container attributes shared with services, and the workload attributes shared by services and jobs (for example `depends_on`, `profiles`, `extends`). See the container and workload specification notes on the [Compose file reference](./overview.md).
- Both syntaxes below declare the same schedule; the string form is the short syntax.

```yaml
jobs:
  short-syntax:
    image: example/job
    triggers:
      schedule:
        - "*/10 * * * *"

  long-syntax:
    image: example/job
    triggers:
      schedule:
        - cron: "*/10 * * * *"
```

- A manual run of a scheduled job is an extra run. It doesn't change the time of the next scheduled run.
- Docker Engine parses the cron expression when `docker compose up` registers the job, so an invalid expression fails then and not when Compose loads the file. A second entry fails at the same moment.
- Each field of a cron expression accepts numbers, lists such as `1,15`, ranges such as `1-5`, and steps such as `*/10` or `0-30/10`. Names such as `mon` or `jan` and shortcuts such as `@daily` aren't supported. When both the day of the month and the day of the week are restricted, the job runs on days that match either field.
- Docker Compose (container orchestration), not Jetpack Compose: see android-compose-ui / android-compose-components / android-compose-graphics-animation.
- Source: https://docs.docker.com/reference/compose-file/jobs/ (docker/docs @ ae91be2, retrieved 2026-12-10 JST). This page is new relative to the 2026-11-14 pin; the source marks it Experimental.

## Related

- [Compose file reference](./overview.md)
- [Profiles](./profiles.md)
- [Jobs in Compose (sample)](../../samples/compose-jobs.md)
