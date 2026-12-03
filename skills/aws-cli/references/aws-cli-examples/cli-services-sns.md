---
source: https://docs.aws.amazon.com/cli/latest/userguide/cli-services-sns.html
---

# Accessing Amazon SNS in the AWS CLI

## Signature / Usage

You can access the features of Amazon Simple Notification Service (Amazon SNS) using the AWS Command Line Interface (AWS CLI). To list the AWS CLI commands for Amazon SNS, use the following command.

```
aws sns help
```

Before you run any commands, set your default credentials. For more information, see [Configuring settings for the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-configure.html).

This topic shows examples of AWS CLI commands that perform common tasks for Amazon SNS.

### Create a topic

To create a topic, use the [`sns create-topic`](https://docs.aws.amazon.com/cli/latest/reference/sns/create-topic.html) command and specify the name to assign to the topic.

```
$ aws sns create-topic --name {{my-topic}}
{
    "TopicArn": "arn:aws:sns:us-west-2:123456789012:my-topic"
}
```

Make a note of the response's `TopicArn`, which you use later to publish a message.

### Subscribe to a topic

To subscribe to a topic, use the [`sns subscribe`](https://docs.aws.amazon.com/cli/latest/reference/sns/subscribe.html) command. 

The following example specifies the `email` protocol and an email address for the `notification-endpoint`.

```
$ aws sns subscribe --topic-arn arn:aws:sns:us-west-2:123456789012:{{my-topic}} --protocol {{email}} --notification-endpoint {{saanvi@example.com}}
{
    "SubscriptionArn": "pending confirmation"
}
```

AWS immediately sends a confirmation message by email to the address you specified in the `subscribe` command. The email message has the following text.

```
You have chosen to subscribe to the topic:
arn:aws:sns:us-west-2:123456789012:my-topic
To confirm this subscription, click or visit the following link (If this was in error no action is necessary):
Confirm subscription
```

After the recipient clicks the **Confirm subscription** link, the recipient's browser displays a notification message with information similar to the following.

```
Subscription confirmed!

You have subscribed saanvi@example.com to the topic:my-topic.

Your subscription's id is:
arn:aws:sns:us-west-2:123456789012:my-topic:1328f057-de93-4c15-512e-8bb22EXAMPLE

If it was not your intention to subscribe, click here to unsubscribe.
```

### Publish to a topic

To send a message to all subscribers of a topic, use the [`sns publish`](https://docs.aws.amazon.com/cli/latest/reference/sns/publish.html) command. 

The following example sends the message "Hello World\!" to all subscribers of the specified topic.

```
$ aws sns publish --topic-arn {{arn:aws:sns:us-west-2:123456789012:my-topic}} --message {{"Hello World!"}}
{
    "MessageId": "4e41661d-5eec-5ddf-8dab-2c867EXAMPLE"
}
```

In this example, AWS sends an email message with the text "Hello World\!" to `saanvi@example.com`.

### Unsubscribe from a topic

To unsubscribe from a topic and stop receiving messages published to that topic, use the [`sns unsubscribe`](https://docs.aws.amazon.com/cli/latest/reference/sns/unsubscribe.html) command and specify the subscription ARN (the `SubscriptionArn` returned when the subscription was confirmed) that you want to remove.

Adapted (not in the official docs): the source says to specify the ARN of the topic; `--subscription-arn` takes the subscription ARN, not the topic ARN.

```
$ aws sns unsubscribe --subscription-arn {{arn:aws:sns:us-west-2:123456789012:my-topic:1328f057-de93-4c15-512e-8bb22EXAMPLE}}
```

To verify that you successfully unsubscribed, use the [`sns list-subscriptions`](https://docs.aws.amazon.com/cli/latest/reference/sns/list-subscriptions.html) command to confirm that the ARN no longer appears in the list.

```
$ aws sns list-subscriptions
```

### Delete a topic

To delete a topic, run the [`sns delete-topic`](https://docs.aws.amazon.com/cli/latest/reference/sns/delete-topic.html) command.

```
$ aws sns delete-topic --topic-arn arn:aws:sns:us-west-2:123456789012:my-topic
```

To verify that AWS successfully deleted the topic, use the [`sns list-topics`](https://docs.aws.amazon.com/cli/latest/reference/sns/list-topics.html) command to confirm that the topic no longer appears in the list.

```
$ aws sns list-topics
```

## Notes

- Corrected from the official docs: the source says to pass the topic ARN to `sns unsubscribe`; `--subscription-arn` takes the `SubscriptionArn` of the subscription, which is the topic ARN followed by a subscription ID.
- Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-services-sns.html (Markdown twin https://docs.aws.amazon.com/cli/latest/userguide/cli-services-sns.md; retrieved 2026-12-02; guide Document history latest entry 2025-03-20)
- Mechanical change: the page-internal links are written as absolute URLs of this page, list-marker and link-text spacing is normalized to satisfy markdownlint, and the Topics list is omitted; the text is unchanged.
- `aws sns delete-topic` deletes the topic and `aws sns unsubscribe` removes a subscription; check the ARN before running them.
- Amazon SNS itself is not covered by this skill; Pub/Sub (gcp-messaging-workflows) is a different service.
- The commands in this page are examples run against your own AWS account and incur the usual charges. Resource names, IDs, and ARNs in the examples are placeholders; replace them with your own values and run the commands only in an account and Region where changes are acceptable.

## Related

- [aws-cli-examples](./README.md)
- [Using IAM in the AWS CLI](./cli-services-iam.md)
- [Using high-level (s3) commands in the AWS CLI](./cli-services-s3-commands.md)
