---
source: https://docs.aws.amazon.com/lambda/latest/dg/python-testing.html
---

# AWS Lambda Event Function testing in Python

## Signature / Usage

> [!NOTE]
> See the [Testing functions](https://docs.aws.amazon.com/lambda/latest/dg/testing-guide.html) chapter for a complete introduction to techniques and best practices for testing serverless solutions.

Testing serverless functions uses traditional test types and techniques, but you must also consider testing serverless applications as a whole. Cloud-based tests provide the **most accurate** measure of quality of both your functions and serverless applications. 

A serverless application architecture includes managed services that provide critical application functionality through API calls. For this reason, your development cycle should include automated tests that verify functionality when your function and services interact. 

If you do not create cloud-based tests, you could encounter issues due to differences between your local environment and the deployed environment. Your continuous integration process should run tests against a suite of resources provisioned in the cloud before promoting your code to the next deployment environment, such as QA, Staging, or Production. 

Continue reading this short guide to learn about testing strategies for serverless applications, or visit the [Serverless Test Samples repository](https://github.com/aws-samples/serverless-test-samples) to dive in with practical examples, specific to your chosen language and runtime. 

For serverless testing, you still write *unit*, *integration* and *end-to-end* tests. 
- **Unit tests** - Tests that run against an isolated block of code. For example, verifying the business logic to calculate the delivery charge given a particular item and destination.
- **Integration tests** - Tests involving two or more components or services that interact, typically in a cloud environment. For example, verifying a function processes events from a queue.
- **End-to-end tests** - Tests that verify behavior across an entire application. For example, ensuring infrastructure is set up correctly and that events flow between services as expected to record a customer's order.

### Testing your serverless applications

You generally use a mix of approaches to test your serverless application code, including testing in the cloud, testing with mocks, and occasionally testing with emulators. 

#### Testing in the cloud

Testing in the cloud is valuable for all phases of testing, including unit tests, integration tests, and end-to-end tests. You run tests against code deployed in the cloud and interacting with cloud-based services. This approach provides the **most accurate** measure of quality of your code. 

Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/testing-guide.html

```bash
========================= test session starts =========================
      platform darwin -- Python 3.10.10, pytest-7.3.1, pluggy-1.0.0
      -- /Users/t/code/aws/serverless-test-samples/python-test-samples/apigw-lambda/venv/bin/python
      cachedir: .pytest_cache
      rootdir: /Users/t/code/aws/serverless-test-samples/python-test-samples/apigw-lambda
      plugins: mock-3.10.0
      collected 1 item                                                                                                        

      tests/integration/test_api_gateway.py::TestApiGateway::test_api_gateway 

      --> Stack outputs:

        HelloWorldApi
        = https://p7teqs3162.execute-api.us-east-2.amazonaws.com/Prod/hello/
        > API Gateway endpoint URL for Prod stage for Hello World function

        PythonTestDemo
        = arn:aws:lambda:us-east-2:123456789012:function:testing-apigw-lambda-PythonTestDemo-iSij8evaTdxl
        > Hello World Lambda Function ARN

        PythonTestDemoIamRole
        = arn:aws:iam::123456789012:role/testing-apigw-lambda-PythonTestDemoRole-IZELQQ9MG4HQ
        > Implicit IAM Role created for Hello World function

      --> Found API endpoint for "testing-apigw-lambda" stack...
      --> https://p7teqs3162.execute-api.us-east-2.amazonaws.com/Prod/hello/
      API Gateway response:
      amplify-dev-123456789-deployment|myapp-prod-p-loggingbucket-123456|s3-java-bucket-123456789
      PASSED

      ========================= 1 passed in 1.53s =========================
```

A convenient way to debug your Lambda Event Function in the cloud is through the console with a test event. A *test event* is a JSON input to your function. If your function does not require input, the event can be an empty JSON document `({})`. The console provides sample events for a variety of service integrations. After creating an event in the console, you can share it with your team to make testing easier and consistent. 

> [!NOTE]
> [Testing a function in the console](https://docs.aws.amazon.com/lambda/latest/dg/testing-functions.html) is a quick way to get started, but automating your test cycles ensures application quality and development speed.

#### Testing tools

Tools and techniques exist to accelerate development feedback loops. For example, [AWS SAM Accelerate](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/accelerate.html) and [AWS CDK watch mode](https://docs.aws.amazon.com/cdk/v2/guide/cli.html#cli-deploy-watch) both decrease the time required to update cloud environments. 

[Moto](https://pypi.org/project/moto/) is a Python library for mocking AWS services and resources, so that you can test your functions with little or no modification using decorators to intercept and simulate responses. 

The validation feature of the [Powertools for AWS Lambda (Python)](https://docs.aws.amazon.com/powertools/python/latest/utilities/validation/) provides decorators so you can validate input events and output responses from your Python functions. 

For more information, read the blog post [Unit Testing Lambda with Python and Mock AWS Services](https://aws.amazon.com/blogs/devops/unit-testing-aws-lambda-with-python-and-mock-aws-services/). 

To reduce the latency involved with cloud deployment iterations, see [AWS Serverless Application Model (AWS SAM) Accelerate](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli-sync.html), [AWS Cloud Development Kit (AWS CDK) watch mode](https://docs.aws.amazon.com/cdk/v2/guide/cli.html#cli-deploy-watch). These tools monitor your infrastructure and code for changes. They react to these changes by creating and deploying incremental updates automatically into your cloud environment. 

Examples that use these tools are available in the [Python Test Samples](https://github.com/aws-samples/serverless-test-samples/tree/main/python-test-samples) code repository. 

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/python-testing.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/python-testing.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Omitted: 1 image(s) (figures and screenshots); sentences that refer to them are kept, and the figures are not reproduced.
- Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/testing-guide.html (retrieved 2026-12-02): the source page has no code, so the pytest output of the Python integration test that runs against deployed cloud resources is shown here, because this page's "Testing in the cloud" section describes the same cloud-based testing approach (the source page links to that chapter). The paths, URL and ARNs in the output are the sample values of the source (account ID `123456789012`).

## Related

- [programming-languages](./README.md)
- [lambda-python](./lambda-python.md)
- [python-handler](./python-handler.md)
- [python-package](./python-package.md)
- [python-image](./python-image.md)
- [python-layers](./python-layers.md)
- [python-context](./python-context.md)
- [python-logging](./python-logging.md)
- [python-tracing](./python-tracing.md)
