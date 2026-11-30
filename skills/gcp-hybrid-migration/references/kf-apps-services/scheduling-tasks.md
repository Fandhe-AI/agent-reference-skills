---
source: https://docs.cloud.google.com/migrate/kf/docs/2.11/how-to/scheduling-tasks
---

# Scheduling Tasks with Jobs (Kf 2.11, Preview)

Schedule Tasks to run at recurring intervals using the unix-cron format. First push an App for Tasks as for an unscheduled Task, then create a Job to schedule it. This is a Preview feature: "Pre-GA products and features are available "as is" and might have limited support" (Pre-GA Offerings Terms in the General Service Terms of the Service Specific Terms).

## Signature / Usage

### Create a Job

The Job starts suspended (unscheduled) and does not create Tasks until run manually with `kf run-job` or scheduled.

```bash
kf create-job test-app test-job "printenv"
```

### Run a Job manually

Runs the Task defined by the Job once, immediately.

```bash
kf run-job test-job
```

### Schedule a Job

```bash
kf schedule-job test-job "* * * * *"
```

In this example a Task runs every minute.

### List Jobs and schedules

```text
$ kf jobs
Listing Jobs in Space: test space
Name               Schedule    Suspend  LastSchedule  Age  Ready  Reason
test-job           * * * * *   <nil>    16s           2m   True   <nil>
unscheduled-job    0 0 30 2 *  true     16s           2m   True   <nil>
```

```text
$ kf job-schedules
Listing job schedules in Space: test space
Name           Schedule   Suspend  LastSchedule  Age  Ready  Reason
test-job       * * * * *  <nil>    16s           2m   True   <nil>
```

### Cancel a schedule and delete a Job

Suspends the Job without deleting it; it can be scheduled again with `kf schedule-job`.

```bash
kf delete-job-schedule test-job
```

Deletes the Job and all Tasks it created, scheduled and manual.

```bash
kf delete-job test-job
```

## Options / Props

| Topic | Behavior |
|---|---|
| Schedules per Job | A Job has a single cron schedule. PCF Scheduler allows multiple schedules per Job; replicate that with multiple Jobs, one per schedule. |
| Missed executions | Tasks are created on schedule even if earlier executions are still running. If executions are missed, only the most recently missed execution runs when the system recovers. |
| Retention | Tasks from a scheduled Job are subject to the Task retention policy (latest 500 Tasks per App). |
| Placeholder schedule | `unscheduled-job` shows `0 0 30 2 *`, a placeholder for unscheduled Jobs that is not active because the Job is suspended; it is absent from `kf job-schedules`. |

## Notes

- Source inconsistency: the source says a Job's schedule is updated "by running `kf schedule-task` with a new schedule", while the schedule command everywhere else on the page is `kf schedule-job`.
- `kf delete-job` forcefully deletes Tasks that are still running. To avoid interrupting them, first run `kf delete-job-schedule`, wait for all Tasks to complete, then run `kf delete-job`. Try it in a disposable Space first.
- The App is pushed with `kf push test-app --task` from the [`cloudfoundry-samples/test-app`](https://github.com/cloudfoundry-samples/test-app) repository as described in [run-task.md](./run-task.md).
- Source: https://docs.cloud.google.com/migrate/kf/docs/2.11/how-to/scheduling-tasks (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/migrate/kf/docs/2.11/concepts/task (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [run-task.md](./run-task.md)
