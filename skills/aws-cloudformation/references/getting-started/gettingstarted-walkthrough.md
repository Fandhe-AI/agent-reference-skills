---
source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/gettingstarted.walkthrough.html
---

# Creating your first stack

## Signature / Usage

This topic walks you through creating your first CloudFormation stack using the AWS Management Console. By following this tutorial, you'll learn how to provision basic AWS resources, monitor stack events, and generate outputs.

For this example, the CloudFormation template is written in YAML. YAML is a human-readable format that's widely used for defining infrastructure as code. As you learn more about CloudFormation, you might also encounter other templates in JSON format, but for this tutorial, YAML is chosen for its readability.

> [!NOTE]
> CloudFormation is free, but you'll be charged for the Amazon EC2 and Amazon S3 resources you create. However, if you're new to AWS, you can take advantage of the [Free Tier](https://aws.amazon.com/free/) to minimize or eliminate costs during this learning process.

### Prerequisites
- You must have access to an AWS account with an IAM user or role that has permissions to use Amazon EC2, Amazon S3, and CloudFormation, or administrative user access.
- You must have a Virtual Private Cloud (VPC) that has access to the internet. This walkthrough template requires a default VPC, which comes automatically with newer AWS accounts. If you don't have a default VPC, or if it was deleted, see the troubleshooting section in this topic for alternative solutions.

### Create a CloudFormation stack with the console

**To create a Hello world CloudFormation stack with the console**

1. Open the [CloudFormation console](https://console.aws.amazon.com/cloudformation/).

1. Choose **Create Stack**.

1. On the **Create stack** page, choose **Build with template studio**. The template opens in template studio.

1. To upload and validate the example template, do the following:

   1. Copy and paste the following CloudFormation template into the template editor:

      Adapted (not in the official docs): `SecurityGroupIds` uses `!GetAtt WebServerSecurityGroup.GroupId` instead of `!Ref WebServerSecurityGroup`, because `Ref` on a security group without `VpcId` returns the group name, not the ID.

      ```yaml
      AWSTemplateFormatVersion: 2010-09-09
      Description: CloudFormation Template for WebServer with Security Group and EC2 Instance
      
      Parameters:
        LatestAmiId:
          Description: The latest Amazon Linux 2 AMI from the Parameter Store
          Type: AWS::SSM::Parameter::Value<AWS::EC2::Image::Id>
          Default: '/aws/service/ami-amazon-linux-latest/amzn2-ami-hvm-x86_64-gp2'
      
        InstanceType:
          Description: WebServer EC2 instance type
          Type: String
          Default: t2.micro
          AllowedValues:
            - t3.micro
            - t2.micro
          ConstraintDescription: must be a valid EC2 instance type.
          
        MyIP:
          Description: Your IP address in CIDR format (e.g. 203.0.113.1/32).
          Type: String
          MinLength: '9'
          MaxLength: '18'
          Default: 0.0.0.0/0
          AllowedPattern: '^(\d{1,3}\.){3}\d{1,3}\/\d{1,2}$'
          ConstraintDescription: must be a valid IP CIDR range of the form x.x.x.x/x.
      
      Resources:
        WebServerSecurityGroup:
          Type: AWS::EC2::SecurityGroup
          Properties:
            GroupDescription: Allow HTTP access via my IP address
            SecurityGroupIngress:
              - IpProtocol: tcp
                FromPort: 80
                ToPort: 80
                CidrIp: !Ref MyIP
      
        WebServer:
          Type: AWS::EC2::Instance
          Properties:
            ImageId: !Ref LatestAmiId
            InstanceType: !Ref InstanceType
            SecurityGroupIds:
              - !GetAtt WebServerSecurityGroup.GroupId
            UserData: !Base64 |
              #!/bin/bash
              yum update -y
              yum install -y httpd
              systemctl start httpd
              systemctl enable httpd
              echo "<html><body><h1>Hello World!</h1></body></html>" > /var/www/html/index.html
      
      Outputs:
        WebsiteURL:
          Value: !Join
            - ''
            - - http://
              - !GetAtt WebServer.PublicDnsName
          Description: Website URL
      ```

      Before you move to the next step, let's take a moment to take a look at the template and understand some key CloudFormation concepts.
      - The **`Parameters`** section declares values that can be passed to the template when you create the stack. Resources specified later in the template reference these values and use the data. Parameters are an effective way to specify information that you don't want to store in the template itself. They're also a way to specify information that might be unique to the specific application or configuration you are deploying.
      - The template defines the following parameters:
        - **`LatestAmiId`** – Retrieves the latest Amazon Linux 2 AMI ID from the AWS Systems Manager Parameter Store.
        - **`InstanceType`** – Allows selection of the EC2 instance type (default: `t2.micro`, allowed: `t3.micro`, `t2.micro`). 
        - **`MyIP`** – Specifies the IP address range for HTTP access (default: 0.0.0.0/0, allowing access from any IP).
      - The **`Resources`** section contains the definitions of the AWS resources you want to create with the template. Resource declarations are an efficient way to specify all these configuration settings at once. When you include resource declarations in a template, you can create and configure all the declared resources by using that template to create a stack. You can also create new stacks from the same template to launch identical configurations of resources.
      - This template creates the following resources:
        - **`WebServerSecurityGroup`** – An EC2 security group that allows inbound HTTP traffic on port 80 from the specified IP range.
        - **`WebServer`** – An EC2 instance with the following configuration:
          - Uses the latest Amazon Linux 2 AMI
          - Applies the selected instance type
          - Adds the `WebServerSecurityGroup` to the `SecurityGroupIds` property
          - Includes a user data script to install Apache HTTP Server
      - A logical name is specified at the beginning of each resource and parameter declaration. For example, `WebServerSecurityGroup` is the logical name assigned to the EC2 security group resource. The `Ref` function is then used to reference resources and parameters by their logical names in other parts of the template. When one resource references another resource, this creates a dependency between them.
      - The **`Outputs`** section defines custom values that are returned after the stack creation. You can use the output values to return information from the resources in the stack, such as resource identifiers or URLs.
      - The template defines one output:
        - **`WebsiteURL`** – The URL of the deployed web server, constructed using the EC2 instance's public DNS name. The `Join` function helps combine the fixed `http://` with the variable `PublicDnsName` into a single string, making it easy to output the full URL of the web server.

   1. Choose **Validate** to make sure the YAML code is valid before uploading the template.

   1. Choose **Save and continue** to save the template to an S3 bucket.

   1. From the dialog box that opens, make a note of the name of the S3 bucket so you can delete it later. Then, choose **Confirm and continue**. This returns you to the CloudFormation console with the S3 path to your template specified.

1. On the **Create stack** page, choose **Next**.

1. On the **Specify stack details** page, type a name in the **Stack name** field. The stack name can't contain spaces. For this example, use **MyTestStack**.

1. Under **Parameters**, specify parameter values as follows:
   - **LatestAmiId**: This is set by default to the latest Amazon Linux 2 AMI.
   - **InstanceType**: Choose either **t2.micro** or **t3.micro** for the EC2 instance type.
> [!NOTE]
> If you're new to AWS, you can use the free tier to launch and use a `t2.micro` instance for free for 12 months (in Regions where `t2.micro` is unavailable, you can use a `t3.micro` instance under the free tier).

- **MyIP**: Specify your actual public IP address with a `/32` suffix. The `/32` suffix is used in CIDR notation to specify that a single IP address is allowed. It essentially means allow traffic to and from this specific IP address, and no others.

1. Choose **Next** twice to go to the **Review and create** page. For this tutorial, you can leave the defaults on the **Configure stack options** page as they are.

1. Review the information for the stack. When you're satisfied with the settings, choose **Submit**.

### Monitor stack creation

After you choose **Submit**, CloudFormation begins creating the resources that are specified in the template. Your new stack, **MyTestStack**, appears in the list at the top portion of the **CloudFormation** console. Its status should be `CREATE_IN_PROGRESS`. You can see detailed status for a stack by viewing its events.

**To view the events for the stack**

1. On the CloudFormation console, choose the stack **MyTestStack** in the list.

1. In the stack details pane, choose the **Events** tab.

   The console automatically refreshes the event list with the most recent events every 60 seconds.

The **Events** tab displays each major step in the creation of the stack sorted by the time of each event, with latest events on top.

The first event (at the bottom of the event list) is the start of the stack creation process:

`2024-12-23 18:54 UTC-7 MyTestStack CREATE_IN_PROGRESS User initiated`

Next are events that mark the beginning and completion of the creation of each resource. For example, creation of the EC2 instance results in the following entries:

`2024-12-23 18:59 UTC-7 WebServer CREATE_COMPLETE`

`2024-12-23 18:54 UTC-7 WebServer CREATE_IN_PROGRESS Resource creation initiated`

The `CREATE_IN_PROGRESS` event is logged when CloudFormation reports that it has begun to create the resource. The `CREATE_COMPLETE` event is logged when the resource is successfully created.

When CloudFormation has successfully created the stack, you will see the following event at the top of the **Events** tab:

`2024-12-23 19:17 UTC-7 MyTestStack CREATE_COMPLETE`

If CloudFormation can't create a resource, it reports a `CREATE_FAILED` event and, by default, rolls back the stack and deletes any resources that have been created. The **Status Reason** column displays the issue that caused the failure.

After the stack is created, you can go to the **Resources** tab to view the EC2 instance and security group you created.

### Test the web server

After the stack is successfully created, navigate to the **Outputs** tab in the CloudFormation console. Look for the **WebsiteURL** field. This will contain the public URL of your EC2 instance.

Open a browser and go to the URL listed under **WebsiteURL**. You should see a simple "Hello World\!" message displayed in the browser.

This confirms that your EC2 instance is running Apache HTTP Server and serving a basic web page.

### Troubleshooting

If you experience a rollback during stack creation, it might be due to a missing VPC. Here's how to resolve this issue.

#### No default VPC available

The template in this walkthrough requires a default VPC. If your stack creation fails because of VPC or subnet availability errors, you might not have a default VPC in your account. You have the following options:
- **Create a new default VPC** – You can create a new default VPC through the Amazon VPC console. For instructions, see [Create a default VPC](https://docs.aws.amazon.com/vpc/latest/userguide/work-with-default-vpc.html#create-default-vpc) in the *Amazon VPC User Guide*.
- **Modify the template to specify a subnet** – If you have a non-default VPC, you can modify the template to explicitly specify the VPC and subnet IDs. Add the following parameter to the template:

  ```yaml
    SubnetId:
      Description: The subnet ID to launch the instance into
      Type: AWS::EC2::Subnet::Id
  ```

  Also add a `VpcId` parameter and set it on the security group so that the group is created in the same VPC as the subnet:

  ```yaml
    VpcId:
      Description: The VPC that contains the subnet
      Type: AWS::EC2::VPC::Id
  ```

  ```yaml
    WebServerSecurityGroup:
      Type: AWS::EC2::SecurityGroup
      Properties:
        GroupDescription: Allow HTTP access via my IP address
        VpcId: !Ref VpcId
        SecurityGroupIngress:
          - IpProtocol: tcp
            FromPort: 80
            ToPort: 80
            CidrIp: !Ref MyIP
  ```

  Then, update the `WebServer` resource to include the subnet ID:

  ```yaml
    WebServer:
      Type: AWS::EC2::Instance
      Properties:
        ImageId: !Ref LatestAmiId
        InstanceType: !Ref InstanceType
        SecurityGroupIds:
          - !GetAtt WebServerSecurityGroup.GroupId
        SubnetId: !Ref SubnetId
        UserData: !Base64 |
          #!/bin/bash
          yum update -y
          yum install -y httpd
          systemctl start httpd
          systemctl enable httpd
          echo "<html><body><h1>Hello World!</h1></body></html>" > /var/www/html/index.html
  ```

  When creating the stack, you'll need to specify a subnet that has internet access for the web server to be reachable.

  Adapted (not in the official docs): for the web server to be reachable at `WebsiteURL`, the subnet must route to an internet gateway and the instance must get a public IPv4 address, and the VPC must have **DNS hostnames** (`enableDnsHostnames`) and **DNS resolution** (`enableDnsSupport`) enabled; otherwise `WebServer.PublicDnsName` is empty and `WebsiteURL` is just `http://`. Non-default subnets may have **Auto-assign public IPv4 address** disabled; either enable it on the subnet before creating the stack, or add `AssociatePublicIpAddress: true` through a network interface on `WebServer` (and then set `SubnetId` and `GroupSet` inside `NetworkInterfaces` instead of the top-level `SubnetId` / `SecurityGroupIds`).

### Clean up

To make sure you aren't charged for any unwanted services, you can clean up by deleting the stack and its resources. You can also delete the template object you uploaded to S3 (and its bucket, only if dedicated).

**To delete the stack and its resources**

1. Open the [CloudFormation console](https://console.aws.amazon.com/cloudformation/).

1. On the **Stacks** page, select the option next to the name of the stack you created (**MyTestStack**) and then choose **Delete**.

1. When prompted for confirmation, choose **Delete**.

1. Monitor the progress of the stack deletion process on the **Event** tab. The status for **MyTestStack** changes to `DELETE_IN_PROGRESS`. When CloudFormation completes the deletion of the stack, it removes the stack from the list.

If you are done working with the example template and no longer need the objects it uploaded to Amazon S3, delete them. The template storage bucket that CloudFormation used can be an existing bucket that is shared with other stacks in the Region, so do not empty the whole bucket.

Adapted (not in the official docs): the official procedure empties and deletes the whole bucket. Delete only the objects uploaded for this tutorial; delete the bucket itself only if you have confirmed that it is dedicated to this tutorial and nothing else uses it.

**To delete the template you uploaded (and the bucket only if it is dedicated)**

1. Open the [Amazon S3 console](https://console.aws.amazon.com/s3/).

1. In the navigation pane on the left side of the console, choose **Buckets**.

1. In the **Buckets** list, choose the name of the bucket that you noted when saving the template.

1. Select only the template object that was uploaded for this tutorial (check its name and **Last modified** time), and then choose **Delete**.

1. When prompted for confirmation, type **permanently delete** into the text field, and then choose **Delete objects**.

1. Only if the bucket was created just for this tutorial and holds no other objects or users: return to the **Buckets** list, select the option next to the bucket, choose **Empty** and then **Delete**, and confirm by typing the bucket name.

### Next steps

Congratulations\! You successfully created a stack, monitored its creations, and used its output.

To continue learning:
- Learn more about templates so that you can create your own. For more information, see [Working with CloudFormation templates](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/template-guide.html).
- Try the [Getting Started with CloudFormation](https://catalog.us-east-1.prod.workshops.aws/workshops/df7f72cf-4f10-4664-acb6-b30dc8d4bcf0/en-US) workshop for more hands-on practice with template creation.
- For a shortened version of [Getting Started with CloudFormation](https://catalog.us-east-1.prod.workshops.aws/workshops/df7f72cf-4f10-4664-acb6-b30dc8d4bcf0/en-US), see [Deploy applications on Amazon EC2](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/deploying.applications.html). This topic describes the same scenario of using a CloudFormation helper script, `cfn-init`, to bootstrap an Amazon EC2 instance.

### Signing up for an AWS account

#### Sign up for an AWS account

To get started with AWS, you need an AWS account. There are two ways to sign up for AWS. If you want complete control over account configuration and where your content is stored, or if you have regulated workloads such as HIPAA or FedRAMP, use [Sign up for AWS (advanced)](https://docs.aws.amazon.com/accounts/latest/reference/getting-started.html). If you are a new user and want to use a login you already own to sign in to AWS and create an AWS environment with preconfigured defaults in select [AWS Regions](https://docs.aws.amazon.com/accounts/latest/reference/project-regions.html), use [Sign up for AWS](https://docs.aws.amazon.com/accounts/latest/reference/sign-in-new.html).

> [!NOTE]
> For more information on how to manage who has access to what, see [Control CloudFormation access with AWS Identity and Access Management](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/control-access-with-iam.html).

## Notes

- Source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/gettingstarted.walkthrough.html (Markdown twin https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/gettingstarted.walkthrough.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/cfn-sign-up-for-aws.html (Markdown twin https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/cfn-sign-up-for-aws.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29): merged as "Signing up for an AWS account" (decision 2026-12-02).
- Omitted: the Topics link list (page navigation and thumbnails).
- Adapted from the official docs: `SecurityGroupIds` takes `!GetAtt WebServerSecurityGroup.GroupId` (the official text uses `!Ref`, which returns the group name when `VpcId` is not set). The non-default VPC workaround also adds a `VpcId` parameter that is set on `WebServerSecurityGroup` (not in the official docs).
- Intentionally public: the walkthrough template's `MyIP` parameter defaults to `0.0.0.0/0`, which opens HTTP port 80 (plaintext) of the web server to all IPv4 addresses. Use this only for the tutorial and pass your own `/32` address as `MyIP` in practice.
- Deletes resources: the Clean up section deletes the stack and the template object uploaded to Amazon S3. It deletes the bucket only when it is dedicated to the tutorial (the official text empties and deletes the whole bucket; see the Adapted line above).
- Adapted from the official docs: public IPv4 reachability guidance for non-default VPCs (subnet route to an internet gateway, **Auto-assign public IPv4 address**, or `AssociatePublicIpAddress: true` through a network interface) and the VPC DNS hostnames / DNS resolution requirement (needed for `PublicDnsName` to be non-empty) are added in the Adapted lines outside the fences; the official fences stay verbatim.

## Related

- [getting-started](./README.md)
- [How CloudFormation works](./cloudformation-overview.md)
