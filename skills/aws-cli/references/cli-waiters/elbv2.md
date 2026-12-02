---
source: https://docs.aws.amazon.com/cli/latest/reference/elbv2/wait/index.html
---

# aws elbv2 wait

## Signature / Usage

Wait until a particular condition is satisfied. Each subcommand polls an API until the listed requirement is met.

### load-balancer-available

Wait until JMESPath query LoadBalancers[].State.Code returns active for all elements when polling with `describe-load-balancers`. It will poll every 15 seconds until a successful state has been reached. This will exit with a return code of 255 after 40 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/elasticloadbalancingv2-2015-12-01/DescribeLoadBalancers)

`load-balancer-available` is a paginated operation. Multiple API calls may be issued in order to retrieve the entire data set of results. You can disable pagination by providing the `--no-paginate` argument.
When using `--output text` and the `--query` argument on a paginated response, the `--query` argument must extract data from the results of the following query expressions: `LoadBalancers`

#### Synopsis

```
  load-balancer-available
[--load-balancer-arns <value>]
[--names <value>]
[--page-size <value>]
[--starting-token <value>]
[--max-items <value>]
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

**To pause running until a load balancer is available**

The following `wait load-balancer-available` example pauses and resumes running only after it confirms that the specified load balancer is available.

```bash
aws elbv2 wait load-balancer-available \
    --load-balancer-arns arn:aws:elasticloadbalancing:us-west-2:123456789012:loadbalancer/app/my-load-balancer/50dc6c495c0c9188
```

This command produces no output.

For more information, see [Create an Application Load Balancer](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/create-application-load-balancer.html) in the *Application Load Balancers Guide*.

#### Output

None

### load-balancer-exists

Wait until 200 response is received when polling with `describe-load-balancers`. It will poll every 15 seconds until a successful state has been reached. This will exit with a return code of 255 after 40 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/elasticloadbalancingv2-2015-12-01/DescribeLoadBalancers)

`load-balancer-exists` is a paginated operation. Multiple API calls may be issued in order to retrieve the entire data set of results. You can disable pagination by providing the `--no-paginate` argument.
When using `--output text` and the `--query` argument on a paginated response, the `--query` argument must extract data from the results of the following query expressions: `LoadBalancers`

#### Synopsis

```
  load-balancer-exists
[--load-balancer-arns <value>]
[--names <value>]
[--page-size <value>]
[--starting-token <value>]
[--max-items <value>]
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

**To pause running until a load balancer exists**

The following `wait load-balancer-exists` example pauses and resumes running only after it confirms that the specified load balancer exists.

```bash
aws elbv2 wait load-balancer-exists \
    --load-balancer-arns arn:aws:elasticloadbalancing:us-west-2:123456789012:loadbalancer/app/my-load-balancer/50dc6c495c0c9188
```

This command produces no output.

For more information, see [Application Load Balancers](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/application-load-balancers.html) in the *Application Load Balancers User Guide*.

#### Output

None

### load-balancers-deleted

Wait until LoadBalancerNotFound is thrown when polling with `describe-load-balancers`. It will poll every 15 seconds until a successful state has been reached. This will exit with a return code of 255 after 40 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/elasticloadbalancingv2-2015-12-01/DescribeLoadBalancers)

`load-balancers-deleted` is a paginated operation. Multiple API calls may be issued in order to retrieve the entire data set of results. You can disable pagination by providing the `--no-paginate` argument.
When using `--output text` and the `--query` argument on a paginated response, the `--query` argument must extract data from the results of the following query expressions: `LoadBalancers`

#### Synopsis

```
  load-balancers-deleted
[--load-balancer-arns <value>]
[--names <value>]
[--page-size <value>]
[--starting-token <value>]
[--max-items <value>]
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

**To pause running until a load balancer is deleted**

The following `wait load-balancers-deleted` example pauses and resumes running only after it confirms that the specified load balancer is deleted.

```bash
aws elbv2 wait load-balancers-deleted \
    --load-balancer-arns arn:aws:elasticloadbalancing:us-west-2:123456789012:loadbalancer/app/my-load-balancer/50dc6c495c0c9188
```

This command produces no output.

For more information, see [Delete an Application Load Balancer](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/load-balancer-delete.html) in the *Application Load Balancers User Guide*.

#### Output

None

### target-deregistered

Wait until InvalidTarget is thrown when polling with `describe-target-health`. It will poll every 15 seconds until a successful state has been reached. This will exit with a return code of 255 after 40 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/elasticloadbalancingv2-2015-12-01/DescribeTargetHealth)

#### Synopsis

```
  target-deregistered
