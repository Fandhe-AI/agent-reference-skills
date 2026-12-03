---
source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/quickref-ec2-elastic-ip.html
---

# Allocate and associate Elastic IP addresses with CloudFormation

## Signature / Usage

The following template snippets are examples related to Elastic IP addresses (EIPs) in Amazon EC2. These examples cover allocation, association, and management of EIPs for your instances.

### Allocate an Elastic IP address and associate it with an Amazon EC2 instance

The following snippet allocates an Amazon EC2 Elastic IP (EIP) address and associates it with an Amazon EC2 instance using an [AWS::EC2::EIP](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-ec2-eip.html) resource. You can allocate an EIP address from an address pool owned by AWS or from an address pool created from a public IPv4 address range you bring to AWS for use with your AWS resources using [bring your own IP addresses (BYOIP)](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-byoip.html). In this example, the EIP is allocated from an address pool owned by AWS.

For more information about Elastic IP addresses, see [Elastic IP address](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/elastic-ip-addresses-eip.html) in the *Amazon EC2 User Guide*.

#### JSON

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed.

```json
"ElasticIP": {
    "Type": "AWS::EC2::EIP",
    "Properties": {
        "InstanceId": {
            "Ref": "Ec2Instance"
        }
    }
}
```

#### YAML

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed.

```yaml
ElasticIP:
  Type: AWS::EC2::EIP
  Properties:
    InstanceId: !Ref EC2Instance
```

### Associate an Elastic IP address to an Amazon EC2 instance by specifying the IP address

The following snippet associates an existing Amazon EC2 Elastic IP address to an EC2 instance using an [AWS::EC2::EIPAssociation](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-ec2-eipassociation.html) resource. You must first allocate an Elastic IP address for use in your account. An Elastic IP address can be associated with a single instance.

#### JSON

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed. Placeholder markers written as double braces around example values were removed (the values are examples to replace; `{{resolve:ssm:...}}` dynamic references are kept).

```json
"IPAssoc": {
  "Type": "AWS::EC2::EIPAssociation",
  "Properties": {
    "InstanceId": {
      "Ref": "Ec2Instance"
    },
    "EIP": "192.0.2.0"
  }
}
```

#### YAML

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed. Placeholder markers written as double braces around example values were removed (the values are examples to replace; `{{resolve:ssm:...}}` dynamic references are kept).

```yaml
IPAssoc:
  Type: AWS::EC2::EIPAssociation
  Properties:
    InstanceId: !Ref EC2Instance
    EIP: 192.0.2.0
```

### Associate an Elastic IP address to an Amazon EC2 instance by specifying the allocation ID of the IP address

The following snippet associates an existing Elastic IP address to an Amazon EC2 instance by specifying the allocation ID using an [AWS::EC2::EIPAssociation](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-ec2-eipassociation.html) resource. An allocation ID is assigned to an Elastic IP address upon Elastic IP address allocation. 

#### JSON

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed. Placeholder markers written as double braces around example values were removed (the values are examples to replace; `{{resolve:ssm:...}}` dynamic references are kept).

```json
"IPAssoc": {
    "Type": "AWS::EC2::EIPAssociation",
    "Properties": {
        "InstanceId": {
            "Ref": "Ec2Instance"
        },
        "AllocationId": "eipalloc-1234567890abcdef0"
    }
}
```

#### YAML

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed. Placeholder markers written as double braces around example values were removed (the values are examples to replace; `{{resolve:ssm:...}}` dynamic references are kept).

```yaml
IPAssoc:
  Type: AWS::EC2::EIPAssociation
  Properties:
    InstanceId: !Ref EC2Instance
    AllocationId: eipalloc-1234567890abcdef0
```

## Notes

- Source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/quickref-ec2-elastic-ip.html (Markdown twin https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/quickref-ec2-elastic-ip.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Adapted (not in the official docs): the Markdown twin of the source puts display line numbers (`1.`, `2.`, ...) at the start of every line of 6 code blocks; they are removed so the templates can be copied as they are (the rendered page shows the same code without them). The code is otherwise unchanged unless another Adapted line says so.
- Adapted (not in the official docs): the source marks example values with double braces (for example `{{t3.micro}}`); the markers were removed from the code blocks, because an unquoted `{{...}}` in YAML is parsed as a flow mapping and in UserData it would end up in the script. The values are examples to replace; the `{{resolve:ssm:...}}` dynamic references are real CloudFormation syntax and are kept.
- Distance: `gcp-iac` covers Google Cloud's Infrastructure Manager and Terraform, not CloudFormation templates.

## Related

- [template-snippets](./README.md)
- [CloudFormation template snippets](./template-snippets.md)
- [General template snippets](./quickref-general.md)
- [Configure Amazon EC2 Auto Scaling resources with CloudFormation](./quickref-ec2-auto-scaling.md)
- [Configure Application Auto Scaling resources with CloudFormation](./quickref-application-auto-scaling.md)
- [AWS Billing Console template snippets](./quickref-billingconductor.md)
- [CloudFormation template snippets](./quickref-cloudformation.md)
- [Amazon CloudFront template snippets](./quickref-cloudfront.md)
- [Amazon CloudWatch template snippets](./quickref-cloudwatch.md)
- [Amazon CloudWatch Logs template snippets (part 1 of 2)](./quickref-cloudwatchlogs-1.md)
- [Amazon CloudWatch Logs template snippets (part 2 of 2)](./quickref-cloudwatchlogs-2.md)
- [Amazon DynamoDB template snippets](./quickref-dynamodb.md)
- [Configure Amazon EC2 instances with CloudFormation](./quickref-ec2-instance-config.md)
- [Create launch templates with CloudFormation](./quickref-ec2-launch-templates.md)
- [Manage security groups with CloudFormation](./quickref-ec2-sg.md)
- [Configure Amazon VPC resources with CloudFormation](./quickref-ec2-vpc.md)
- [Amazon Elastic Container Service sample templates](./quickref-ecs.md)
- [Amazon Elastic File System Sample Template](./quickref-efs.md)
