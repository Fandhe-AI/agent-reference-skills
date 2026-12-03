---
source: https://docs.aws.amazon.com/cli/latest/reference/ecs/monitor-express-gateway-service.html
---

# monitor-express-gateway-service

## Signature / Usage

### Description

Monitors the progress of resource creation for an ECS Express Gateway Service. This command provides real-time monitoring of service deployments showing the status of load balancers, security groups, auto-scaling configurations, and other AWS resources as they are created or updated. Use `--resource-view RESOURCE` to view all service resources, or `--resource-view DEPLOYMENT` to track only resources that have changed in the most recent deployment. Choose `--mode INTERACTIVE` for real-time display with keyboard navigation (requires TTY), or `--mode TEXT-ONLY` for text output with timestamps (works without TTY). The monitoring session continues until manually stopped by the user or the specified timeout is reached. In INTERACTIVE mode, use keyboard shortcuts: up/down to scroll through resources, ‘q’ to quit. In TEXT-ONLY mode, press Ctrl+C to stop monitoring.

### Synopsis

```
  monitor-express-gateway-service
--service-arn <value>
[--resource-view <value>]
[--mode <value>]
[--timeout <value>]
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

### Examples

#### NOTE
To use the following examples, you must have the AWS CLI installed and configured. See the [Getting started guide](https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-getting-started.html) in the *AWS CLI User Guide* for more information.

Unless otherwise stated, all examples have unix-like quotation rules. These examples will need to be adapted to your terminal’s quoting rules. See [Using quotation marks with strings](https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-parameters-quoting-strings.html) in the *AWS CLI User Guide* .

**Example 1: To monitor an Express Gateway Service deployment**

The following `monitor-express-gateway-service` example monitors an Express Gateway Service deployment, showing all resources associated with the service.

```bash
aws ecs monitor-express-gateway-service \
    --service-arn arn:aws:ecs:us-west-2:123456789012:service/my-cluster/my-express-gateway-service
```

This command produces no output. It displays an interactive monitoring interface.

For more information, see [Express Gateway Service](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/express-service-overview.html) in the *Amazon Elastic Container Service Developer Guide*.

**Example 2: To monitor only resources that changed in the latest deployment**

The following `monitor-express-gateway-service` example monitors an Express Gateway Service but only shows resources that have changed in the most recent deployment.

```bash
aws ecs monitor-express-gateway-service \
    --service-arn arn:aws:ecs:us-west-2:123456789012:service/my-cluster/my-express-gateway-service \
    --resource-view DEPLOYMENT
```

This command produces no output. It displays an interactive monitoring interface.

For more information, see [Express Gateway Service](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/express-service-overview.html) in the *Amazon Elastic Container Service Developer Guide*.

**Example 3: To monitor with a custom timeout**

The following `monitor-express-gateway-service` example monitors an Express Gateway Service with a timeout of 60 minutes instead of the default 30 minutes.

```bash
aws ecs monitor-express-gateway-service \
    --service-arn my-express-gateway-service \
    --timeout 60
```

This command produces no output. It displays an interactive monitoring interface. The interface provides the following controls:

- Press `up` / `down` keys to scroll up or down through the resource list
- Press `q` to quit the monitoring session
- Status bar shows a spinner indicating active monitoring

The command requires a terminal (TTY) and will continue monitoring until manually stopped by the user or the timeout is reached.

For more information, see [Express Gateway Service](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/express-service-overview.html) in the *Amazon Elastic Container Service Developer Guide*.

## Options / Props

| Option | Type | Required | Description |
| --- | --- | --- | --- |
| `--service-arn` | string | yes | The short name or full Amazon Resource Name (ARN) of the service to monitor. |
| `--resource-view` | string | no | Specifies which resources to display during monitoring. RESOURCE (default) - Combines resources from all active configurations of the service and displays the live status of load balancers, security groups, target groups, etc. DEPLOYMENT - Determines the resources that are being added or removed as part of the latest service deployment, and displays their live statuses. |
| `--mode` | string | no | Display mode for monitoring output. INTERACTIVE (default if TTY available) - Real-time display with spinner and keyboard navigation. TEXT-ONLY - Text output with timestamps and change detection (works without TTY). |
| `--timeout` | integer | no | Maximum time in minutes to monitor the service. Default is 30 minutes. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/ecs/monitor-express-gateway-service.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/ecs/monitor-express-gateway-service.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options are in the Options / Props table (one row per option, first paragraph of the description); the remaining paragraphs, lists and code of an option are kept verbatim under a `###` heading named after the option.

## Related

- [cli-service-customizations](./README.md)
- [ecs-deploy](./ecs-deploy.md)
