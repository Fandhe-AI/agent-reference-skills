---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.launch-ec2-instance.html
---

# Step 1: Launch an Amazon EC2 instance

## Signature / Usage

When your Amazon DynamoDB Accelerator (DAX) cluster is available, you can launch an Amazon EC2 instance in your default Amazon Virtual Private Cloud (Amazon VPC). You can then install and run DAX client software on that instance.

**To launch an EC2 instance**

1. Sign in to the AWS Management Console and open the Amazon EC2 console at [https://console.aws.amazon.com/ec2/](https://console.aws.amazon.com/ec2/).

1. Choose **Launch Instance**, and do the following:

   **Step 1: Choose an Amazon Machine Image (AMI)**

   1. In the list of AMIs, find the **Amazon Linux AMI**, and choose **Select**.

   **Step 2: Choose an Instance Type**

   1. In the list of instance types, choose **t2.micro**.

   1. Choose **Next: Configure Instance Details**.

   **Step 3: Configure Instance Details**

   1. For **Network**, choose your default VPC.

   1. Choose **Next: Add Storage**.

   **Step 4: Add Storage**

   1. Skip this step by choosing **Next: Add Tags**.

   **Step 5: Add Tags**

   1. Skip this step by choosing **Next: Configure Security Group**.

   **Step 6: Configure Security Group**

   1. Choose **Select an existing security group**.

   1. In the list of security groups, choose **default**. This is the default security group for your VPC.

   1. Choose **Next: Review and Launch**.

   **Step 7: Review Instance Launch**

   1. Choose **Launch**.

1. In the **Select an existing key pair or create a new key pair** window, do one of the following:
   - If you don't have an Amazon EC2 key pair, choose **Create a new key pair** and follow the instructions. You are asked to download a private key file (`.pem` file). You need this file later when you log in to your Amazon EC2 instance.
   - If you already have an existing Amazon EC2 key pair, go to **Select a key pair** and choose your key pair from the list. You must already have the private key file (`.pem` file) available in order to log in to your Amazon EC2 instance.

1. After configuring your key pair, choose **Launch Instances**.

1. In the console navigation pane, choose **EC2 Dashboard**, and then choose the instance that you launched. In the lower pane, on the **Description** tab, find the **Public DNS** for your instance, for example: `ec2-11-22-33-44.us-west-2.compute.amazonaws.com`. Make a note of this public DNS name because you need it for [Step 3: Configure an Amazon EC2 instance](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.configure-ec2-instance.html).

> [!NOTE]
> It takes a few minutes for your Amazon EC2 instance to become available. In the meantime, proceed to [Step 2: Create a user and policy](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.create-user-policy.html) and follow the instructions there.

Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.configure-ec2-instance.html

```
ssh -i {{my-keypair.pem}} ec2-user@{{public-dns-name}}
```

### Developing with the DynamoDB Accelerator (DAX) client

To use DAX from an application, you use the DAX client for your programming language. The DAX client is designed for minimal disruption to your existing Amazon DynamoDB applications—with only a few simple code modifications needed.

> [!NOTE]
> DAX clients for various programming languages are available on the following site:
> [http://dax-sdk.s3-website-us-west-2.amazonaws.com](http://dax-sdk.s3-website-us-west-2.amazonaws.com)

This section demonstrates how to launch an Amazon EC2 instance in your default Amazon VPC, connect to the instance, and run a sample application. It also provides information about how to modify your existing application so that it can use your DAX cluster.

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.launch-ec2-instance.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.launch-ec2-instance.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20): merged as "Developing with the DynamoDB Accelerator (DAX) client" (decision 2026-12-02).
- Omitted: the "Topics" link list (the category README lists the pages) of the source page.
- Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.configure-ec2-instance.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; relevant because the borrowed `ssh` command connects to the EC2 instance that this page launches.
- Corrected from the official docs: the source says "** Step 1: Choose"; the space of the source sits inside the opening emphasis marker of the bold text, which Markdown renders as literal asterisks, so the space is moved before the marker.
- Corrected from the official docs: the source says "** Select a key pair"; the space of the source sits inside the opening emphasis marker of the bold text, which Markdown renders as literal asterisks, so the space is moved before the marker.

## Related

- [in-memory-acceleration-with-dax](./README.md)
- [dax-consistency](./dax-consistency.md)
- [dax-client-create-user-policy](./dax-client-create-user-policy.md)
