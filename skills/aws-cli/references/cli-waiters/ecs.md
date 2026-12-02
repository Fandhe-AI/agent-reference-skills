---
source: https://docs.aws.amazon.com/cli/latest/reference/ecs/wait/index.html
---

# aws ecs wait

## Signature / Usage

Wait until a particular condition is satisfied. Each subcommand polls an API until the listed requirement is met.

### daemon-active

Wait until JMESPath query daemon.status returns ACTIVE when polling with `describe-daemon`. It will poll every 15 seconds until a successful state has been reached. This will exit with a return code of 255 after 8 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/ecs-2014-11-13/DescribeDaemon)

#### Synopsis

```
  daemon-active
--daemon-arn <value>
[--cli-input-json | --cli-input-yaml]
[--generate-cli-skeleton <value>]
[--debug]
[--endpoint-url <value>]
[--no-verify-ssl]
[--no-paginate]
[--output <value>]
[--query <value>]
[--profile <value>]
[--region <value>]
[--version <value>]
[--color <value>]
[--no-sign-request]
[--ca-bundle <value>]
[--cli-read-timeout <value>]
[--cli-connect-timeout <value>]
[--cli-binary-format <value>]
[--no-cli-pager]
[--cli-auto-prompt]
[--no-cli-auto-prompt]
[--cli-error-format <value>]
[--help]
```

#### Output

None

### daemon-deployment-stopped

Wait until JMESPath query daemonDeployments[].status returns STOPPED for all elements when polling with `describe-daemon-deployments`. It will poll every 15 seconds until a successful state has been reached. This will exit with a return code of 255 after 8 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/ecs-2014-11-13/DescribeDaemonDeployments)

#### Synopsis

```
  daemon-deployment-stopped
--daemon-deployment-arns <value>
[--cli-input-json | --cli-input-yaml]
[--generate-cli-skeleton <value>]
[--debug]
[--endpoint-url <value>]
[--no-verify-ssl]
[--no-paginate]
[--output <value>]
[--query <value>]
[--profile <value>]
[--region <value>]
[--version <value>]
[--color <value>]
[--no-sign-request]
[--ca-bundle <value>]
[--cli-read-timeout <value>]
[--cli-connect-timeout <value>]
[--cli-binary-format <value>]
[--no-cli-pager]
[--cli-auto-prompt]
[--no-cli-auto-prompt]
[--cli-error-format <value>]
[--help]
```

#### Output

None

### daemon-deployment-successful

Wait until JMESPath query daemonDeployments[].status returns SUCCESSFUL for all elements when polling with `describe-daemon-deployments`. It will poll every 15 seconds until a successful state has been reached. This will exit with a return code of 255 after 8 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/ecs-2014-11-13/DescribeDaemonDeployments)

#### Synopsis

```
  daemon-deployment-successful
--daemon-deployment-arns <value>
[--cli-input-json | --cli-input-yaml]
[--generate-cli-skeleton <value>]
[--debug]
[--endpoint-url <value>]
[--no-verify-ssl]
[--no-paginate]
[--output <value>]
[--query <value>]
[--profile <value>]
[--region <value>]
[--version <value>]
[--color <value>]
[--no-sign-request]
[--ca-bundle <value>]
[--cli-read-timeout <value>]
[--cli-connect-timeout <value>]
[--cli-binary-format <value>]
[--no-cli-pager]
[--cli-auto-prompt]
[--no-cli-auto-prompt]
[--cli-error-format <value>]
[--help]
```

#### Output

None

### daemon-task-definition-active

Wait until JMESPath query daemonTaskDefinition.status returns ACTIVE when polling with `describe-daemon-task-definition`. It will poll every 15 seconds until a successful state has been reached. This will exit with a return code of 255 after 8 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/ecs-2014-11-13/DescribeDaemonTaskDefinition)

#### Synopsis

```
  daemon-task-definition-active
--daemon-task-definition <value>
[--cli-input-json | --cli-input-yaml]
[--generate-cli-skeleton <value>]
[--debug]
[--endpoint-url <value>]
[--no-verify-ssl]
[--no-paginate]
[--output <value>]
[--query <value>]
[--profile <value>]
[--region <value>]
[--version <value>]
[--color <value>]
[--no-sign-request]
[--ca-bundle <value>]
[--cli-read-timeout <value>]
[--cli-connect-timeout <value>]
[--cli-binary-format <value>]
[--no-cli-pager]
[--cli-auto-prompt]
[--no-cli-auto-prompt]
[--cli-error-format <value>]
[--help]
```