--target-group-arn <value>
[--targets <value>]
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

**To pause running until a target is deregistered**

The following `wait target-deregistered` example pauses and resumes running only after it confirms that the specified target is deregistered.

```bash
aws elbv2 wait target-deregistered \
    --target-group-arn arn:aws:elasticloadbalancing:us-west-2:123456789012:targetgroup/my-targets/73e2d6bc24d8a067 \
    --targets Id=i-1234567890abcdef0,Port=80
```

This command produces no output.

For more information, see [Register targets with your Application Load Balancer target group](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/target-group-register-targets.html) in the *Application Load Balancers User Guide*.

#### Output

None

### target-in-service

Wait until JMESPath query TargetHealthDescriptions[].TargetHealth.State returns healthy for all elements when polling with `describe-target-health`. It will poll every 15 seconds until a successful state has been reached. This will exit with a return code of 255 after 40 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/elasticloadbalancingv2-2015-12-01/DescribeTargetHealth)

#### Synopsis

```
  target-in-service
--target-group-arn <value>
[--targets <value>]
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

**To pause running until a registered target is in service**

The following `wait target-in-service` example pauses and resumes running only after it confirms that the specified target is in service.

```bash
aws elbv2 wait target-in-service \
    --target-group-arn arn:aws:elasticloadbalancing:us-west-2:123456789012:targetgroup/my-targets/73e2d6bc24d8a067 \
    --targets Id=i-1234567890abcdef0,Port=80
