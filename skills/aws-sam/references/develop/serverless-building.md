---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-building.html
---

# Build your application with AWS SAM

## Signature / Usage

After you have added your infrastructure as code (IaC) to your AWS SAM template, you’ll be ready to start building your application using the **sam build** command. This command creates build artifacts from the files in your application project directory (that is, your AWS SAM template file, application code, and any applicable language-specific files and dependencies). These build artifacts prepare your serverless application for later steps of your application's development, such as local testing and deploying to the AWS Cloud. Both testing and deploying use build artifacts as inputs.

You can use **sam build** to build your entire serverless application. Additionally, you can create customized builds, like one's with specific functions, layers, or custom runtimes. To read more on how and why you use **sam build**, see the topics in this section. For an introduction to using the `sam build` command, see [Introduction to building with AWS SAM](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli-build.html).

Snippet taken from https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-sam-cli-using-build.html (retrieved 2026-12-24):

```
# Build all functions and layers, and their dependencies
sam build

# Run the build process inside a Docker container that functions like a Lambda environment
sam build --use-container
```

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-building.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-building.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Mechanical change: heading levels are shifted under the template sections; the **Topics** link lists are omitted; links are written as absolute URLs of the official pages; the wording is unchanged.
- The source page has no code. The snippet above is copied from the page about the default build, which this page lists.

## Related

- [README](./README.md)
- [Introduction to building with AWS SAM](./using-sam-cli-build.md)
- [Default build with AWS SAM](./serverless-sam-cli-using-build.md)
