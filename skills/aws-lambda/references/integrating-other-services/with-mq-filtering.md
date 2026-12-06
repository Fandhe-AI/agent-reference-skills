---
source: https://docs.aws.amazon.com/lambda/latest/dg/with-mq-filtering.html
---

# Filter events from an Amazon MQ event source

## Signature / Usage

You can use event filtering to control which records from a stream or queue Lambda sends to your Event Function. For general information about how event filtering works, see [Control which events Lambda sends to your Event Function](https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventfiltering.html).

This section focuses on event filtering for Amazon MQ event sources.

> [!NOTE]
> Amazon MQ event source mappings only support filtering on the `data` key.

### Amazon MQ event filtering basics

Suppose your Amazon MQ message queue contains messages either in valid JSON format or as plain strings. An example record would look like the following, with the data converted to a Base64 encoded string in the `data` field.

#### ActiveMQ

```json
{ 
    "messageID": "ID:b-9bcfa592-423a-4942-879d-eb284b418fc8-1.mq.us-east-2.amazonaws.com-37557-1234520418293-4:1:1:1:1", 
    "messageType": "jms/text-message",
    "deliveryMode": 1,
    "replyTo": null,
    "type": null,
    "expiration": "60000",
    "priority": 1,
    "correlationId": "myJMSCoID",
    "redelivered": false,
    "destination": { 
      "physicalName": "testQueue" 
    },
    "data":"QUJDOkFBQUE=",
    "timestamp": 1598827811958,
    "brokerInTime": 1598827811958, 
    "brokerOutTime": 1598827811959, 
    "properties": {
      "index": "1",
      "doAlarm": "false",
      "myCustomProperty": "value"
    }
}
```

#### RabbitMQ

```json
{
    "basicProperties": {
        "contentType": "text/plain",
        "contentEncoding": null,
        "headers": {
            "header1": {
                "bytes": [
                  118,
                  97,
                  108,
                  117,
                  101,
                  49
                ]
            },
            "header2": {
                "bytes": [
                  118,
                  97,
                  108,
                  117,
                  101,
                  50
                ]
            },
            "numberInHeader": 10
        },
        "deliveryMode": 1,
        "priority": 34,
        "correlationId": null,
        "replyTo": null,
        "expiration": "60000",
        "messageId": null,
        "timestamp": "Jan 1, 1970, 12:33:41 AM",
        "type": null,
        "userId": "AIDACKCEVSQ6C2EXAMPLE",
        "appId": null,
        "clusterId": null,
        "bodySize": 80
        },
    "redelivered": false,
    "data": "eyJ0aW1lb3V0IjowLCJkYXRhIjoiQ1pybWYwR3c4T3Y0YnFMUXhENEUifQ=="
}
```

For both Active MQ and Rabbit MQ brokers, you can use event filtering to filter records using the `data` key. Suppose your Amazon MQ queue contains messages in the following JSON format.

```
{
    "timeout": 0,
    "IPAddress": "203.0.113.254"
}
```

To filter only those records where the `timeout` field is greater than 0, the `FilterCriteria` object would be as follows.

```
{
    "Filters": [
        {
            "Pattern": "{ \"data\" : { \"timeout\" : [ { \"numeric\": [ \">\", 0 ] } ] } }"
        }
    ]
}
```

For added clarity, here is the value of the filter's `Pattern` expanded in plain JSON.

```
{
    "data": {
        "timeout": [ { "numeric": [ ">", 0 ] } ]
        }
}
```

You can add your filter using the console, AWS CLI or an AWS SAM template.

#### Console