```

This command produces no output.

For more information, see [Health checks for Application Load Balancer target groups](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/target-group-health-checks.html) in the *Application Load Balancers User Guide*.

#### Output

None

## Options / Props

### load-balancer-available

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--load-balancer-arns` | list | no | The Amazon Resource Names (ARN) of the load balancers. You can specify up to 20 load balancers in a single call.<br>(string)<br>Syntax:<br>`"string" "string" ...` |
| `--names` | list | no | The names of the load balancers.<br>(string)<br>Syntax:<br>`"string" "string" ...` |
| `--page-size` | integer | no | The size of each page to get in the AWS service call. This does not affect the number of items returned in the command’s output. Setting a smaller page size results in more calls to the AWS service, retrieving fewer items in each call. This can help prevent the AWS service calls from timing out.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* .<br>Constraints:<br>- min: `1`<br>- max: `400` |
| `--starting-token` | string | no | A token to specify where to start paginating. This is the `NextToken` from a previously truncated response.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--max-items` | integer | no | The total number of items to return in the command’s output. If the total number of items available is more than the value specified, a `NextToken` is provided in the command’s output. To resume pagination, provide the `NextToken` value in the `starting-token` argument of a subsequent command. **Do not** use the `NextToken` response element directly outside of the AWS CLI.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |

### load-balancer-exists

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--load-balancer-arns` | list | no | The Amazon Resource Names (ARN) of the load balancers. You can specify up to 20 load balancers in a single call.<br>(string)<br>Syntax:<br>`"string" "string" ...` |
| `--names` | list | no | The names of the load balancers.<br>(string)<br>Syntax:<br>`"string" "string" ...` |
| `--page-size` | integer | no | The size of each page to get in the AWS service call. This does not affect the number of items returned in the command’s output. Setting a smaller page size results in more calls to the AWS service, retrieving fewer items in each call. This can help prevent the AWS service calls from timing out.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* .<br>Constraints:<br>- min: `1`<br>- max: `400` |
| `--starting-token` | string | no | A token to specify where to start paginating. This is the `NextToken` from a previously truncated response.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--max-items` | integer | no | The total number of items to return in the command’s output. If the total number of items available is more than the value specified, a `NextToken` is provided in the command’s output. To resume pagination, provide the `NextToken` value in the `starting-token` argument of a subsequent command. **Do not** use the `NextToken` response element directly outside of the AWS CLI.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |

### load-balancers-deleted

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--load-balancer-arns` | list | no | The Amazon Resource Names (ARN) of the load balancers. You can specify up to 20 load balancers in a single call.<br>(string)<br>Syntax:<br>`"string" "string" ...` |
| `--names` | list | no | The names of the load balancers.<br>(string)<br>Syntax:<br>`"string" "string" ...` |
| `--page-size` | integer | no | The size of each page to get in the AWS service call. This does not affect the number of items returned in the command’s output. Setting a smaller page size results in more calls to the AWS service, retrieving fewer items in each call. This can help prevent the AWS service calls from timing out.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* .<br>Constraints:<br>- min: `1`<br>- max: `400` |
| `--starting-token` | string | no | A token to specify where to start paginating. This is the `NextToken` from a previously truncated response.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--max-items` | integer | no | The total number of items to return in the command’s output. If the total number of items available is more than the value specified, a `NextToken` is provided in the command’s output. To resume pagination, provide the `NextToken` value in the `starting-token` argument of a subsequent command. **Do not** use the `NextToken` response element directly outside of the AWS CLI.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |

### target-deregistered

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--target-group-arn` | string | yes | The Amazon Resource Name (ARN) of the target group. |
| `--targets` | list | no | The targets.<br>(structure)<br>&nbsp;&nbsp;Information about a target.<br>&nbsp;&nbsp;Id -> (string) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;The ID of the target. If the target type of the target group is `instance` , specify an instance ID. If the target type is `ip` , specify an IP address. If the target type is `lambda` , specify the ARN of the Lambda function. If the target type is `alb` , specify the ARN of the Application Load Balancer target.<br>&nbsp;&nbsp;Port -> (integer)<br>&nbsp;&nbsp;&nbsp;&nbsp;The port on which the target is listening. If the target group protocol is GENEVE, the supported port is 6081. If the target type is `alb` , the targeted Application Load Balancer must have at least one listener whose port matches the target group port. This parameter is not used if the target is a Lambda function.<br>&nbsp;&nbsp;&nbsp;&nbsp;Constraints:<br>&nbsp;&nbsp;&nbsp;&nbsp;- min: `1`<br>&nbsp;&nbsp;&nbsp;&nbsp;- max: `65535`<br>&nbsp;&nbsp;AvailabilityZone -> (string)<br>&nbsp;&nbsp;&nbsp;&nbsp;An Availability Zone or `all` . This determines whether the target receives traffic from the load balancer nodes in the specified Availability Zone or from all enabled Availability Zones for the load balancer.<br>&nbsp;&nbsp;&nbsp;&nbsp;For Application Load Balancer target groups, the specified Availability Zone value is only applicable when cross-zone load balancing is off. Otherwise the parameter is ignored and treated as `all` .<br>&nbsp;&nbsp;&nbsp;&nbsp;This parameter is not supported if the target type of the target group is `instance` or `alb` .<br>&nbsp;&nbsp;&nbsp;&nbsp;If the target type is `ip` and the IP address is in a subnet of the VPC for the target group, the Availability Zone is automatically detected and this parameter is optional. If the IP address is outside the VPC, this parameter is required.<br>&nbsp;&nbsp;&nbsp;&nbsp;For Application Load Balancer target groups with cross-zone load balancing off, if the target type is `ip` and the IP address is outside of the VPC for the target group, this should be an Availability Zone inside the VPC for the target group.<br>&nbsp;&nbsp;&nbsp;&nbsp;If the target type is `lambda` , this parameter is optional and the only supported value is `all` .<br>&nbsp;&nbsp;QuicServerId -> (string)<br>&nbsp;&nbsp;&nbsp;&nbsp;The server ID for the targets. This value is required if the protocol is `QUIC` or `TCP_QUIC` and can’t be used with other protocols.<br>&nbsp;&nbsp;&nbsp;&nbsp;The ID consists of the `0x` prefix followed by 16 hexadecimal characters. Any letters must be lowercase. The value must be unique at the listener level. You can’t modify the server ID for a registered target. You must deregister the target and then provide a new server ID when you register the target again.<br>&nbsp;&nbsp;&nbsp;&nbsp;Constraints:<br>&nbsp;&nbsp;&nbsp;&nbsp;- min: `1`<br>&nbsp;&nbsp;&nbsp;&nbsp;- max: `256`<br>Shorthand Syntax:<br>`Id=string,Port=integer,AvailabilityZone=string,QuicServerId=string ...`<br>JSON Syntax:<br>`[ { "Id": "string", "Port": integer, "AvailabilityZone": "string", "QuicServerId": "string" } ... ]` |
| `--include` | list | no | Used to include anomaly detection information.<br>(string)<br>Possible values:<br>- `AnomalyDetection`<br>- `All`<br>Syntax:<br>`"string" "string" ...` |

