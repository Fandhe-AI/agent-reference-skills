---
source: https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/setting-up-node-on-ec2-instance.html
---

# Setting up Node.js on an Amazon EC2 instance

## Signature / Usage

A common scenario for using Node.js with the SDK for JavaScript is to set up and run a Node.js web application on an Amazon Elastic Compute Cloud (Amazon EC2) instance. In this tutorial, you will create a Linux instance, connect to it using SSH, and then install Node.js to run on that instance.

### Prerequisites

This tutorial assumes that you have already launched a Linux instance with a public DNS name that is reachable from the internet and to which you are able to connect using SSH. For more information, see [Step 1: Launch an instance](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/EC2_GetStarted.html#ec2-launch-instance) in the *Amazon EC2 User Guide*.

> [!IMPORTANT]
> Use the **Amazon Linux 2023** Amazon Machine Image (AMI) when launching a new Amazon EC2 instance.

You must also have configured your security group to allow `SSH` (port 22), ` HTTP` (port 80), and `HTTPS` (port 443) connections. For more information about these prerequisites, see [Setting up with Amazon EC2](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/get-set-up-for-amazon-ec2.html) in the *Amazon EC2 User Guide*.

### Procedure

The following procedure helps you install Node.js on an Amazon Linux instance. You can use this server to host a Node.js web application.

**To set up Node.js on your Linux instance**

1. Connect to your Linux instance as `ec2-user` using SSH.

1. Install node version manager (`nvm`) by typing the following at the command line.

   > [!WARNING]
   > AWS does not control the following code. Before you run it, be sure to verify its authenticity and integrity. More information about this code can be found in the [nvm](https://github.com/nvm-sh/nvm/blob/master/README.md) GitHub repository.

   Adapted (not in the official docs): the official `curl ... | bash` one-liner is split into download, inspect and run steps.

   ```sh
   curl -fsSL -o install.sh https://raw.githubusercontent.com/nvm-sh/nvm/v0.39.7/install.sh
   less install.sh
   bash install.sh
   ```

   We will use `nvm` to install Node.js because `nvm` can install multiple versions of Node.js and allow you to switch between them.

1. Load `nvm` by typing the following at the command line.

   ```sh
   source ~/.bashrc
   ```

1. Use nvm to install the latest LTS version of Node.js by typing the following at the command line.

   ```sh
   nvm install --lts
   ```

   Installing Node.js also installs the Node Package Manager (`npm`) so you can install additional modules as needed.

1. Test that Node.js is installed and running correctly by typing the following at the command line.

   ```sh
   node -e "console.log('Running Node.js ' + process.version)"
   ```

   This displays the following message that shows the version of Node.js that is running.

    `Running Node.js {{VERSION}}`

> [!NOTE]
> The node installation only applies to the current Amazon EC2 session. If you restart your CLI session you need to use nvm again to enable the installed node version. If the instance is terminated, you need to install node again.The alternative is to make an Amazon Machine Image (AMI) of the Amazon EC2 instance once you have the configuration that you want to keep, as described in the following topic.

### Creating an Amazon Machine Image (AMI)

After you install Node.js on an Amazon EC2 instance, you can create an Amazon Machine Image (AMI) from that instance. Creating an AMI makes it easy to provision multiple Amazon EC2 instances with the same Node.js installation. For more information about creating an AMI from an existing instance, see [Creating an Amazon EBS-backed Linux AMI](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/creating-an-ami-ebs.html) in the *Amazon EC2 User Guide*.

## Notes

- Source: https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/setting-up-node-on-ec2-instance.html (Markdown twin https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/setting-up-node-on-ec2-instance.md; retrieved 2026-12-02; guide Document history latest entry 2025-04-10)
- Mechanical change (MD039): spaces inside link text such as `[ GitHub]` were removed; the wording is unchanged.
- Adapted (not in the official docs): the official `curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.39.7/install.sh | bash` is split into download, inspect (`less`) and run steps. The v0.39.7 URL is unchanged; verify the authenticity and integrity of the script as the Warning says.

## Related

- [code-examples-subset-with-guidance](./README.md)
- [SDK for JavaScript code examples](./sdk-code-samples.md)
