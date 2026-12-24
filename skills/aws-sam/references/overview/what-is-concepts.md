---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/what-is-concepts.html
---

# Serverless concepts for AWS Serverless Application Model

## Signature / Usage

Learn about basic serverless concepts before using the AWS Serverless Application Model (AWS SAM).

### Serverless concepts

**Event-driven architecture**  
A serverless application consists of individual AWS services, such as AWS Lambda for compute and Amazon DynamoDB for database management, that each perform a specialized role. These services are then loosely integrated with each other through an event-driven architecture. To learn more about event-driven architecture, see [What is an Event-Driven Architecture?](https://aws.amazon.com/event-driven-architecture/).

**Infrastructure as Code (IaC)**  
Infrastructure as Code (IaC) is a way of treating infrastructure in the same way that developers treat code, applying the same rigor of application code development to infrastructure provisioning. You define your infrastructure in a template file, deploy it to AWS, and AWS creates the resources for you. With IaC, you define in code what you want AWS to provision. For a comparison of IaC tools available for AWS, see [Infrastructure as Code (IaC)](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/what-is-iac.html).

**Serverless technologies**  
With AWS serverless technologies, you can build and run applications without having to manage your own servers. All server management is done by AWS, providing many benefits such as automatic scaling and built-in high availability, letting you take your idea to production quickly. Using serverless technologies, you can focus on the core of your product without having to worry about managing and operating servers. To learn more about serverless, see the following:  
- [Serverless on AWS](https://aws.amazon.com/serverless/)
- [Serverless Developer Guide](https://docs.aws.amazon.com/serverless/latest/devguide/serverless-preface.html) – Provides a conceptual overview of serverless development in the AWS Cloud.

For a basic introduction to the core AWS serverless services, see [Serverless 101: Understanding the serverless services](https://serverlessland.com/learn/serverless-101) at *Serverless Land*.

**Serverless Application**  
When you use AWS SAM, you manage related resources in an application, which consists of your AWS SAM project and template. All the resources in your application are defined or referred to in your AWS SAM template. When AWS SAM processes your template, it creates CloudFormation resources. In CloudFormation, resources are managed in a single unit called a stack, and all the resources in a stack are defined by the stack's CloudFormation template.

Snippet taken from https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/what-is-sam-overview.html (retrieved 2026-12-24), the example template of a basic serverless application, which shows an event source and the resources of one application defined as code:

```yaml
AWSTemplateFormatVersion: 2010-09-09
Transform: AWS::Serverless-2016-10-31
Resources:
  getAllItemsFunction:
    Type: AWS::Serverless::Function
    Properties:
      Handler: src/get-all-items.getAllItemsHandler
      Runtime: nodejs20.x
      Events:
        Api:
          Type: HttpApi
          Properties:
            Path: /
            Method: GET
    Connectors:
      MyConn:
        Properties:
          Destination:
            Id: SampleTable
          Permissions:
            - Read
  SampleTable:
    Type: AWS::Serverless::SimpleTable
```

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/what-is-concepts.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/what-is-concepts.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Mechanical change: heading levels are shifted under the template sections; the source anchor tags are removed; list markers `+` are written as `-` followed by one space; a blank line is added after a list so that the following sentence is a separate paragraph; links are written as absolute URLs of the official pages; spaces just inside link texts are removed; apart from the changes noted below, the wording is unchanged.
- Deprecated: https://docs.aws.amazon.com/lambda/latest/dg/runtime-support-policy.html (retrieved 2026-12-24) states "| Node.js 20 |  nodejs20.x  | Amazon Linux 2023 |  Apr 30, 2026  |  Jul 29, 2027  |  Aug 31, 2027  |" in its "Deprecated runtimes" table; `nodejs20.x` is used in the example template on this page.
- The source page has no code block; the snippet above is taken from https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/what-is-sam-overview.html.

## Related

- [README](./README.md)
- [What is the AWS Serverless Application Model (AWS SAM)?](./what-is-sam.md)
- [Infrastructure as Code (IaC)](./what-is-iac.md)
