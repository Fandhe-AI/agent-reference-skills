---
source: https://docs.aws.amazon.com/cli/latest/userguide/cli-services-ec2-sg.html
---

# Creating, configuring, and deleting Amazon EC2 security groups in the AWS CLI

## Signature / Usage

You can create a security group for your Amazon Elastic Compute Cloud (Amazon EC2) instances that essentially operates as a firewall, with rules that determine what network traffic can enter and leave. 

Use the AWS Command Line Interface (AWS CLI) to create a security group, add rules to existing security groups, and delete security groups. 

> [!NOTE]
> For additional command examples, see the [AWS CLI reference guide](https://docs.aws.amazon.com/cli/latest/reference/index.html).

### Prerequisites

To run the `ec2` commands, you need to:
- Install and configure the AWS CLI. For more information, see [Installing or updating to the latest version of the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html) and [Authentication and access credentials for the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-authentication.html).
- Set your IAM permissions to allow for Amazon EC2 access. For more information about IAM permissions for Amazon EC2, see [IAM policies for Amazon EC2](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/iam-policies-for-amazon-ec2.html) in the *Amazon EC2 User Guide*.

### Create a security group

You can create security groups associated with virtual private clouds (VPCs) .

The following [`aws ec2 create-security-group`](https://docs.aws.amazon.com/cli/latest/reference/ec2/create-security-group.html) example shows how to create a security group for a specified VPC.

```
$ aws ec2 create-security-group --group-name {{my-sg}} --description "{{My security group}}" --vpc-id {{vpc-1a2b3c4d}}
{
    "GroupId": "sg-903004f8"
}
```

To view the initial information for a security group, run the [`aws ec2 describe-security-groups`](https://docs.aws.amazon.com/cli/latest/reference/ec2/describe-security-groups.html) command. You can reference an EC2-VPC security group only by its security group ID (`group-id`, for example `sg-903004f8`), not its name.

```
$ aws ec2 describe-security-groups --group-ids {{sg-903004f8}}
{
    "SecurityGroups": [
        {
            "IpPermissionsEgress": [
                {
                    "IpProtocol": "-1",
                    "IpRanges": [
                        {
                            "CidrIp": "0.0.0.0/0"
                        }
                    ],
                    "UserIdGroupPairs": []
                }
            ],
            "Description": "My security group",
            "IpPermissions": [],
            "GroupName": "my-sg",
            "VpcId": "vpc-1a2b3c4d",
            "OwnerId": "123456789012",
            "GroupId": "sg-903004f8"
        }
    ]
}
```

### Add rules to your security group

When you run an Amazon EC2 instance, you must enable rules in the security group to allow incoming network traffic for your means of connecting to the image. 

For example, if you're launching a Windows instance, you typically add a rule to allow inbound traffic on TCP port 3389 to support Remote Desktop Protocol (RDP). If you're launching a Linux instance, you typically add a rule to allow inbound traffic on TCP port 22 to support SSH connections. 

Use the [`aws ec2 authorize-security-group-ingress`](https://docs.aws.amazon.com/cli/latest/reference/ec2/authorize-security-group-ingress.html) command to add a rule to your security group. A required parameter of this command is the public IP address of your computer, or the network (in the form of an address range) that your computer is attached to, in [CIDR](https://wikipedia.org/wiki/Classless_Inter-Domain_Routing) notation.

> [!NOTE]
> We provide the following service, [https://checkip.global.api.aws/](https://checkip.global.api.aws/), to enable you to determine your public IP address. To find other services that can help you identify your IP address, use your browser to search for "*what is my IP address*". If you connect through an ISP or from behind your firewall using a dynamic IP address (through a NAT gateway from a private network), your address can change periodically. In that case, you must find out the range of IP addresses used by client computers.

The following example shows how to add a rule for RDP (TCP port 3389) to an EC2-VPC security group with the ID `sg-903004f8` using your IP address.

To start, find your IP address.

```
$ curl https://checkip.amazonaws.com
{{x.x.x.x}}
```

You can then add the IP address to your security group by running the [`aws ec2 authorize-security-group-ingress`](https://docs.aws.amazon.com/cli/latest/reference/ec2/authorize-security-group-ingress.html) command.

```
$ aws ec2 authorize-security-group-ingress --group-id {{sg-903004f8}} --protocol tcp --port 3389 --cidr {{x.x.x.x/x}}
```

Adapted (not in the official docs): the source describes this rule as SSH between instances in the same security group, but `--cidr` allows SSH from the specified address range, not from group members.

The following command adds another rule to enable SSH to instances in the security group from the specified CIDR address range.

```
$ aws ec2 authorize-security-group-ingress --group-id {{sg-903004f8}} --protocol tcp --port 22 --cidr {{x.x.x.x/x}}
```

Adapted (not in the official docs): the output below also lists the TCP 3389 rule, because `authorize-security-group-ingress` adds rules without replacing existing ones.

To view the changes to the security group, run the [`aws ec2 describe-security-groups`](https://docs.aws.amazon.com/cli/latest/reference/ec2/describe-security-groups.html) command.

```
$ aws ec2 describe-security-groups --group-ids {{sg-903004f8}}
{
    "SecurityGroups": [
        {
            "IpPermissionsEgress": [
                {
                    "IpProtocol": "-1",
                    "IpRanges": [
                        {
                            "CidrIp": "0.0.0.0/0"
                        }
                    ],
                    "UserIdGroupPairs": []
                }
            ],
            "Description": "My security group",
            "IpPermissions": [
                {
                    "ToPort": 3389,
                    "IpProtocol": "tcp",
                    "IpRanges": [
                        {
                            "CidrIp": "{{x.x.x.x/x}}"
                        }
                    ],
                    "UserIdGroupPairs": [],
                    "FromPort": 3389
                },
                {
                    "ToPort": 22,
                    "IpProtocol": "tcp",
                    "IpRanges": [
                        {
                            "CidrIp": "{{x.x.x.x/x}}"
                        }
                    ],
                    "UserIdGroupPairs": [],
                    "FromPort": 22
                }
            ],
            "GroupName": "my-sg",
            "OwnerId": "123456789012",
            "GroupId": "sg-903004f8"
        }
    ]
}
```

### Delete your security group

To delete a security group, run the [`aws ec2 delete-security-group`](https://docs.aws.amazon.com/cli/latest/reference/ec2/delete-security-group.html) command. 

> [!NOTE]
> You can't delete a security group if it's currently attached to an environment.

The following command example deletes an EC2-VPC security group.

```
$ aws ec2 delete-security-group --group-id {{sg-903004f8}}
```

### References

**AWS CLI reference:**
- [`aws ec2`](https://docs.aws.amazon.com/cli/latest/reference/ec2/index.html)
- [`aws ec2 authorize-security-group-ingress`](https://docs.aws.amazon.com/cli/latest/reference/ec2/authorize-security-group-ingress.html)
- [`aws ec2 create-security-group`](https://docs.aws.amazon.com/cli/latest/reference/ec2/create-security-group.html)
- [`aws ec2 delete-security-group`](https://docs.aws.amazon.com/cli/latest/reference/ec2/delete-security-group.html)
- [`aws ec2 describe-security-groups`](https://docs.aws.amazon.com/cli/latest/reference/ec2/describe-security-groups.html)

**Other reference:**
- [Amazon Elastic Compute Cloud Documentation](https://docs.aws.amazon.com/ec2/)
- To view and contribute to AWS SDK and AWS CLI code examples, see the [AWS Code Examples Repository](https://github.com/awsdocs/aws-doc-sdk-examples/) on *GitHub*.

## Notes

- Corrected from the official docs: the sample `describe-security-groups` output listed only the TCP 22 rule; because `authorize-security-group-ingress` does not replace existing rules, the TCP 3389 rule added earlier is also shown.
- Corrected from the official docs: the source says an EC2-VPC security group is referenced by its `vpc-id`; a security group is identified by its security group ID (`--group-ids` / `--group-id`), while `vpc-id` identifies the VPC.
- Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-services-ec2-sg.html (Markdown twin https://docs.aws.amazon.com/cli/latest/userguide/cli-services-ec2-sg.md; retrieved 2026-12-02; guide Document history latest entry 2025-03-20)
- Mechanical change: the source's bold callout labels (Note, Important, Warning) are written as GitHub alerts (`> [!NOTE]` etc.); the text is unchanged.
- Mechanical change: the page-internal links are written as absolute URLs of this page, list-marker and link-text spacing is normalized to satisfy markdownlint, and the Topics list is omitted; the text is unchanged.
- Corrected from the official docs: the sample `describe-security-groups` outputs omit commas after the `Description` value and after the `IpRanges` arrays, which makes them invalid JSON; the commas are added.
- Corrected from the official docs: the SSH rule uses `--cidr`, so it allows SSH from that address range; the source's "same security group" wording is changed (to allow members of a group as the source, use `--source-group` instead of `--cidr`).
- `aws ec2 delete-security-group` deletes the security group; the example in the source uses a placeholder group ID, so check the ID before running it.
- The `"CidrIp": "0.0.0.0/0"` values in the output examples are default rules that allow all destinations (egress) as displayed by the command. Do not copy `0.0.0.0/0` into an ingress rule you create; restrict ingress rules to the address range you need, as the page's `checkip` note describes.
- The commands in this page are examples run against your own AWS account and incur the usual charges. Resource names, IDs, and ARNs in the examples are placeholders; replace them with your own values and run the commands only in an account and Region where changes are acceptable.
- Mechanical change: links that the Markdown twin wraps whole in a code span (a backtick before the opening bracket and after the closing parenthesis, so the link is not rendered) are written as links whose text is code-formatted, as on the rendered page; the text is unchanged.

## Related

- [aws-cli-examples](./README.md)
- [Using Amazon EC2 in the AWS CLI](./cli-services-ec2.md)
- [Creating, displaying, and deleting Amazon EC2 key pairs in the AWS CLI](./cli-services-ec2-keypairs.md)
- [Launching, listing, and deleting Amazon EC2 instances in the AWS CLI](./cli-services-ec2-instances.md)
