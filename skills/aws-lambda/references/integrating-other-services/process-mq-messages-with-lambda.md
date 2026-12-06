---
source: https://docs.aws.amazon.com/lambda/latest/dg/process-mq-messages-with-lambda.html
---

# Configuring Amazon MQ event source for Lambda

## Signature / Usage

### Configure network security

To give Lambda full access to Amazon MQ through your event source mapping, either your broker must use a public endpoint (public IP address), or you must provide access to the Amazon VPC you created the broker in.

When you use Amazon MQ with Lambda, create [AWS PrivateLink VPC endpoints](https://docs.aws.amazon.com/vpc/latest/privatelink/create-interface-endpoint.html) that provide your Event Function access to the resources in your Amazon VPC.

> [!NOTE]
> AWS PrivateLink VPC endpoints are required for functions with event source mappings that use the default (on-demand) mode for event pollers.

Create an endpoint to provide access to the following resources:
- Lambda — Create an endpoint for the Lambda service principal.
- AWS STS — Create an endpoint for the AWS STS in order for a service principal to assume a role on your behalf.
- Secrets Manager — If your broker uses Secrets Manager to store credentials, create an endpoint for Secrets Manager.

Alternatively, configure a NAT gateway on each public subnet in the Amazon VPC. For more information, see [Enable internet access for VPC-connected Lambda Event Functions](https://docs.aws.amazon.com/lambda/latest/dg/configuration-vpc-internet.html).

When you create an event source mapping for Amazon MQ, Lambda checks whether Elastic Network Interfaces (ENIs) are already present for the subnets and security groups configured for your Amazon VPC. If Lambda finds existing ENIs, it attempts to re-use them. Otherwise, Lambda creates new ENIs to connect to the event source and invoke your function.

> [!NOTE]
> Lambda Event Functions always run inside VPCs owned by the Lambda service. Your function's VPC configuration does not affect the event source mapping. Only the networking configuration of the event source's determines how Lambda connects to your event source.

Configure the security groups for the Amazon VPC containing your broker. By default, Amazon MQ uses the following ports: `61617` (Amazon MQ for ActiveMQ), and `5671` (Amazon MQ for RabbitMQ).
- Inbound rules – Allow all traffic on the default broker port for the security group associated with your event source. Alternatively, you can use a self-referencing security group rule to allow access from instances within the same security group.
- Outbound rules – Allow all traffic on port `443` for external destinations if your function needs to communicate with AWS services. Alternatively, you can also use a self-referencing security group rule to limit access to the broker if you don't need to communicate with other AWS services.
- Amazon VPC endpoint inbound rules — If you are using an Amazon VPC endpoint, the security group associated with your Amazon VPC endpoint must allow inbound traffic on port `443` from the broker security group.

If your broker uses authentication, you can also restrict the endpoint policy for the Secrets Manager endpoint. To call the Secrets Manager API, Lambda uses your function role, not the Lambda service principal.

**Example VPC endpoint policy — Secrets Manager endpoint**

Adapted (not in the official docs): the ARNs are corrected to `arn:aws:iam::...` and `arn:aws:secretsmanager:...` (the source has an extra colon after `aws`).

```JSON
{
      "Statement": [
          {
              "Action": "secretsmanager:GetSecretValue",
              "Effect": "Allow",
              "Principal": {
                  "AWS": [
                      "arn:aws:iam::123456789012:role/{{my-role}}"
                  ]
              },
              "Resource": "arn:aws:secretsmanager:{{us-west-2}}:123456789012:secret:{{my-secret}}"
          }
      ]
  }
```

When you use Amazon VPC endpoints, AWS routes your API calls to invoke your function using the endpoint's Elastic Network Interface (ENI). The Lambda service principal needs to call `lambda:InvokeFunction` on any roles and functions that use those ENIs.

By default, Amazon VPC endpoints have open IAM policies that allow broad access to resources. Best practice is to restrict these policies to perform the needed actions using that endpoint. To ensure that your event source mapping is able to invoke your Lambda Event Function, the VPC endpoint policy must allow the Lambda service principal to call `sts:AssumeRole` and `lambda:InvokeFunction`. Restricting your VPC endpoint policies to allow only API calls originating within your organization prevents the event source mapping from functioning properly, so `"Resource": "*"` is required in these policies.

The following example VPC endpoint policies show how to grant the required access to the Lambda service principal for the AWS STS and Lambda endpoints.

**Example VPC Endpoint policy — AWS STS endpoint**

```JSON
{
      "Statement": [
          {
              "Action": "sts:AssumeRole",
              "Effect": "Allow",
              "Principal": {
                  "Service": [
                      "lambda.amazonaws.com"
                  ]
              },
              "Resource": "*"
          }
      ]
    }
```

**Example VPC Endpoint policy — Lambda endpoint**

```JSON
{
      "Statement": [
          {
              "Action": "lambda:InvokeFunction",
              "Effect": "Allow",
              "Principal": {
                  "Service": [
                      "lambda.amazonaws.com"
                  ]
              },
              "Resource": "*"
          }
      ]
  }
```

### Create the event source mapping

Create an [event source mapping](https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventsourcemapping.html) to tell Lambda to send records from an Amazon MQ broker to a Lambda Event Function. You can create multiple event source mappings to process the same data with multiple functions, or to process items from multiple sources with a single function.

To configure your function to read from Amazon MQ, add the required permissions and create an **MQ** trigger in the Lambda console.

To read records from an Amazon MQ broker, your Lambda Event Function needs the following permissions. You grant Lambda permission to interact with your Amazon MQ broker and its underlying resouces by adding permission statements to your function [execution role](https://docs.aws.amazon.com/lambda/latest/dg/lambda-intro-execution-role.html):
- [mq:DescribeBroker](https://docs.aws.amazon.com/amazon-mq/latest/api-reference/brokers-broker-id.html#brokers-broker-id-http-methods)
- [secretsmanager:GetSecretValue](https://docs.aws.amazon.com/secretsmanager/latest/apireference/API_GetSecretValue.html)
- [ec2:CreateNetworkInterface](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateNetworkInterface.html)
- [ec2:DeleteNetworkInterface](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DeleteNetworkInterface.html)
- [ec2:DescribeNetworkInterfaces](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DescribeNetworkInterfaces.html)
- [ec2:DescribeSecurityGroups](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DescribeSecurityGroups.html)
- [ec2:DescribeSubnets](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DescribeSubnets.html)
- [ec2:DescribeVpcs](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DescribeVpcs.html)
- [logs:CreateLogGroup](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_CreateLogGroup.html)
- [logs:CreateLogStream](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_CreateLogStream.html)
- [logs:PutLogEvents](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_PutLogEvents.html)

> [!NOTE]
> When using an encrypted customer managed key, add the [`kms:Decrypt`](https://docs.aws.amazon.com/kms/latest/APIReference/API_Decrypt.html) permission as well.

**To add permissions and create a trigger**

1. Open the [Event Functions page](https://console.aws.amazon.com/lambda/home#/functions) of the Lambda console.

1. Choose the name of a function.

1. Choose the **Configuration** tab, and then choose **Permissions**.

1. Under **Role name**, choose the link to your execution role. This link opens the role in the IAM console.

1. Choose **Add permissions**, and then choose **Create inline policy**.

1. In the **Policy editor**, choose **JSON**. Enter the following policy. Your function needs these permissions to read from an Amazon MQ broker.

#### JSON

Adapted (not in the official docs): `mq:DescribeBroker` and `secretsmanager:GetSecretValue` are moved to separate statements scoped to your broker and secret ARNs instead of `"Resource": "*"`.

   ```json
   {
       "Version":"2012-10-17",
       "Statement": [
         {
           "Effect": "Allow",
           "Action": "mq:DescribeBroker",
           "Resource": "arn:aws:mq:{{us-west-2}}:{{123456789012}}:broker:{{my-broker}}:{{broker-id}}"
         },
         {
           "Effect": "Allow",
           "Action": "secretsmanager:GetSecretValue",
           "Resource": "arn:aws:secretsmanager:{{us-west-2}}:{{123456789012}}:secret:{{my-secret}}-??????"
         },
         {
           "Effect": "Allow",
           "Action": [
             "ec2:CreateNetworkInterface",
             "ec2:DeleteNetworkInterface",
             "ec2:DescribeNetworkInterfaces",
             "ec2:DescribeSecurityGroups",
             "ec2:DescribeSubnets",
             "ec2:DescribeVpcs",
             "logs:CreateLogGroup",
             "logs:CreateLogStream",
             "logs:PutLogEvents"
           ],
           "Resource": "*"
         }
       ]
     }
   ```

> [!NOTE]
> When using an encrypted customer managed key, you must also add the `kms:Decrypt` permission.

1. Choose **Next**. Enter a policy name and then choose **Create policy**.

1. Go back to your function in the Lambda console. Under **Function overview**, choose **Add trigger**.

1. Choose the **MQ** trigger type.

1. Configure the required options, and then choose **Add**.

Lambda supports the following options for Amazon MQ event sources:
- **MQ broker** – Select an Amazon MQ broker.
- **Batch size** – Set the maximum number of messages to retrieve in a single batch.
- **Queue name** – Enter the Amazon MQ queue to consume.
- **Source access configuration** – Enter virtual host information and the Secrets Manager secret that stores your broker credentials.
- **Enable trigger** – Disable the trigger to stop processing records.

To enable or disable the trigger (or delete it), choose the **MQ** trigger in the designer. To reconfigure the trigger, use the event source mapping API operations.

## Options / Props

### Event source mapping parameters

All Lambda event source types share the same [CreateEventSourceMapping](https://docs.aws.amazon.com/lambda/latest/api/API_CreateEventSourceMapping.html) and [UpdateEventSourceMapping](https://docs.aws.amazon.com/lambda/latest/api/API_UpdateEventSourceMapping.html) API operations. However, only some of the parameters apply to Amazon MQ and RabbitMQ.

| Parameter | Required | Default | Notes |
| --- | --- | --- | --- |
| BatchSize | N | 100 | Maximum: 10,000 |
| Enabled | N | true | none |
| FunctionName | Y | N/A  | none |
| FilterCriteria | N | N/A  | [Control which events Lambda sends to your Event Function](https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventfiltering.html) |
| MaximumBatchingWindowInSeconds | N | 500 ms | [Batching behavior](https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventsourcemapping.html#invocation-eventsourcemapping-batching) |
| Queues | N | N/A | The name of the Amazon MQ broker destination queue to consume. |
| SourceAccessConfigurations | N | N/A  | For ActiveMQ, BASIC\_AUTH credentials. For RabbitMQ, can contain both BASIC\_AUTH credentials and VIRTUAL\_HOST information. |

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/process-mq-messages-with-lambda.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/process-mq-messages-with-lambda.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Source: https://docs.aws.amazon.com/lambda/latest/dg/services-mq-params.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/services-mq-params.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20): merged as "Event source mapping parameters" (decision 2026-12-02).
- Corrected from the official docs: the source adds that provisioned mode removes the need for AWS PrivateLink VPC endpoints, but provisioned mode applies only to Amazon SQS, Amazon MSK and self-managed Apache Kafka event sources (see `invocation-eventsourcemapping.md`), not to Amazon MQ, so the sentence is omitted.
- Corrected from the official docs: the Secrets Manager endpoint policy example writes the ARNs as `arn:aws::iam::...` and `arn:aws::secretsmanager:...` (an extra colon after `aws`), which is not a valid ARN format; the example uses `arn:aws:iam::...` and `arn:aws:secretsmanager:...`. Replace the placeholders with the full ARNs of your own resources.
- Intentionally broad: the AWS STS and Lambda VPC endpoint policy examples use `"Resource": "*"`, which the source requires for these endpoints (the principal is limited to the Lambda service principal). The source also states that Amazon VPC endpoints have open IAM policies by default and recommends restricting them; review the endpoint policies before real use.
- Corrected from the official docs: the source says "`[kms:Decrypt](https://docs.aws.amazon.com/msk/1.0/apireference/clusters-clusterarn-bootstrap-brokers.html#clusters-clusterarn-bootstrap-brokersget)`"; the AWS KMS actions table of the Service Authorization Reference (https://docs.aws.amazon.com/service-authorization/latest/reference/list_awskeymanagementservice.html, retrieved 2026-12-06) links the `kms:Decrypt` action to the AWS KMS `Decrypt` API reference (https://docs.aws.amazon.com/kms/latest/APIReference/API_Decrypt.html), as do other pages of this guide (for example `with-msk-permissions.md` and `with-kafka-permissions.md`), while the source link points to the Amazon MSK `BootstrapBrokers` API page. The link target is corrected, and the backticks are moved inside the link text so that it renders as a linked code span as on the HTML page.
- Adapted from the official docs: the execution role example grants `mq:DescribeBroker` and `secretsmanager:GetSecretValue` with `"Resource": "*"` in the source; they are moved to separate statements scoped to the broker ARN (`arn:${Partition}:mq:${Region}:${Account}:broker:${BrokerName}:${BrokerId}`, the `brokers*` resource type of `mq:DescribeBroker` in the Service Authorization Reference, https://docs.aws.amazon.com/service-authorization/latest/reference/list_amazonmq.html, retrieved 2026-12-06) and to the secret ARN with the `-??????` wildcard for the six random characters that Secrets Manager appends (https://docs.aws.amazon.com/secretsmanager/latest/userguide/auth-and-access_iam-policies.html, retrieved 2026-12-06). Replace the placeholders with your broker and secret. The EC2 network interface and CloudWatch Logs actions keep `"Resource": "*"` as in the source.

## Related

- [integrating-other-services](./README.md)
- [with-mq](./with-mq.md)
- [with-mq-filtering](./with-mq-filtering.md)