### target-in-service

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--target-group-arn` | string | yes | The Amazon Resource Name (ARN) of the target group. |
| `--targets` | list | no | The targets.<br>(structure)<br>&nbsp;&nbsp;Information about a target.<br>&nbsp;&nbsp;Id -> (string) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;The ID of the target. If the target type of the target group is `instance` , specify an instance ID. If the target type is `ip` , specify an IP address. If the target type is `lambda` , specify the ARN of the Lambda function. If the target type is `alb` , specify the ARN of the Application Load Balancer target.<br>&nbsp;&nbsp;Port -> (integer)<br>&nbsp;&nbsp;&nbsp;&nbsp;The port on which the target is listening. If the target group protocol is GENEVE, the supported port is 6081. If the target type is `alb` , the targeted Application Load Balancer must have at least one listener whose port matches the target group port. This parameter is not used if the target is a Lambda function.<br>&nbsp;&nbsp;&nbsp;&nbsp;Constraints:<br>&nbsp;&nbsp;&nbsp;&nbsp;- min: `1`<br>&nbsp;&nbsp;&nbsp;&nbsp;- max: `65535`<br>&nbsp;&nbsp;AvailabilityZone -> (string)<br>&nbsp;&nbsp;&nbsp;&nbsp;An Availability Zone or `all` . This determines whether the target receives traffic from the load balancer nodes in the specified Availability Zone or from all enabled Availability Zones for the load balancer.<br>&nbsp;&nbsp;&nbsp;&nbsp;For Application Load Balancer target groups, the specified Availability Zone value is only applicable when cross-zone load balancing is off. Otherwise the parameter is ignored and treated as `all` .<br>&nbsp;&nbsp;&nbsp;&nbsp;This parameter is not supported if the target type of the target group is `instance` or `alb` .<br>&nbsp;&nbsp;&nbsp;&nbsp;If the target type is `ip` and the IP address is in a subnet of the VPC for the target group, the Availability Zone is automatically detected and this parameter is optional. If the IP address is outside the VPC, this parameter is required.<br>&nbsp;&nbsp;&nbsp;&nbsp;For Application Load Balancer target groups with cross-zone load balancing off, if the target type is `ip` and the IP address is outside of the VPC for the target group, this should be an Availability Zone inside the VPC for the target group.<br>&nbsp;&nbsp;&nbsp;&nbsp;If the target type is `lambda` , this parameter is optional and the only supported value is `all` .<br>&nbsp;&nbsp;QuicServerId -> (string)<br>&nbsp;&nbsp;&nbsp;&nbsp;The server ID for the targets. This value is required if the protocol is `QUIC` or `TCP_QUIC` and can’t be used with other protocols.<br>&nbsp;&nbsp;&nbsp;&nbsp;The ID consists of the `0x` prefix followed by 16 hexadecimal characters. Any letters must be lowercase. The value must be unique at the listener level. You can’t modify the server ID for a registered target. You must deregister the target and then provide a new server ID when you register the target again.<br>&nbsp;&nbsp;&nbsp;&nbsp;Constraints:<br>&nbsp;&nbsp;&nbsp;&nbsp;- min: `1`<br>&nbsp;&nbsp;&nbsp;&nbsp;- max: `256`<br>Shorthand Syntax:<br>`Id=string,Port=integer,AvailabilityZone=string,QuicServerId=string ...`<br>JSON Syntax:<br>`[ { "Id": "string", "Port": integer, "AvailabilityZone": "string", "QuicServerId": "string" } ... ]` |
| `--include` | list | no | Used to include anomaly detection information.<br>(string)<br>Possible values:<br>- `AnomalyDetection`<br>- `All`<br>Syntax:<br>`"string" "string" ...` |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/elbv2/wait/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/elbv2/wait/index.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/elbv2/wait/load-balancer-available.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/elbv2/wait/load-balancer-available.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/elbv2/wait/load-balancer-exists.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/elbv2/wait/load-balancer-exists.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/elbv2/wait/load-balancers-deleted.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/elbv2/wait/load-balancers-deleted.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/elbv2/wait/target-deregistered.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/elbv2/wait/target-deregistered.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/elbv2/wait/target-in-service.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/elbv2/wait/target-in-service.md; retrieved 2026-12-02)
- Generated from the AWS CLI v2 command reference pages above: descriptions, synopses, options, examples and output are copied verbatim. The Global Options section, the shared `--cli-input-json` / `--cli-input-yaml` and `--generate-cli-skeleton` options and the shared note at the top of each Examples section are omitted because they are the same on every command page.
- Cross-checked against the waiter definitions of botocore 1.44.15 (`botocore/data/elbv2/2015-12-01/waiters-2.json`): waiter names, polling interval, maximum attempts and polled operation.

## Related

- [cli-waiters](./README.md)