to add this filter using the console, follow the instructions in [Attaching filter criteria to an event source mapping (console)](https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventfiltering.html#filtering-console) and enter the following string for the **Filter criteria**.

```
{ "data" : { "timeout" : [ { "numeric": [ ">", 0 ] } ] } }
```

#### AWS CLI

To create a new event source mapping with these filter criteria using the AWS Command Line Interface (AWS CLI), run the following command.

Adapted (not in the official docs): `--queues` and `--source-access-configurations` (BASIC_AUTH secret in AWS Secrets Manager) are added because an Amazon MQ event source mapping requires them, and the `{{ }}` highlighting braces are removed.

```
aws lambda create-event-source-mapping \
    --function-name my-function \
    --event-source-arn arn:aws:mq:us-east-2:123456789012:broker:my-broker:b-8ac7cc01-5898-482d-be2f-a6b596050ea8 \
    --queues my-queue \
    --source-access-configurations Type=BASIC_AUTH,URI=arn:aws:secretsmanager:us-east-2:123456789012:secret:my-mq-secret-AbCdEf \
    --filter-criteria '{"Filters": [{"Pattern": "{ \"data\" : { \"timeout\" : [ { \"numeric\": [ \">\", 0 ] } ] } }"}]}'
```

To add these filter criteria to an existing event source mapping, run the following command.

```
aws lambda update-event-source-mapping \
    --uuid {{"a1b2c3d4-5678-90ab-cdef-11111EXAMPLE"}} \
    --filter-criteria '{"Filters": [{"Pattern": "{ \"data\" : { \"timeout\" : [ { \"numeric\": [ \">\", 0 ] } ] } }"}]}'
```

To add these filter criteria to an existing event source mapping, run the following command.

```
aws lambda update-event-source-mapping \
    --uuid {{"a1b2c3d4-5678-90ab-cdef-11111EXAMPLE"}} \
    --filter-criteria '{"Filters": [{"Pattern": "{ \"data\" : { \"timeout\" : [ { \"numeric\": [ \">\", 0 ] } ] } }"}]}'
```

#### AWS SAM

To add this filter using AWS SAM, add the following snippet to the YAML template for your event source.

```YAML
FilterCriteria:
  Filters:
    - Pattern: '{ "data" : { "timeout" : [ { "numeric": [ ">", 0 ] } ] } }'
```

With Amazon MQ, you can also filter records where the message is a plain string. Suppose you want to process only records where the message begins with "Result: ". The `FilterCriteria` object would look as follows.

```
{
    "Filters": [
        {
            "Pattern": "{ \"data\" : [ { \"prefix\": \"Result: \" } ] }"
        }
    ]
}
```

For added clarity, here is the value of the filter's `Pattern` expanded in plain JSON.

```
{
    "data": [
        {
        "prefix": "Result: "
        }
    ]
}
```

You can add your filter using the console, AWS CLI or an AWS SAM template.

#### Console

To add this filter using the console, follow the instructions in [Attaching filter criteria to an event source mapping (console)](https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventfiltering.html#filtering-console) and enter the following string for the **Filter criteria**.

```
{ "data" : [ { "prefix": "Result: " } ] }
```

#### AWS CLI

To create a new event source mapping with these filter criteria using the AWS Command Line Interface (AWS CLI), run the following command.

Adapted (not in the official docs): `--queues` and `--source-access-configurations` (BASIC_AUTH secret in AWS Secrets Manager) are added because an Amazon MQ event source mapping requires them, and the `{{ }}` highlighting braces are removed.

```
aws lambda create-event-source-mapping \
    --function-name my-function \
    --event-source-arn arn:aws:mq:us-east-2:123456789012:broker:my-broker:b-8ac7cc01-5898-482d-be2f-a6b596050ea8 \
    --queues my-queue \
    --source-access-configurations Type=BASIC_AUTH,URI=arn:aws:secretsmanager:us-east-2:123456789012:secret:my-mq-secret-AbCdEf \
    --filter-criteria '{"Filters": [{"Pattern": "{ \"data\" : [ { \"prefix\": \"Result: \" } ] }"}]}'
```

To add these filter criteria to an existing event source mapping, run the following command.

```
aws lambda update-event-source-mapping \
    --uuid {{"a1b2c3d4-5678-90ab-cdef-11111EXAMPLE"}} \
    --filter-criteria '{"Filters": [{"Pattern": "{ \"data\" : [ { \"prefix\": \"Result: \" } ] }"}]}'
```

#### AWS SAM

To add this filter using AWS SAM, add the following snippet to the YAML template for your event source.

```YAML
FilterCriteria:
  Filters:
    - Pattern: '{ "data" : [ { "prefix": "Result: " } ] }'
```

Amazon MQ messages must be UTF-8 encoded strings, either plain strings or in JSON format. That's because Lambda decodes Amazon MQ byte arrays into UTF-8 before applying filter criteria. If your messages use another encoding, such as UTF-16 or ASCII, or if the message format doesn't match the `FilterCriteria` format, Lambda processes metadata filters only. The following table summarizes the specific behavior:

| Incoming message format | Filter pattern format for message properties | Resulting action |
| --- | --- | --- |
| Plain string | Plain string | Lambda filters based on your filter criteria. |
| Plain string | No filter pattern for data properties | Lambda filters (on the other metadata properties only) based on your filter criteria. |
| Plain string | Valid JSON | Lambda filters (on the other metadata properties only) based on your filter criteria. |
| Valid JSON | Plain string | Lambda filters (on the other metadata properties only) based on your filter criteria. |
| Valid JSON | No filter pattern for data properties | Lambda filters (on the other metadata properties only) based on your filter criteria. |
| Valid JSON | Valid JSON | Lambda filters based on your filter criteria. |
| Non-UTF-8 encoded string | JSON, plain string, or no pattern | Lambda filters (on the other metadata properties only) based on your filter criteria. |

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/with-mq-filtering.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/with-mq-filtering.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Adapted from the official docs: the invalid extra closing brace is removed from the first `Pattern`, the SAM prefix is `Result: ` like the other examples, and `create-event-source-mapping` adds the required `--queues` and BASIC_AUTH `--source-access-configurations`.

## Related

- [integrating-other-services](./README.md)
- [with-mq](./with-mq.md)
- [process-mq-messages-with-lambda](./process-mq-messages-with-lambda.md)
