---
source: https://docs.aws.amazon.com/lambda/latest/dg/lambda-samples.html
---

# Lambda sample applications

## Signature / Usage

The GitHub repository for this guide includes sample applications that demonstrate the use of various languages and AWS services. Each sample application includes scripts for easy deployment and cleanup and supporting resources.

### Node.js

**Sample Lambda applications in Node.js**
- [blank-nodejs](https://github.com/awsdocs/aws-lambda-developer-guide/tree/main/sample-apps/blank-nodejs) – A Node.js function that shows the use of logging, environment variables, AWS X-Ray tracing, layers, unit tests and the AWS SDK.
- [nodejs-apig](https://github.com/awsdocs/aws-lambda-developer-guide/tree/main/sample-apps/nodejs-apig) – A function with a public API endpoint that processes an event from API Gateway and returns an HTTP response.

### Python

**Sample Lambda applications in Python**
- [blank-python](https://github.com/awsdocs/aws-lambda-developer-guide/tree/main/sample-apps/blank-python) – A Python function that shows the use of logging, environment variables, AWS X-Ray tracing, layers, unit tests and the AWS SDK.

To deploy a sample application, follow the instructions in its README file.

Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/scheduled-task-app.html

```
sam deploy --guided
```

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/lambda-samples.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/lambda-samples.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Dropped languages: C#, Go, Java, PowerShell, Ruby (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/scheduled-task-app.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed because the page lists sample applications that are deployed from their README instructions, and the borrowed command deploys an example application with AWS SAM.

## Related

- [troubleshooting](./README.md)
- [best-practices](./best-practices.md)