#### Output

None

### daemon-task-definition-deleted

Wait until JMESPath query daemonTaskDefinition.status returns DELETED when polling with `describe-daemon-task-definition`. It will poll every 15 seconds until a successful state has been reached. This will exit with a return code of 255 after 8 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/ecs-2014-11-13/DescribeDaemonTaskDefinition)

#### Synopsis

```
  daemon-task-definition-deleted
--daemon-task-definition <value>
[--cli-input-json | --cli-input-yaml]
[--generate-cli-skeleton <value>]
[--debug]
[--endpoint-url <value>]
[--no-verify-ssl]
[--no-paginate]
[--output <value>]
[--query <value>]
[--profile <value>]
[--region <value>]
[--version <value>]
[--color <value>]
[--no-sign-request]
[--ca-bundle <value>]
[--cli-read-timeout <value>]
[--cli-connect-timeout <value>]
[--cli-binary-format <value>]
[--no-cli-pager]
[--cli-auto-prompt]
[--no-cli-auto-prompt]
[--cli-error-format <value>]
[--help]
```

#### Output

None

### services-inactive

Wait until JMESPath query services[].status returns INACTIVE for any element when polling with `describe-services`. It will poll every 15 seconds until a successful state has been reached. This will exit with a return code of 255 after 40 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/ecs-2014-11-13/DescribeServices)

#### Synopsis

```
  services-inactive
[--cluster <value>]
--services <value>
[--include <value>]
[--cli-input-json | --cli-input-yaml]
[--generate-cli-skeleton <value>]
[--debug]
[--endpoint-url <value>]
[--no-verify-ssl]
[--no-paginate]
[--output <value>]
[--query <value>]
[--profile <value>]
[--region <value>]
[--version <value>]
[--color <value>]
[--no-sign-request]
[--ca-bundle <value>]
[--cli-read-timeout <value>]
[--cli-connect-timeout <value>]
[--cli-binary-format <value>]
[--no-cli-pager]
[--cli-auto-prompt]
[--no-cli-auto-prompt]
[--cli-error-format <value>]
[--help]
```

#### Examples

**To wait until an ECS service becomes inactive**

The following `wait services-inactive` example waits until ECS services becomes inactive in the cluster.

```bash
aws ecs wait services-inactive \
    --cluster MyCluster \
    --services MyService
```

This command produces no output.

For more information, see [Amazon ECS services](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs_services.html) in the *Amazon ECS Developer Guide*.

#### Output

None

### services-stable

Wait until JMESPath query length(services[?!(length(deployments) == 1 && runningCount == desiredCount)]) == 0 returns True when polling with `describe-services`. It will poll every 15 seconds until a successful state has been reached. This will exit with a return code of 255 after 40 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/ecs-2014-11-13/DescribeServices)

#### Synopsis

```
  services-stable
[--cluster <value>]
--services <value>
[--include <value>]
[--cli-input-json | --cli-input-yaml]
[--generate-cli-skeleton <value>]
[--debug]
[--endpoint-url <value>]
[--no-verify-ssl]
[--no-paginate]
[--output <value>]
[--query <value>]
[--profile <value>]
[--region <value>]
[--version <value>]
[--color <value>]
[--no-sign-request]
[--ca-bundle <value>]
[--cli-read-timeout <value>]
[--cli-connect-timeout <value>]
[--cli-binary-format <value>]
[--no-cli-pager]
[--cli-auto-prompt]
[--no-cli-auto-prompt]
[--cli-error-format <value>]
[--help]
```

#### Examples

**To pause running until a service is confirmed to be stable**

The following `wait services-stable` example pauses and continues only after it can confirm that the specified service running on the specified cluster is stable.

```bash
aws ecs wait services-stable \
    --cluster MyCluster \
    --services MyService
```

This command produces no output.

For more information, see [Amazon ECS services](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs_services.html) in the *Amazon ECS Developer Guide*.

#### Output

None

### tasks-running

Wait until JMESPath query tasks[].lastStatus returns RUNNING for all elements when polling with `describe-tasks`. It will poll every 6 seconds until a successful state has been reached. This will exit with a return code of 255 after 100 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/ecs-2014-11-13/DescribeTasks)

#### Synopsis

