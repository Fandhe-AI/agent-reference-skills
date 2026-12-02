---
source: https://docs.aws.amazon.com/cli/latest/reference/elb/wait/index.html
---

# aws elb wait

## Signature / Usage

Wait until a particular condition is satisfied. Each subcommand polls an API until the listed requirement is met.

### any-instance-in-service

Wait until JMESPath query InstanceStates[].State returns InService for any element when polling with `describe-instance-health`. It will poll every 15 seconds until a successful state has been reached. This will exit with a return code of 255 after 40 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/elasticloadbalancing-2012-06-01/DescribeInstanceHealth)

#### Synopsis

```
  any-instance-in-service
--load-balancer-name <value>
[--instances <value>]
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

**To pause running until any registered instance is in service**

The following `wait any-instance-in-service` example pauses and continues only after it confirms that the specified load balancer has at least one instance in service.

```bash
aws elb wait any-instance-in-service \
    --load-balancer-name my-loadbalancer
```

This command produces no output.

For more information, see [Health checks for the instances for your Classic Load Balancer](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/elb-healthchecks.html) in the *Classic Load Balancers Guide*.

#### Output

None

### instance-deregistered

Wait until JMESPath query InstanceStates[].State returns OutOfService for all elements when polling with `describe-instance-health`. It will poll every 15 seconds until a successful state has been reached. This will exit with a return code of 255 after 40 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/elasticloadbalancing-2012-06-01/DescribeInstanceHealth)

#### Synopsis

```
  instance-deregistered
--load-balancer-name <value>
[--instances <value>]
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

**To pause running until an instance is deregistered**

The following `wait instance-deregistered` example pauses and continues only after it can confirm that the specified instance is deregistered.

```bash
aws elb wait instance-deregistered \
    --load-balancer-name my-loadbalancer \
    --instances InstanceId=i-1234567890abcdef0
```

This command produces no output.

For more information, see [Register instances with your Classic Load Balancer](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/elb-deregister-register-instances.html) in the *Classic Load Balancers Guide*.

#### Output

None

### instance-in-service

Wait until JMESPath query InstanceStates[].State returns InService for all elements when polling with `describe-instance-health`. It will poll every 15 seconds until a successful state has been reached. This will exit with a return code of 255 after 40 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/elasticloadbalancing-2012-06-01/DescribeInstanceHealth)

#### Synopsis

```
  instance-in-service
--load-balancer-name <value>
[--instances <value>]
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

**To pause running until the specified instance is in service**

The following `wait instance-in-service` example pauses and continues only after it can confirm that the specified instance is in service.

```bash
aws elb wait instance-in-service \
    --load-balancer-name my-loadbalancer \
    --instances InstanceId=i-1234567890abcdef0
```

This command produces no output.

For more information, see [Health checks for the instances for your Classic Load Balancer](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/elb-healthchecks.html) in the *Classic Load Balancers Guide*.

#### Output

None

## Options / Props

### any-instance-in-service

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--load-balancer-name` | string | yes | The name of the load balancer. |
| `--instances` | list | no | The IDs of the instances.<br>(structure)<br>&nbsp;&nbsp;The ID of an EC2 instance.<br>&nbsp;&nbsp;InstanceId -> (string)<br>&nbsp;&nbsp;&nbsp;&nbsp;The instance ID.<br>Shorthand Syntax:<br>`InstanceId=string ...`<br>JSON Syntax:<br>`[ { "InstanceId": "string" } ... ]` |

### instance-deregistered

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--load-balancer-name` | string | yes | The name of the load balancer. |
| `--instances` | list | no | The IDs of the instances.<br>(structure)<br>&nbsp;&nbsp;The ID of an EC2 instance.<br>&nbsp;&nbsp;InstanceId -> (string)<br>&nbsp;&nbsp;&nbsp;&nbsp;The instance ID.<br>Shorthand Syntax:<br>`InstanceId=string ...`<br>JSON Syntax:<br>`[ { "InstanceId": "string" } ... ]` |

### instance-in-service

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--load-balancer-name` | string | yes | The name of the load balancer. |
| `--instances` | list | no | The IDs of the instances.<br>(structure)<br>&nbsp;&nbsp;The ID of an EC2 instance.<br>&nbsp;&nbsp;InstanceId -> (string)<br>&nbsp;&nbsp;&nbsp;&nbsp;The instance ID.<br>Shorthand Syntax:<br>`InstanceId=string ...`<br>JSON Syntax:<br>`[ { "InstanceId": "string" } ... ]` |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/elb/wait/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/elb/wait/index.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/elb/wait/any-instance-in-service.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/elb/wait/any-instance-in-service.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/elb/wait/instance-deregistered.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/elb/wait/instance-deregistered.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/elb/wait/instance-in-service.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/elb/wait/instance-in-service.md; retrieved 2026-12-02)
- Generated from the AWS CLI v2 command reference pages above: descriptions, synopses, options, examples and output are copied verbatim. The Global Options section, the shared `--cli-input-json` / `--cli-input-yaml` and `--generate-cli-skeleton` options and the shared note at the top of each Examples section are omitted because they are the same on every command page.
- Cross-checked against the waiter definitions of botocore 1.44.15 (`botocore/data/elb/2012-06-01/waiters-2.json`): waiter names, polling interval, maximum attempts and polled operation.

## Related

- [cli-waiters](./README.md)
