---
source: https://docs.aws.amazon.com/lambda/latest/dg/testing-functions.html
---

# Testing Lambda Event Functions in the console

## Signature / Usage

You can test your Lambda Event Functions in the console by invoking your function with a test event. A *test event* is a JSON input to your Event Function. If your function doesn't require input, the event can be an empty document `({})`.

When you run a test in the console, Lambda synchronously invokes your function with the test event. The function runtime converts the event JSON into an object and passes it to your code's handler method for processing.

**Create a test event**
Before you can test in the console, you need to create a private or shareable test event.

### Invoking Event Functions with test events

**To test an Event Function**

1. Open the [Event Functions page](https://console.aws.amazon.com/lambda/home#/functions) of the Lambda console.

1. Choose the name of the Event Function that you want to test.

1. Choose the **Test** tab.

1. Under **Test event**, choose **Create new event** or **Edit saved event** and then choose the saved event that you want to use.

1. Optionally - choose a **Template** for the event JSON.

1. Choose **Test**.

1. To review the test results, under **Execution result**, expand **Details**.

To invoke your Event Function without saving your test event, choose **Test** before saving. This creates an unsaved test event that Lambda preserves only for the duration of the session.

For the Node.js, Python, and Ruby runtimes, you can also access your existing saved and unsaved test events on the **Code** tab. Use the **TEST EVENTS** section to create, edit, and run tests.

### Creating private test events

Private test events are available only to the event creator, and they require no additional permissions to use. You can create and save up to 10 private test events per Event Function.

**To create a private test event**

1. Open the [Event Functions page](https://console.aws.amazon.com/lambda/home#/functions) of the Lambda console.

1. Choose the name of the Event Function that you want to test.

1. Choose the **Test** tab.

1. Under **Test event**, do the following:

   1. Choose a **Template**.

   1. Enter a **Name** for the test.

   1. In the text entry box, enter the JSON test event.

   1. Under **Event sharing settings**, choose **Private**.

1. Choose **Save changes**.

For the Node.js, Python, and Ruby runtimes, you can also create test events on the **Code** tab. Use the **TEST EVENTS** section to create, edit, and run tests.

### Creating shareable test events

Shareable test events are test events that you can share with other users in the same AWS account. You can edit other users' shareable test events and invoke your Event Function with them.

Lambda saves shareable test events as schemas in an [Amazon EventBridge (CloudWatch Events) schema registry](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-schema-registry.html) named `lambda-testevent-schemas`. As Lambda uses this registry to store and call shareable test events you create, we recommend that you do not edit this registry or create a registry using the `lambda-testevent-schemas` name.

To see, share, and edit shareable test events, you must have permissions for all of the following [EventBridge (CloudWatch Events) schema registry API operations](https://docs.aws.amazon.com/eventbridge/latest/schema-reference/operations.html):
- [schemas.CreateRegistry](https://docs.aws.amazon.com/eventbridge/latest/schema-reference/v1-registries-name-registryname.html#CreateRegistry)
- [schemas.CreateSchema](https://docs.aws.amazon.com/eventbridge/latest/schema-reference/v1-registries-name-registryname-schemas-name-schemaname.html#CreateSchema)
- [schemas.DeleteSchema](https://docs.aws.amazon.com/eventbridge/latest/schema-reference/v1-registries-name-registryname-schemas-name-schemaname.html#DeleteSchema)
- [schemas.DeleteSchemaVersion](https://docs.aws.amazon.com/eventbridge/latest/schema-reference/v1-registries-name-registryname-schemas-name-schemaname-version-schemaversion.html#DeleteSchemaVersion)
- [schemas.DescribeRegistry](https://docs.aws.amazon.com/eventbridge/latest/schema-reference/v1-registries-name-registryname.html#DescribeRegistry)
- [schemas.DescribeSchema](https://docs.aws.amazon.com/eventbridge/latest/schema-reference/v1-registries-name-registryname-schemas-name-schemaname.html#DescribeSchema)
- [schemas.GetDiscoveredSchema](https://docs.aws.amazon.com/eventbridge/latest/schema-reference/v1-discover.html#GetDiscoveredSchema)
- [schemas.ListSchemaVersions](https://docs.aws.amazon.com/eventbridge/latest/schema-reference/v1-registries-name-registryname-schemas-name-schemaname-versions.html#ListSchemaVersions)
- [schemas.UpdateSchema](https://docs.aws.amazon.com/eventbridge/latest/schema-reference/v1-registries-name-registryname-schemas-name-schemaname.html#UpdateSchema)

Note that saving edits made to a shareable test event overwrites that event.

If you cannot create, edit, or see shareable test events, check that your account has the required permissions for these operations. If you have the required permissions but still cannot access shareable test events, check for any [resource-based policies](https://docs.aws.amazon.com/lambda/latest/dg/access-control-resource-based.html) that might limit access to the EventBridge (CloudWatch Events) registry.

**To create a shareable test event**

1. Open the [Event Functions page](https://console.aws.amazon.com/lambda/home#/functions) of the Lambda console.

1. Choose the name of the Event Function that you want to test.

1. Choose the **Test** tab.

1. Under **Test event**, do the following:

   1. Choose a **Template**.

   1. Enter a **Name** for the test.

   1. In the text entry box, enter the JSON test event.

   1. Under **Event sharing settings**, choose **Shareable**.

1. Choose **Save changes**.

**Use shareable test events with AWS Serverless Application Model.**
You can use AWS SAM to invoke shareable test events. See [sam remote test-event](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli-remote-test-event.html) in the [AWS Serverless Application Model Developer Guide](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli-remote-test-event.html)

### Deleting shareable test event schemas

When you delete shareable test events, Lambda removes them from the `lambda-testevent-schemas` registry. If you remove the last shareable test event from the registry, Lambda deletes the registry.

If you delete the Event Function, Lambda does not delete any associated shareable test event schemas. You must clean up these resources manually from the [EventBridge (CloudWatch Events) console](https://console.aws.amazon.com/events).

Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/invocation-sync.html

```bash
aws lambda invoke --function-name {{my-function}} \
    --cli-binary-format raw-in-base64-out \
    --payload '{ "key": "value" }' response.json
```

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/testing-functions.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/testing-functions.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/invocation-sync.html (retrieved 2026-12-02): the source page has no code; a test event in the console runs the function as a synchronous invocation, and the borrowed AWS CLI command invokes a function synchronously with a JSON payload.

## Related

- [invoking-event-functions](./README.md)
- [invocation-eventfiltering](./invocation-eventfiltering.md)
- [functions-states](./functions-states.md)
