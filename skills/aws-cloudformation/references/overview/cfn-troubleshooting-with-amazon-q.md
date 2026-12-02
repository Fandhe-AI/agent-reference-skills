---
source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/cfn-troubleshooting-with-amazon-q.html
---

# Troubleshoot unsuccessful CloudFormation stack deployments with AWS assistant

## Signature / Usage

The AWS assistant is a generative artificial intelligence (AI) powered conversational assistant that can help you understand, build, extend, and operate AWS applications. For information about the AWS assistant, see the [AWS assistant User Guide](https://docs.aws.amazon.com/assistant/latest/userguide/what-is.html).

This document describes how to use the AWS assistant to help you troubleshoot unsuccessful CloudFormation deployments. This feature is designed to help you quickly identify and resolve issues encountered during stack deployment.

 Powered by Amazon Bedrock: The AWS assistant is built on Amazon Bedrock and includes [automated abuse detection](https://docs.aws.amazon.com/bedrock/latest/userguide/abuse-detection.html) implemented in Amazon Bedrock to enforce safety, security, and the responsible use of AI. 

### Features

The troubleshooting stack deployments with the AWS assistant solution provides the following features:
- **Error analysis** – Provides easy-to-understand analysis of CloudFormation stack deployments errors.
- **Resolution suggestions** – Offers step-by-step instructions to resolve identified issues.

### How it works

When a CloudFormation stack creation or update fails, an error message is displayed in the AWS Management Console.

You can choose the **Diagnose with AWS assistant** button next to the error message.

The AWS assistant analyzes the error and provides an explanation of the issue.

For additional assistance, choose **Help me resolve** to receive detailed resolution steps.

### Pricing

For information about pricing, see [Amazon Q Developer pricing](https://aws.amazon.com/q/developer/pricing/).

### Regional availability

The AWS assistant is available in most AWS Regions. For a list of all the Regions where the AWS assistant is currently available, see [Supported AWS Regions for AWS assistant](https://docs.aws.amazon.com/assistant/latest/userguide/regions.html) in the *AWS assistant User Guide*.

### Limitations
- This feature is only accessible through the AWS Management Console.
- This feature covers the top 20 most common errors. It does not cover all possible errors.
- Complex troubleshooting cases might still require Support intervention.

Snippet taken from https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-monitor-stack.html

```text
2011-09-30 09:36 PDT AWS::RDS::DBInstance MyDB UPDATE_FAILED Size cannot be less than current size; requested: 5; current: 10
2011-09-30 09:35 PDT AWS::RDS::DBInstance MyDB UPDATE_IN_PROGRESS
```

## Notes

- Source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/cfn-troubleshooting-with-amazon-q.html (Markdown twin https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/cfn-troubleshooting-with-amazon-q.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Omitted: the Topics link list (page navigation and thumbnails).
- Snippet taken from https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-monitor-stack.html (retrieved 2026-12-02): the source page has no code, so a stack event output containing an UPDATE_FAILED status from the related stack monitoring page is borrowed because the page diagnoses failed stack operations.

## Related

- [overview](./README.md)
- [Troubleshooting CloudFormation](./troubleshooting.md)
