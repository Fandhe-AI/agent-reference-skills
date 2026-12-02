---
source: https://docs.aws.amazon.com/cdk/v2/guide/core-concepts.html
---

# Learn AWS CDK core concepts

## Signature / Usage

Learn core concepts behind the AWS Cloud Development Kit (AWS CDK).

### AWS CDK and IaC

The AWS CDK is an open-source framework that you can use to manage your AWS infrastructure using code. This approach is known as *infrastructure as code (IaC)*. By managing and provisioning your infrastructure as code, you treat your infrastructure in the same way that developers treat code. This provides many benefits, such as version control and scalability. To learn more about IaC, see [What is Infrastructure as Code?](https://aws.amazon.com/what-is/iac/) 

### AWS CDK and AWS CloudFormation

The AWS CDK is tightly integrated with AWS CloudFormation. AWS CloudFormation is a fully managed service that you can use to manage and provision your infrastructure on AWS. With AWS CloudFormation, you define your infrastructure in templates and deploy them to AWS CloudFormation. The AWS CloudFormation service then provisions your infrastructure according to the configuration defined in your templates.

 AWS CloudFormation templates are *declarative*, meaning they declare the desired state or outcome of your infrastructure. Using JSON or YAML, you declare your AWS infrastructure by defining AWS *resources* and *properties*. Resources represent the many services on AWS and properties represent your desired configuration of those services. When you deploy your template to AWS CloudFormation, your resources and their configured properties are provisioned as described in your template.

With the AWS CDK, you can manage your infrastructure *imperatively*, using general-purpose programming languages. Instead of just defining a desired state declaratively, you can define the logic or sequence necessary to reach the desired state. For example, you can use `if` statements or conditional loops that determine how to reach a desired end state for your infrastructure.

Infrastructure created with the AWS CDK is eventually translated, or *synthesized* into AWS CloudFormation templates and deployed using the AWS CloudFormation service. So while the AWS CDK offers a different approach to creating your infrastructure, you still receive the benefits of AWS CloudFormation, such as extensive AWS resource configuration support and robust deployment processes.

To learn more about AWS CloudFormation, see [What is AWS CloudFormation?](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html) in the *AWS CloudFormation User Guide*.

### AWS CDK and abstractions

With AWS CloudFormation, you must define every detail of how your resources are configured. This provides the benefit of having complete control over your infrastructure. However, this requires you to learn, understand, and create robust templates that contain resource configuration details and relationships between resources, such as permissions and event-driven interactions.

With the AWS CDK, you can have the same control over your resource configurations. However, the AWS CDK also offers powerful abstractions, which can speed up and simplify the infrastructure development process. For example, the AWS CDK includes constructs that provide sensible default configurations and helper methods that generate boilerplate code for you. The AWS CDK also offers tools, such as the AWS CDK Command Line Interface (AWS CDK CLI), that perform infrastructure management actions for you.

### Learn more about core AWS CDK concepts

 **Interacting with the AWS CDK**   
When using with the AWS CDK, you will primarily interact with the AWS Construct Library and the AWS CDK CLI.

 **Developing with the AWS CDK**   
The AWS CDK can be written in any [supported programming language](https://docs.aws.amazon.com/cdk/v2/guide/languages.html). You start with a [CDK project](https://docs.aws.amazon.com/cdk/v2/guide/projects.html), which contains a structure of folders and files, including [assets](https://docs.aws.amazon.com/cdk/v2/guide/assets.html). Within the project, you create a [CDK application](https://docs.aws.amazon.com/cdk/v2/guide/apps.html). Within the app, you define a [stack](https://docs.aws.amazon.com/cdk/v2/guide/stacks.html), which directly represents a CloudFormation stack. Within the stack, you define your AWS resources and properties using [constructs](https://docs.aws.amazon.com/cdk/v2/guide/constructs.html).

 **Deploying with the AWS CDK**   
You deploy CDK apps into an AWS [environment](https://docs.aws.amazon.com/cdk/v2/guide/environments.html). Before deploying, you must perform a one-time [bootstrapping](https://docs.aws.amazon.com/cdk/v2/guide/bootstrapping.html) to prepare your environment.

 **Learn more**   
To learn more about AWS CDK core concepts, see the topics in this section.

Snippet taken from https://docs.aws.amazon.com/cdk/v2/guide/home.html

Adapted (not in the official docs): the default-value comment on `public_load_balancer` is corrected from false to true (the construct's default is true, so omitting it creates an internet-facing load balancer).

```python
class MyEcsConstructStack(Stack):

  def __init__(self, scope: Construct, id: str, **kwargs) -> None:
    super().__init__(scope, id, **kwargs)

    vpc = ec2.Vpc(self, "MyVpc", max_azs=3)     # default is all AZs in region

    cluster = ecs.Cluster(self, "MyCluster", vpc=vpc)

    ecs_patterns.ApplicationLoadBalancedFargateService(self, "MyFargateService",
      cluster=cluster,            # Required
      cpu=512,                    # Default is 256
      desired_count=6,            # Default is 1
      task_image_options=ecs_patterns.ApplicationLoadBalancedTaskImageOptions(
          image=ecs.ContainerImage.from_registry("amazon/amazon-ecs-sample")),
      memory_limit_mib=2048,      # Default is 512
      public_load_balancer=True)  # Default is True
```

## Notes

- Source: https://docs.aws.amazon.com/cdk/v2/guide/core-concepts.html (Markdown twin https://docs.aws.amazon.com/cdk/v2/guide/core-concepts.md; retrieved 2026-12-02; guide Document history latest entry 2026-10-10)
- Corrected from the official docs: the example comments said the default of `publicLoadBalancer` / `public_load_balancer` is false, but the default is true. Pass `false` / `False` explicitly for an internal load balancer.
- Snippet taken from https://docs.aws.amazon.com/cdk/v2/guide/home.html (retrieved 2026-12-02): the source page has no code, so the Python stack and construct example of the "What is the AWS CDK?" page (see `home.md`) is shown here to illustrate how a stack contains constructs.
- Intentionally public: the borrowed example sets `public_load_balancer=True`, which exposes the load balancer to the internet. Narrow it for real workloads.
- Mechanical change (MD037): spaces just inside emphasis markers (`* text*`, `**text **`) were removed; the wording is unchanged.

## Related

- [overview](./README.md)
- [Getting started with the AWS CDK](./getting-started.md)
- [Developing AWS CDK applications](./develop.md)
