# invoking-event-functions

| Name | Description | Path |
| --- | --- | --- |
| Understanding Lambda Event Function invocation methods | After you deploy your Lambda Event Function, you can invoke it in several ways: | [lambda-invocation.md](./lambda-invocation.md) |
| Invoke a Lambda Event Function synchronously | Learn how to invoke a Lambda functions synchronously using the AWS CLI | [invocation-sync.md](./invocation-sync.md) |
| Invoking a Lambda Event Function asynchronously | Several AWS services, such as Amazon Simple Storage Service (Amazon S3) and Amazon Simple Notification Service (Amazon SNS), invoke Event Functions asynchronously to process events. | [invocation-async.md](./invocation-async.md) |
| Configuring error handling settings for Lambda asynchronous invocations | You can use the AWS CLI or the Lambda console to configure how Lambda handles errors and retries for your function when you invoke it asynchronously. | [invocation-async-configuring.md](./invocation-async-configuring.md) |
| Capturing records of Lambda asynchronous invocations | You can configure Lambda to send records of asynchronous invocations to another AWS service on success or failure. | [invocation-async-retain-records.md](./invocation-async-retain-records.md) |
| How Lambda processes records from stream and queue-based event sources | An *event source mapping* is a Lambda resource that reads items from stream and queue-based services and invokes a function with batches of records. | [invocation-eventsourcemapping.md](./invocation-eventsourcemapping.md) |
| Using tags on event source mappings | Use tags to grant attribute-based access to your event source mappings or to organize them by owner, project, or department. | [tags-esm.md](./tags-esm.md) |
| Control which events Lambda sends to your Event Function | Use event filtering with a Lambda event source mapping to filter out stream and queue events to your Lambda function based on certain filter criteria. | [invocation-eventfiltering.md](./invocation-eventfiltering.md) |
| Testing Lambda Event Functions in the console | Create shareable or private test events in the Lambda console to test your Lambda function's invocation results. | [testing-functions.md](./testing-functions.md) |
| Lambda Event Function states | Lambda includes a State field in the function configuration for all Event Functions to indicate when your function is ready to invoke. | [functions-states.md](./functions-states.md) |
| Use Lambda recursive loop detection to prevent infinite loops | Learn how Lambda can detect and stop infinite recursive loops between your functions, Amazon SNS, Amazon S3, and Amazon SQS. | [invocation-recursion.md](./invocation-recursion.md) |
| Creating and managing Lambda function URLs | A function URL is a dedicated HTTP(S) endpoint for your Lambda Event Function. | [urls-configuration.md](./urls-configuration.md) |
| Control access to Lambda function URLs | Secure and limit access to your Lambda function URL using the AuthType parameter along with resource-based policies. | [urls-auth.md](./urls-auth.md) |
| Invoking Lambda function URLs | Invoke your Lambda function through a dedicated HTTP(S) endpoint using a web browser, curl, Postman, or any HTTP client. | [urls-invocation.md](./urls-invocation.md) |
| Monitoring Lambda function URLs | Monitor your Lambda function using CloudTrail and CloudWatch. | [urls-monitoring.md](./urls-monitoring.md) |
| Select a method to invoke your Lambda Event Function using an HTTP request | Choose between function URLs and API Gateway to invoke a Lambda function. | [furls-http-invoke-decision.md](./furls-http-invoke-decision.md) |
