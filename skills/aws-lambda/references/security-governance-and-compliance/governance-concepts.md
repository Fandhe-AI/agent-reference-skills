---
source: https://docs.aws.amazon.com/lambda/latest/dg/governance-concepts.html
---

# Create a governance strategy for Lambda functions and layers

## Signature / Usage

To build and deploy serverless, cloud-native applications, you must allow for agility and speed to market with appropriate governance and guardrails. You set business-level priorities, maybe emphasizing agility as the top priority, or alternatively emphasizing risk aversion through governance, guardrails, and controls. Realistically, you won't have an "either/or" strategy but an "and" strategy that balances both agility and guardrails in your software development lifecycle. No matter where these requirements fall in your company's lifecycle, governance capabilities are likely to become an implementation requirement in your processes and toolchains.

Here are a few examples of governance controls that an organization might implement for Lambda:
- Lambda functions must not be publicly accessible.
- Lambda functions must be attached to a VPC.
- Lambda functions should not use deprecated runtimes.
- Lambda functions must be tagged with a set of required tags.
- Lambda layers must not be accessible outside of the organization.
- Lambda functions with an attached security group must have matching tags between the function and security group.
- Lambda functions with an attached layer must use an approved version
- Lambda environment variables must be encrypted at rest with a customer managed key.

The following diagram is an example of an in-depth governance strategy that implements controls and policy throughout the software development and deployment process:

The following topics explain how to implement controls for developing and deploying Lambda functions in your organization, both for the startup and the enterprise. Your organization might already have tools in place. The following topics take a modular approach to these controls, so that you can pick and choose the components you actually need. Topics include [Proactive controls for Lambda with AWS CloudFormation Guard](https://docs.aws.amazon.com/lambda/latest/dg/governance-cloudformation-guard.html), [Automate security assessments for Lambda with Amazon Inspector](https://docs.aws.amazon.com/lambda/latest/dg/governance-code-scanning.html), [Lambda code signing with AWS Signer](https://docs.aws.amazon.com/lambda/latest/dg/governance-code-signing.html), and [Implement observability for Lambda security and compliance](https://docs.aws.amazon.com/lambda/latest/dg/governance-observability.html).

Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/governance-cloudformation-guard.html

```
let lambda_functions = Resources.*[
    Type == "AWS::Lambda::Function"
]

rule lambda_already_deprecated_runtime when %lambda_functions !empty {
    %lambda_functions {
        Properties {
            when Runtime exists {
                Runtime !in ["dotnetcore3.1", "nodejs12.x", "python3.6", "python2.7", "dotnet5.0", "dotnetcore2.1", "ruby2.5", "nodejs10.x", "nodejs8.10", "nodejs4.3", "nodejs6.10", "dotnetcore1.0", "dotnetcore2.0", "nodejs4.3-edge", "nodejs"] <<Lambda function is using a deprecated runtime.>>
            }
        }
    }
}

rule lambda_soon_to_be_deprecated_runtime when %lambda_functions !empty {
    %lambda_functions {
        Properties {
            when Runtime exists {
                Runtime !in ["nodejs16.x", "nodejs14.x", "python3.7", "java8", "dotnet7", "go1.x", "ruby2.7", "provided"] <<Lambda function is using a runtime that is targeted for deprecation.>>
            }
        }
    }
}
```

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/governance-concepts.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/governance-concepts.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/governance-cloudformation-guard.html (retrieved 2026-12-02): a CloudFormation Guard rule, a proactive control of the governance strategy.
- Omitted: 1 image(s) (figures and screenshots); sentences that refer to them are kept, and the figures are not reproduced.
- Omitted: the Topics link list (page navigation).

## Related

- [security-governance-and-compliance](./README.md)
- [security-iam-troubleshoot](./security-iam-troubleshoot.md)
- [governance-cloudformation-guard](./governance-cloudformation-guard.md)