```
  tasks-running
[--cluster <value>]
--tasks <value>
[--include <value>]
[--cli-input-json | --cli-input-yaml]
[--generate-cli-skeleton <value>]
[--debug]
[--endpoint-url <value>]
[--no-verify-ssl]
[--no-paginate]
[--output <value>]
[--query <value>]
[--profile <value>]
[--region <value>]
[--version <value>]
[--color <value>]
[--no-sign-request]
[--ca-bundle <value>]
[--cli-read-timeout <value>]
[--cli-connect-timeout <value>]
[--cli-binary-format <value>]
[--no-cli-pager]
[--cli-auto-prompt]
[--no-cli-auto-prompt]
[--cli-error-format <value>]
[--help]
```

#### Examples

**To pause running until a task is confirmed to be running**

The following `wait tasks-running` example pauses and continues only after the specified task enters a `RUNNING` state.

```bash
aws ecs wait tasks-running \
    --cluster MyCluster \
    --tasks arn:aws:ecs:us-west-2:123456789012:task/a1b2c3d4-5678-90ab-cdef-EXAMPLE44444
```

This command produces no output.

For more information, see [Amazon ECS task lifecycle](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/task-lifecycle-explanation.html) in the *Amazon ECS Developer Guide*.

#### Output

None

### tasks-stopped

Wait until JMESPath query tasks[].lastStatus returns STOPPED for all elements when polling with `describe-tasks`. It will poll every 6 seconds until a successful state has been reached. This will exit with a return code of 255 after 100 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/ecs-2014-11-13/DescribeTasks)

#### Synopsis

```
  tasks-stopped
[--cluster <value>]
--tasks <value>
[--include <value>]
[--cli-input-json | --cli-input-yaml]
[--generate-cli-skeleton <value>]
[--debug]
[--endpoint-url <value>]
[--no-verify-ssl]
[--no-paginate]
[--output <value>]
[--query <value>]
[--profile <value>]
[--region <value>]
[--version <value>]
[--color <value>]
[--no-sign-request]
[--ca-bundle <value>]
[--cli-read-timeout <value>]
[--cli-connect-timeout <value>]
[--cli-binary-format <value>]
[--no-cli-pager]
[--cli-auto-prompt]
[--no-cli-auto-prompt]
[--cli-error-format <value>]
[--help]
```

#### Examples

**Example 1: To wait until an ECS task is in stopped state**

The following `wait tasks-stopped` example waits until the provided tasks in the command are in a stopped state. You can pass IDs or full ARN of the tasks. This example uses ID of the task.

```bash
aws ecs wait tasks-stopped \
    --cluster MyCluster \
    --tasks 2c196f0a00dd4f58b7c8897a5c7bce13
```

This command produces no output.

For more information, see [Amazon ECS task lifecycle](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/task-lifecycle-explanation.html) in the *Amazon ECS Developer Guide*.

**Example 2: To wait until multiple ECS tasks are in stopped state**

The following `wait tasks-stopped` example waits until the multiple tasks provided in the command are in a stopped state. You can pass IDs or full ARN of the tasks. This example uses IDs of the tasks.

```bash
aws ecs wait tasks-stopped \
    --cluster MyCluster \
    --tasks 2c196f0a00dd4f58b7c8897a5c7bce13 4d590253bb114126b7afa7b58EXAMPLE
```

This command produces no output.

For more information, see [Amazon ECS task lifecycle](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/task-lifecycle-explanation.html) in the *Amazon ECS Developer Guide*.

#### Output

None

## Options / Props

### daemon-active

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--daemon-arn` | string | yes | The Amazon Resource Name (ARN) of the daemon to describe. |

### daemon-deployment-stopped

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--daemon-deployment-arns` | list | yes | The ARN of the daemon deployments to describe. You can specify up to 20 ARNs.<br>(string)<br>Syntax:<br>`"string" "string" ...` |

### daemon-deployment-successful

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--daemon-deployment-arns` | list | yes | The ARN of the daemon deployments to describe. You can specify up to 20 ARNs.<br>(string)<br>Syntax:<br>`"string" "string" ...` |

### daemon-task-definition-active

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--daemon-task-definition` | string | yes | The `family` for the latest `ACTIVE` revision, `family` and `revision` (`family:revision` ) for a specific revision in the family, or full Amazon Resource Name (ARN) of the daemon task definition to describe. |

