---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-authoring.html
---

# Define your infrastructure with AWS SAM

## Signature / Usage

Now that you have created your project, you are ready to define your application infrastructure with AWS SAM. Do this by configuring your AWS SAM template to define your application's resources and properties, which is the `template.yaml` file in your AWS SAM project.

The topics in this section provide content on defining your infrastructure in your AWS SAM template (your `template.yaml` file). It also contains topics on defining resources for specific use cases, such as working with Lambda layers, using nested applications, controlling access to API Gateway APIs, orchestrating AWS resources with Step Functions, code signing your applications, and validating your AWS SAM template.

Snippet taken from https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-step-functions-in-sam.html (retrieved 2026-12-24):

```
AWSTemplateFormatVersion: "2010-09-09"
Transform: AWS::Serverless-2016-10-31
Description: Sample SAM template with Step Functions State Machine

Resources:
  MyStateMachine:
    Type: AWS::Serverless::StateMachine
    Properties:
      DefinitionUri: statemachine/my_state_machine.asl.json
      ...
```

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-authoring.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-authoring.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Mechanical change: heading levels are shifted under the template sections; the **Topics** link lists are omitted; the wording is unchanged.
- The source page has no code. The snippet above is copied from the page about AWS Step Functions, which this page lists.

## Related

- [README](./README.md)
- [Define application resources in your AWS SAM template](./authoring-define-resources.md)
- [Set up and manage resource access in your AWS SAM template](./sam-permissions.md)
