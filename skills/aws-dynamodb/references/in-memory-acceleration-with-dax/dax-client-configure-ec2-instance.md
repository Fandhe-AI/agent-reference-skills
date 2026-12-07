---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.configure-ec2-instance.html
---

# Step 3: Configure an Amazon EC2 instance

## Signature / Usage

When your Amazon EC2 instance is available, you can log in to the instance and prepare it for use.

> [!NOTE]
> The following steps assume that you are connecting to your Amazon EC2 instance from a computer running Linux. For other ways to connect, see [Connect to Your Linux Instance](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/AccessingInstances.html) in the *Amazon EC2 User Guide*.

**To configure the EC2 instance**

1. Open the Amazon EC2 console at [https://console.aws.amazon.com/ec2/](https://console.aws.amazon.com/ec2/).

1. Use the `ssh` command to log in to your Amazon EC2 instance, as shown in the following example.

   ```
   ssh -i {{my-keypair.pem}} ec2-user@{{public-dns-name}}
   ```

   You need to specify your private key file (`.pem` file) and the public DNS name of your instance. (See [Step 1: Launch an Amazon EC2 instance](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.launch-ec2-instance.html).)

   The login ID is `ec2-user`. No password is required.

1. After you log in to your EC2 instance, configure your AWS credentials as shown following. Enter your AWS access key ID and secret key (from [Step 2: Create a user and policy](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.create-user-policy.html)), and set the default Region name to your current Region. (In the following example, the default Region name is `us-west-2`.)

   ```
   aws configure

   AWS Access Key ID [None]: {{AKIAIOSFODNN7EXAMPLE}}
   AWS Secret Access Key [None]: {{wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY}}
   Default region name [None]: {{us-west-2}}
   Default output format [None]:
   ```

After launching and configuring your Amazon EC2 instance, you can test the functionality of DAX using one of the available sample applications. For more information, see [Step 4: Run a sample application](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.run-application.html).

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.configure-ec2-instance.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.configure-ec2-instance.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Caution: Step 6 of the procedure selects the **default** security group, and the `ssh` login of "Step 3: Configure an Amazon EC2 instance" comes from your computer. The Amazon VPC User Guide (https://docs.aws.amazon.com/vpc/latest/userguide/default-security-group.html, retrieved 2026-12-07) says that the default inbound rule of a default security group "Allows inbound traffic from all resources that are assigned to this security group", and the Amazon EC2 User Guide (https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/security-group-rules-reference.html, retrieved 2026-12-07) says "To connect to your instance, your security group must have inbound rules that allow SSH access" from "The public IPv4 address of your computer". The source procedure has no such rule, so the `ssh` command fails with only the default rules; see the Amazon EC2 User Guide for the rule.
- The access key ID and secret access key in the `aws configure` example are the AWS documentation placeholders (`AKIAIOSFODNN7EXAMPLE`); enter your own credentials only on the instance and never store them in a repository.

## Related

- [in-memory-acceleration-with-dax](./README.md)
- [dax-client-create-user-policy](./dax-client-create-user-policy.md)
- [dax-client-run-application-nodejs-3](./dax-client-run-application-nodejs-3.md)
