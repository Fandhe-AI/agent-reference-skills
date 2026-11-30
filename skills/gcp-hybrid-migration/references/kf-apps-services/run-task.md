---
source: https://docs.cloud.google.com/migrate/kf/docs/2.11/how-to/run-task
---

# Running Tasks in Kf (Kf 2.11)

Short-lived workflows run as Tasks under Apps: each Task must have an associated App and uses the build artifacts of the parent App. The App is not deployed as a long-running application, and no routes should be created for the App or the Task. This page merges the how-to with the Tasks concepts page. Tasks run for a finite time and then stop, in their own containers based on the parent App's configuration.

## Signature / Usage

### Push an App for running Tasks

```bash
git clone https://github.com/cloudfoundry-samples/test-app test-app
cd test-app
```

The `--task` flag marks the App for running Tasks: no routes are created and it is not deployed as a long-running application.

```bash
kf push test-app --task
```

```bash
kf apps
```

```text
Listing Apps in Space: test-space
Name                     Instances  Memory  Disk  CPU   URLs
test-app                 stopped    1Gi     1Gi   100m  <nil>
```

### Run a Task on the App

`--command` is optional; without it the App's start command is used, then the container image `CMD`. A start command must exist for the Task to succeed.

```bash
kf run-task test-app --command "printenv"
```

```text
Task test-app-gd8dv is submitted successfully for execution.
```

### Specify Task resource limits

Limits set in `kf run-task` take precedence over the limits set on the App.

```bash
kf push test-app --command "printenv" --cpu-cores=0.5 --memory-limit=2G --disk-quota=5G --task
```

```bash
kf run-task test-app --command "printenv" --cpu-cores=0.5 --memory-limit=2G --disk-quota=5G
```

### Display name, list, cancel and logs

```text
$ kf run-task test-app --command "printenv" --name foo
Task test-app-6swct is submitted successfully for execution.

$ kf tasks test-app
Listing Tasks in Space: test space
Name              ID  DisplayName        Age    Duration  Succeeded  Reason
test-app-6swct    3   foo                1m     21s       True       <nil>
```

```text
$ kf terminate-task test-app-6w6mz
Task "test-app-6w6mz" is successfully submitted for termination
```

```text
$ kf terminate-task test-app 2
Task "test-app-6w6mz" is successfully submitted for termination
```

Adapted (not in the official docs): The `$ ` shell-prompt prefixes are removed so the commands can be pasted as they are.

```bash
kf logs test-app --task
```

## Options / Props

### Task lifecycle

| Step | Behavior |
|---|---|
| 1 | Push an App for Tasks with `kf push APP_NAME --task`. The Source code upload and Build lifecycles proceed; the Run lifecycle is skipped. |
| 2 | `kf run-task APP_NAME`: the Task inherits environment variables, service bindings, resource allocation, start-up command and security groups of the App. |
| 3-4 | Kf creates a Tekton `PipelineRun`, which creates a Kubernetes Pod that launches the container. |
| 5 | When the Task stops or is terminated, the Pod is stopped or terminated. Pods of stopped Tasks are preserved so logs stay available via `kf logs APP_NAME --task`. |
| 6 | If you terminate a running Task, the `PipelineRun` is cancelled and the Pod and its logs are deleted; the logs are delivered to cluster-level logging streams if configured (for example Stackdriver, Fluentd). |

### Use cases

Migrating a database, running a batch job (scheduled/unscheduled), sending an email, transforming data (ETL), processing data (upload/backup/download).

## Notes

- The Task name is generated: the App name plus an arbitrary suffix; it is a unique identifier for Tasks in the same cluster.
- You can only cancel pending/running Tasks. Completed Tasks are not cancellable. Cancelled Tasks have the `PipelineRunCancelled` status.
- Retention: by default Kf keeps only the latest 500 Tasks per App, to avoid exhausting the `etcd` database. When the number reaches 500 the oldest Tasks (with their Pods and logs) are automatically deleted. Tasks created by scheduled Jobs are subject to the same policy.
- Data or messages the Task writes to STDOUT or STDERR is available with `kf logs APP_NAME --task`; cluster-level logging delivers Task logs to the configured destination.
- Adapted from the official docs: the source writes these commands with a leading `$ ` shell prompt; the prompt is removed.
- Source: https://docs.cloud.google.com/migrate/kf/docs/2.11/how-to/run-task (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/migrate/kf/docs/2.11/concepts/task (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0). This twin has no code and is merged here and into the scheduling page.

## Related

- [scheduling-tasks.md](./scheduling-tasks.md)
- [deploying-an-app.md](./deploying-an-app.md)
- [monitoring-logging.md](./monitoring-logging.md)
