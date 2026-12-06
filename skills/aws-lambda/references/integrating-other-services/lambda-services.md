---
source: https://docs.aws.amazon.com/lambda/latest/dg/lambda-services.html
---

# Invoking Lambda with events from other AWS services

## Signature / Usage

Some AWS services can directly invoke Lambda Event Functions using *triggers*. These services push events to Lambda, and the function is invoked immediately when the specified event occurs. Triggers are suitable for discrete events and real-time processing. When you [create a trigger using the Lambda console](https://docs.aws.amazon.com/lambda/latest/dg/lambda-services.html#lambda-invocation-trigger), the console interacts with the corresponding AWS service to configure the event notification on that service. The trigger is actually stored and managed by the service that generates the events, not by Lambda.

The events are data structured in JSON format. The JSON structure varies depending on the service that generates it and the event type, but they all contain the data that the function needs to process the event.

In addition to event-driven invocations, you can use Lambda with [Amazon EC2](https://docs.aws.amazon.com/lambda/latest/dg/services-ec2.html), [self-managed Apache Kafka](https://docs.aws.amazon.com/lambda/latest/dg/with-kafka-esm.html), and [Kubernetes](https://docs.aws.amazon.com/lambda/latest/dg/with-kubernetes.html).

An Event Function can have multiple triggers. Each trigger acts as a client invoking your function independently, and each event that Lambda passes to your function has data from only one trigger. Lambda converts the event document into an object and passes it to your function handler.

Depending on the service, the event-driven invocation can be [synchronous](https://docs.aws.amazon.com/lambda/latest/dg/invocation-sync.html) or [asynchronous](https://docs.aws.amazon.com/lambda/latest/dg/invocation-async.html).
- For synchronous invocation, the service that generates the event waits for the response from your function. That service defines the data that the function needs to return in the response. The service controls the error strategy, such as whether to retry on errors.
- For asynchronous invocation, Lambda queues the event before passing it to your function. When Lambda queues the event, it immediately sends a success response to the service that generated the event. After the function processes the event, Lambda doesn't return a response to the event-generating service.

### Creating a trigger

The easiest way to create a trigger is to use the Lambda console. When you create a trigger using the console, Lambda automatically adds the required permissions to the Event Function's [resource-based policy](https://docs.aws.amazon.com/lambda/latest/dg/access-control-resource-based.html).

**To create a trigger using the Lambda console**

1. Open the [Event Functions page](https://console.aws.amazon.com/lambda/home#/functions) of the Lambda console.

1. Select the function you want to create a trigger for.

1. In the **Function overview** pane, choose **Add trigger**.

1. Select the AWS service you want to invoke your function.

1. Fill out the options in the **Trigger configuration** pane and choose **Add**. Depending on the AWS service you choose to invoke your function, the trigger configuration options are different.

### Response timeouts for synchronous callers

An Event Function can run for up to 30 minutes. When a service invokes your function synchronously, the service might stop waiting for the response before your function finishes. Your function keeps running until it returns or reaches its timeout, and you're charged for that duration. The following table shows how long some services wait for a response.

| Caller | How long the caller waits |
| --- | --- |
| [Amazon API Gateway](https://docs.aws.amazon.com/lambda/latest/dg/services-apigateway.html) REST APIs | 29 seconds by default (integration timeout) |
| [Amazon API Gateway](https://docs.aws.amazon.com/lambda/latest/dg/services-apigateway.html) HTTP APIs | 30 seconds (maximum integration timeout) |
| [Amazon Cognito user pool triggers](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-working-with-lambda-triggers.html) | 5 seconds |
| [AWS Step Functions](https://docs.aws.amazon.com/lambda/latest/dg/with-step-functions.html) | Until the function returns |
| [Lambda function URLs](https://docs.aws.amazon.com/lambda/latest/dg/urls-configuration.html) | Until the function returns |

### Services that can invoke Lambda Event Functions

The following table lists services that can invoke Lambda Event Functions.

| Service | Method of invocation |
| --- | --- |
| [Amazon Managed Streaming for Apache Kafka](https://docs.aws.amazon.com/lambda/latest/dg/with-msk.html) | [Event source mapping](https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventsourcemapping.html) |
| [Self-managed Apache Kafka](https://docs.aws.amazon.com/lambda/latest/dg/with-kafka.html) | [Event source mapping](https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventsourcemapping.html) |
| [Amazon API Gateway](https://docs.aws.amazon.com/lambda/latest/dg/services-apigateway.html) | Event-driven; synchronous invocation |
| [AWS CloudFormation](https://docs.aws.amazon.com/lambda/latest/dg/services-cloudformation.html) | Event-driven; asynchronous invocation |
| [Amazon CloudWatch Logs](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/SubscriptionFilters.html#LambdaFunctionExample) | Event-driven; asynchronous invocation |
| [AWS CodeCommit](https://docs.aws.amazon.com/codecommit/latest/userguide/how-to-notify-lambda-cc.html) | Event-driven; asynchronous invocation |
| [AWS CodePipeline](https://docs.aws.amazon.com/codepipeline/latest/userguide/actions-invoke-lambda-function.html) | Event-driven; asynchronous invocation |
| [Amazon Cognito](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-events.html) | Event-driven; synchronous invocation |
| [AWS Config](https://docs.aws.amazon.com/lambda/latest/dg/governance-config.html) | Event-driven; asynchronous invocation |
| [Connect Customer](https://docs.aws.amazon.com/connect/latest/adminguide/connect-lambda-functions.html) | Event-driven; synchronous invocation |
| [Amazon DocumentDB](https://docs.aws.amazon.com/lambda/latest/dg/with-documentdb.html) | [Event source mapping](https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventsourcemapping.html) |
| [Amazon DynamoDB](https://docs.aws.amazon.com/lambda/latest/dg/with-ddb.html) | [Event source mapping](https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventsourcemapping.html) |
| [Elastic Load Balancing (Application Load Balancer)](https://docs.aws.amazon.com/lambda/latest/dg/services-alb.html) | Event-driven; synchronous invocation |
| [EventBridge](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-what-is.html) | Event-driven; asynchronous invocation (event buses and rules), synchronous or asynchronous invocation (pipes) |
| [Amazon EventBridge Scheduler](https://docs.aws.amazon.com/lambda/latest/dg/with-eventbridge-scheduler.html) | Event-driven (time based); asynchronous invocation |
| [AWS IoT](https://docs.aws.amazon.com/lambda/latest/dg/services-iot.html) | Event-driven; asynchronous invocation |
| [Amazon Kinesis](https://docs.aws.amazon.com/lambda/latest/dg/with-kinesis.html) | [Event source mapping](https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventsourcemapping.html) |
| [Amazon Data Firehose](https://docs.aws.amazon.com/firehose/latest/dev/data-transformation.html) | Event-driven; synchronous invocation |
| [Amazon Lex](https://docs.aws.amazon.com/lexv2/latest/dg/lambda.html) | Event-driven; synchronous invocation |
| [Amazon MQ](https://docs.aws.amazon.com/lambda/latest/dg/with-mq.html) | [Event source mapping](https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventsourcemapping.html) |
| [Amazon Simple Email Service](https://docs.aws.amazon.com/ses/latest/dg/receiving-email-action-lambda.html) | Event-driven; asynchronous invocation |
| [Amazon Simple Notification Service](https://docs.aws.amazon.com/lambda/latest/dg/with-sns.html) | Event-driven; asynchronous invocation |
| [Amazon Simple Queue Service](https://docs.aws.amazon.com/lambda/latest/dg/with-sqs.html) | [Event source mapping](https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventsourcemapping.html) |
| [Amazon Simple Storage Service (Amazon S3)](https://docs.aws.amazon.com/lambda/latest/dg/with-s3.html) | Event-driven; asynchronous invocation |
| [Amazon Simple Storage Service Batch](https://docs.aws.amazon.com/lambda/latest/dg/services-s3-batch.html) | Event-driven; synchronous invocation |
| [Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/rotate-secrets_lambda.html) | Secret rotation |
| [AWS Step Functions](https://docs.aws.amazon.com/step-functions/latest/dg/connect-lambda.html) | Event-driven; synchronous or asynchronous invocation |
| [Amazon VPC Lattice](https://docs.aws.amazon.com/vpc-lattice/latest/ug/lambda-functions.html) | Event-driven; synchronous invocation |

Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/with-msk.html

```json
{
   "eventSource":"aws:kafka",
   "eventSourceArn":"arn:aws:kafka:us-east-1:123456789012:cluster/vpc-2priv-2pub/751d2973-a626-431c-9d4e-d7975eb44dd7-2",
   "bootstrapServers":"b-2.demo-cluster-1.a1bcde.c1.kafka.us-east-1.amazonaws.com:9092,b-1.demo-cluster-1.a1bcde.c1.kafka.us-east-1.amazonaws.com:9092",
   "records":{
      "mytopic-0":[
         {
            "topic":"mytopic",
            "partition":0,
            "offset":15,
            "timestamp":1545084650987,
            "timestampType":"CREATE_TIME",
            "key":"abcDEFghiJKLmnoPQRstuVWXyz1234==",
            "value":"SGVsbG8sIHRoaXMgaXMgYSB0ZXN0Lg==",
            "headers":[
               {
                  "headerKey":[
                     104,
                     101,
                     97,
                     100,
                     101,
                     114,
                     86,
                     97,
                     108,
                     117,
                     101
                  ]
               }
            ]
         }
      ]
   }
}
```

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/lambda-services.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/lambda-services.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/with-msk.html (retrieved 2026-12-02): the source page has no code, so the example event that a Kafka (Amazon MSK) event source mapping passes to the function is shown here, because the page lists Amazon MSK and self-managed Apache Kafka among the services that invoke Lambda through an event source mapping.
- Mechanical change (MD051): the in-page fragment links (`#lambda-invocation-trigger`) were made absolute URLs of this page (https://docs.aws.amazon.com/lambda/latest/dg/lambda-services.html#<fragment>); the wording is unchanged.

## Related

- [integrating-other-services](./README.md)
