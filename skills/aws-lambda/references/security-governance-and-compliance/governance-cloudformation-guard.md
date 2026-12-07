---
source: https://docs.aws.amazon.com/lambda/latest/dg/governance-cloudformation-guard.html
---

# Proactive controls for Lambda with AWS CloudFormation Guard

## Signature / Usage

[AWS CloudFormation Guard](https://docs.aws.amazon.com/cfn-guard/latest/ug/what-is-guard.html) is an open-source, general-purpose, policy-as-code evaluation tool. This can be used for preventative governance and compliance by validating Infrastructure as Code (IaC) templates and service compositions against policy rules. These rules can be customized based on your team or organizational requirements. For Lambda functions, the Guard rules can be used to control resource creation and configuration updates by defining the required property settings needed while creating or updating a Lambda function.

Compliance administrators define the list of controls and governance policies that are required for deploying and updating Lambda functions. Platform administrators implement the controls in CI/CD pipelines, as pre-commit validation webhooks with code repositories, and provide developers with command line tools for validating templates and code on local workstations. Developers author code, validate templates with command line tools, and then commit code to repositories, which are then automatically validated through the CI/CD pipelines before deployment into an AWS environment.

### Caveats

If you're using AWS Serverless Application Model (AWS SAM) templates to define Lambda functions, be aware that you need to update the Guard rule to search for the `AWS::Serverless::Function` resource type as follows.

```
let lambda_functions = Resources.*[
    Type == "AWS::Serverless::Function"
]
```

Guard also expects the properties to be included within the resource definition. Meanwhile, AWS SAM templates allow for properties to be specified in a separate [Globals](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-specification-template-anatomy-globals.html) section. Properties that are defined in the Globals section are not validated with your Guard rules.

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/governance-cloudformation-guard.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/governance-cloudformation-guard.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Omitted: 1 image(s) (figures and screenshots); sentences that refer to them are kept, and the figures are not reproduced.
- Omitted: the worked example from "With Guard, you can write your rules" through "With Guard, your developers can see" (the `etc/rules.guard` runtime rules, the `iac/lambda.yaml` template, the `cfn-guard validate` command, and its output) and the Caveats paragraph that refers to it ("As outlined in the Guard troubleshooting documentation ... the short-form intrinsic was used for simplicity."), because the runtime lists in the rules and in the captured output do not match the current deprecated runtimes in https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html, and updating them would change the captured output.
- Distance: the CloudFormation templates and AWS SAM templates here are covered by the aws-cloudformation skill; for Google Cloud infrastructure as code see gcp-iac.

## Related

- [security-governance-and-compliance](./README.md)
- [governance-concepts](./governance-concepts.md)
- [governance-config](./governance-config.md)
