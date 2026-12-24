---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/debug-application.html
---

# Debug your serverless application with AWS SAM

## Signature / Usage

After testing your application, you will be ready to debug any issues you’ve found. With the AWS SAM command line interface (CLI), you can locally test and debug your serverless application before uploading it to the AWS Cloud. Debugging your application identifies and fixes issues or errors in your application.

You can use AWS SAM to perform step-through debugging, which is a method of running code one line or instruction at a time. When you locally invoke a Lambda Event Function in debug mode within the AWS SAM CLI, you can then attach a debugger to it. With the debugger, you can step through your code line by line, see the values of different variables, and fix issues the same way you would for any other application. You can verify whether your application is behaving as expected, debug what's wrong, and fix any issues, before going through the steps of packaging and deploying your application.

Snippet taken from https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-sam-cli-using-debugging.html (retrieved 2026-12-24):

```
# Invoke a function locally in debug mode on port 5858
sam local invoke -d 5858 <function logical id>
```

> [!NOTE]
> If your application includes one or more layers, when you locally run and debug your application the layers package is downloaded and cached on your local host. For more information, see [How layers are cached locally](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-sam-cli-layers.html#local-testing-with-layers).

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/debug-application.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/debug-application.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Mechanical change: heading levels are shifted under the template sections; the **Topics** link lists are omitted; callouts are written as GitHub alerts; links are written as absolute URLs of the official pages; non-breaking spaces are written as spaces; the wording is unchanged.
- The source page has no code. The snippet above is copied from the page about local step-through debugging, which this page lists.

## Related

- [README](./README.md)
- [Locally debug functions with AWS SAM](./serverless-sam-cli-using-debugging.md)
- [Pass multiple runtime arguments when debugging with AWS SAM](./serverless-sam-cli-using-debugging-additional-arguments.md)
