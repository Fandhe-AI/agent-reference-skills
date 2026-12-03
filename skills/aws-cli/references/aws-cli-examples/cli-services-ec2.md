---
source: https://docs.aws.amazon.com/cli/latest/userguide/cli-services-ec2.html
---

# Using Amazon EC2 in the AWS CLI

## Signature / Usage

Amazon Elastic Compute Cloud (Amazon EC2) provides highly scalable and flexible virtual computing environments. Amazon EC2 allows you to provision and manage virtual servers, known as Amazon EC2 instances, to meet a wide range of computing needs.

Amazon EC2 instances are virtual machines that can be customized with various configurations of CPU, memory, storage, and networking capabilities. You can choose from a diverse selection of instance types, ranging from lightweight, cost-effective options to powerful, high-performance instances, depending on your application requirements. This flexibility enables you to match your computing needs to optimize performance and cost-efficiency. 

Additionally, Amazon EC2 offers a suite of features that empowers you to manage your compute resources effectively. These include the ability to quickly launch new instances, create custom machine images (AMIs) for rapid deployment, and scaling computing capacity up or down as needed. 

You can access the features of Amazon EC2 using the AWS Command Line Interface (AWS CLI). To list the AWS CLI commands for Amazon EC2, use the following command.

```
aws ec2 help
```

Before you run any commands, set your default credentials. For more information, see [Configuring settings for the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-configure.html).

This topic shows short-form examples of AWS CLI commands that perform common tasks for Amazon EC2.

For long-form examples of AWS CLI commands, see [AWS CLI code examples repository](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/aws-cli) on *GitHub*.

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-services-ec2.html (Markdown twin https://docs.aws.amazon.com/cli/latest/userguide/cli-services-ec2.md; retrieved 2026-12-02; guide Document history latest entry 2025-03-20)
- Mechanical change: the page-internal links are written as absolute URLs of this page, list-marker and link-text spacing is normalized to satisfy markdownlint, and the Topics list is omitted; the text is unchanged.
- Mechanical change: the introductory video (an image link in a table) is omitted.
- The EC2 API itself is not covered by this skill; this category shows only the AWS CLI commands for common tasks.

## Related

- [aws-cli-examples](./README.md)
- [Creating, displaying, and deleting Amazon EC2 key pairs in the AWS CLI](./cli-services-ec2-keypairs.md)
- [Creating, configuring, and deleting Amazon EC2 security groups in the AWS CLI](./cli-services-ec2-sg.md)
- [Launching, listing, and deleting Amazon EC2 instances in the AWS CLI](./cli-services-ec2-instances.md)
- [Change an Amazon EC2 instance type with a bash script in the AWS CLI](./cli-services-ec2-instance-type-script.md)
