---
source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html
---

# What is CloudFormation?

## Signature / Usage

CloudFormation is a service that helps you model and set up your AWS resources so that you can spend less time managing those resources and more time focusing on your applications that run in AWS. You create a template that describes all the AWS resources that you want (like Amazon EC2 instances or Amazon RDS DB instances), and CloudFormation takes care of provisioning and configuring those resources for you. You don't need to individually create and configure AWS resources and figure out what's dependent on what; CloudFormation handles that. The following scenarios demonstrate how CloudFormation can help.

### Simplify infrastructure management

For a scalable web application that also includes a backend database, you might use an Auto Scaling group, an Elastic Load Balancing load balancer, and an Amazon Relational Database Service database instance. You might use each individual service to provision these resources and after you create the resources, you would have to configure them to work together. All these tasks can add complexity and time before you even get your application up and running.

Instead, you can create a CloudFormation template or modify an existing one. A *template* describes all your resources and their properties. When you use that template to create a CloudFormation stack, CloudFormation provisions the Auto Scaling group, load balancer, and database for you. After the stack has been successfully created, your AWS resources are up and running. You can delete the stack just as easily, which deletes all the resources in the stack. By using CloudFormation, you easily manage a collection of resources as a single unit.

### Quickly replicate your infrastructure

If your application requires additional availability, you might replicate it in multiple regions so that if one region becomes unavailable, your users can still use your application in other regions. The challenge in replicating your application is that it also requires you to replicate your resources. Not only do you need to record all the resources that your application requires, but you must also provision and configure those resources in each region.

Reuse your CloudFormation template to create your resources in a consistent and repeatable manner. To reuse your template, describe your resources once and then provision the same resources over and over in multiple regions.

### Easily control and track changes to your infrastructure

In some cases, you might have underlying resources that you want to upgrade incrementally. For example, you might change to a higher performing instance type in your Auto Scaling launch configuration so that you can reduce the maximum number of instances in your Auto Scaling group. If problems occur after you complete the update, you might need to roll back your infrastructure to the original settings. To do this manually, you not only have to remember which resources were changed, you also have to know what the original settings were.

When you provision your infrastructure with CloudFormation, the CloudFormation template describes exactly what resources are provisioned and their settings. Because these templates are text files, you simply track differences in your templates to track changes to your infrastructure, similar to the way developers control revisions to source code. For example, you can use a version control system with your templates so that you know exactly what changes were made, who made them, and when. If at any point you need to reverse changes to your infrastructure, you can use a previous version of your template.

### Getting started with CloudFormation

CloudFormation is available through the CloudFormation [console](https://console.aws.amazon.com/cloudformation/), [API](https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/), [AWS CLI](https://docs.aws.amazon.com/cli/latest/reference/cloudformation), [AWS SDKs](https://aws.amazon.com/developer/tools/), and through several integrations.

For an introduction to CloudFormation, see [How CloudFormation works](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/cloudformation-overview.html).

To start using CloudFormation, see [Creating your first stack](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/gettingstarted.walkthrough.html).

### Related information

You can learn more about CloudFormation in this user guide, as well as the following resources:
- For product details and FAQs, see the [AWS CloudFormation product page](https://aws.amazon.com/cloudformation/).
- For pricing information, see [AWS CloudFormation pricing](https://aws.amazon.com/cloudformation/pricing/).

Snippet taken from https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/cloudformation-overview.html

```yaml
AWSTemplateFormatVersion: 2010-09-09
Description: A sample template
Resources:
  MyEC2Instance:
    Type: AWS::EC2::Instance
    Properties:
      ImageId: ami-0ff8a91507f77f867
      InstanceType: t2.micro
      KeyName: testkey
      BlockDeviceMappings:
        - DeviceName: /dev/sdm
          Ebs:
            VolumeType: io1
            Iops: 200
            DeleteOnTermination: false
            VolumeSize: 20
```

## Notes

- Source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html (Markdown twin https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Snippet taken from https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/cloudformation-overview.html (retrieved 2026-12-02): the source page has no code, so the first sample template from the same unit is borrowed because it shows what a template describing resources looks like.
- CloudFormation is AWS infrastructure as code. For Google Cloud infrastructure as code see the gcp-iac skill; for defining CloudFormation templates through programming-language constructs see the aws-cdk skill. CDK for Terraform is out of scope.

## Related

- [overview](./README.md)
- [How CloudFormation works](../getting-started/cloudformation-overview.md)
