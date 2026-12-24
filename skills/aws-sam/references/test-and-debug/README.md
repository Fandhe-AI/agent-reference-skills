# test-and-debug

| Name | Description | Path |
| --- | --- | --- |
| Introduction to testing in the cloud with sam remote invoke | Use the AWS Serverless Application Model Command Line Interface (AWS SAM CLI) `sam remote invoke` command to interact with supported AWS resources in the AWS Cloud. | [using-sam-cli-remote-invoke.md](./using-sam-cli-remote-invoke.md) |
| Automate local integration tests with AWS SAM | While you can use Introduction to testing with sam local invoke to manually test code, AWS SAM also lets you test your code using automated integration testing. | [serverless-sam-cli-using-automated-tests.md](./serverless-sam-cli-using-automated-tests.md) |
| Generate sample event payloads with AWS SAM | To test your Lambda Event Functions, you can generate and customize sample event payloads that imitate the data your Lambda functions will receive when triggered by other AWS services. | [serverless-sam-cli-using-generate-event.md](./serverless-sam-cli-using-generate-event.md) |
| Testing and debugging durable functions | Testing and debugging durable functions locally works similarly to regular Lambda functions, with automatic support for checkpointing and replay. | [test-and-debug-durable-functions.md](./test-and-debug-durable-functions.md) |
| Testing and debugging functions that use customer-managed runtimes | A function that uses a customer-managed runtime sets `Runtime` to `custom`. | [test-and-debug-customer-managed-runtimes.md](./test-and-debug-customer-managed-runtimes.md) |