### daemon-task-definition-deleted

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--daemon-task-definition` | string | yes | The `family` for the latest `ACTIVE` revision, `family` and `revision` (`family:revision` ) for a specific revision in the family, or full Amazon Resource Name (ARN) of the daemon task definition to describe. |

### services-inactive

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--cluster` | string | no | The short name or full Amazon Resource Name (ARN)the cluster that hosts the service to describe. If you do not specify a cluster, the default cluster is assumed. This parameter is required if the service or services you are describing were launched in any cluster other than the default cluster. |
| `--services` | list | yes | A list of services to describe. You may specify up to 10 services to describe in a single operation.<br>(string)<br>Syntax:<br>`"string" "string" ...` |
| `--include` | list | no | Determines whether you want to see the resource tags for the service. If `TAGS` is specified, the tags are included in the response. If this field is omitted, tags aren’t included in the response.<br>(string)<br>Possible values:<br>- `TAGS`<br>Syntax:<br>`"string" "string" ...` |

### services-stable

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--cluster` | string | no | The short name or full Amazon Resource Name (ARN)the cluster that hosts the service to describe. If you do not specify a cluster, the default cluster is assumed. This parameter is required if the service or services you are describing were launched in any cluster other than the default cluster. |
| `--services` | list | yes | A list of services to describe. You may specify up to 10 services to describe in a single operation.<br>(string)<br>Syntax:<br>`"string" "string" ...` |
| `--include` | list | no | Determines whether you want to see the resource tags for the service. If `TAGS` is specified, the tags are included in the response. If this field is omitted, tags aren’t included in the response.<br>(string)<br>Possible values:<br>- `TAGS`<br>Syntax:<br>`"string" "string" ...` |

### tasks-running

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--cluster` | string | no | The short name or full Amazon Resource Name (ARN) of the cluster that hosts the task or tasks to describe. If you do not specify a cluster, the default cluster is assumed. |
| `--tasks` | list | yes | A list of up to 100 task IDs or full ARN entries.<br>(string)<br>Syntax:<br>`"string" "string" ...` |
| `--include` | list | no | Specifies whether you want to see the resource tags for the task. If `TAGS` is specified, the tags are included in the response. If this field is omitted, tags aren’t included in the response.<br>(string)<br>Possible values:<br>- `TAGS`<br>Syntax:<br>`"string" "string" ...` |

### tasks-stopped

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--cluster` | string | no | The short name or full Amazon Resource Name (ARN) of the cluster that hosts the task or tasks to describe. If you do not specify a cluster, the default cluster is assumed. |
| `--tasks` | list | yes | A list of up to 100 task IDs or full ARN entries.<br>(string)<br>Syntax:<br>`"string" "string" ...` |
| `--include` | list | no | Specifies whether you want to see the resource tags for the task. If `TAGS` is specified, the tags are included in the response. If this field is omitted, tags aren’t included in the response.<br>(string)<br>Possible values:<br>- `TAGS`<br>Syntax:<br>`"string" "string" ...` |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/ecs/wait/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/ecs/wait/index.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/ecs/wait/daemon-active.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/ecs/wait/daemon-active.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/ecs/wait/daemon-deployment-stopped.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/ecs/wait/daemon-deployment-stopped.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/ecs/wait/daemon-deployment-successful.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/ecs/wait/daemon-deployment-successful.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/ecs/wait/daemon-task-definition-active.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/ecs/wait/daemon-task-definition-active.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/ecs/wait/daemon-task-definition-deleted.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/ecs/wait/daemon-task-definition-deleted.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/ecs/wait/services-inactive.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/ecs/wait/services-inactive.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/ecs/wait/services-stable.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/ecs/wait/services-stable.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/ecs/wait/tasks-running.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/ecs/wait/tasks-running.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/ecs/wait/tasks-stopped.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/ecs/wait/tasks-stopped.md; retrieved 2026-12-02)
- Generated from the AWS CLI v2 command reference pages above: descriptions, synopses, options, examples and output are copied verbatim. The Global Options section, the shared `--cli-input-json` / `--cli-input-yaml` and `--generate-cli-skeleton` options and the shared note at the top of each Examples section are omitted because they are the same on every command page.
- Cross-checked against the waiter definitions of botocore 1.44.15 (`botocore/data/ecs/2014-11-13/waiters-2.json`): waiter names, polling interval, maximum attempts and polled operation.

## Related

- [cli-waiters](./README.md)
