---
source: https://docs.aws.amazon.com/cli/latest/userguide/cli-services-ec2-instance-type-script.html
---

# Change an Amazon EC2 instance type with a bash script in the AWS CLI

## Signature / Usage

This bash scripting example for Amazon EC2 changes the instance type for an Amazon EC2 instance using the AWS Command Line Interface (AWS CLI). It stops the instance if it's running, changes the instance type, and then, if requested, restarts the instance. Shell scripts are programs designed to run in a command line interface.

> [!NOTE]
> For additional command examples, see the [AWS CLI reference guide](https://docs.aws.amazon.com/cli/latest/reference/index.html).

### Before you start

Before you can run any of the below examples, the following things need to be completed.
- Install and configure the AWS CLI. For more information, see [Installing or updating to the latest version of the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html) and [Authentication and access credentials for the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-authentication.html).
- The profile that you use must have permissions that allow the AWS operations performed by the examples.
- A running Amazon EC2 instance in the account for which you have permission to stop and modify. If you run the test script, it launches an instance for you, tests changing the type, and then terminates the instance.
- As an AWS best practice, grant this code least privilege, or only the permissions required to perform a task. For more information, see [Grant Least Privilege](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html#grant-least-privilege) in the *AWS Identity and Access Management (IAM) User Guide*.
- This code has not been tested in all AWS Regions. Some AWS services are available only in specific Regions. For more information, see [Service Endpoints and Quotas](https://docs.aws.amazon.com/general/latest/gr/aws-service-information.html) in the *AWS General Reference Guide*. 
- Running this code can result in charges to your AWS account. It is your responsibility to ensure that any resources created by this script are removed when you are done with them. 

### About this example

This example is written as a function in the shell script file `change_ec2_instance_type.sh` that you can `source` from another script or from the command line. Each script file contains comments describing each of the functions. Once the function is in memory, you can invoke it from the command line. For example, the following commands change the type of the specified instance to `t2.nano`:

Adapted (not in the official docs): the sourced function is called by name, without `./`, because `./change_ec2_instance_type` would look for an executable file.

```
$ source ./change_ec2_instance_type.sh
$ change_ec2_instance_type -i *instance-id* -t new-type
```

For the full example and downloadable script files, see [Change Amazon EC2 Instance Type](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/aws-cli/bash-linux/ec2/change-ec2-instance-type) in the *AWS Code Examples Repository* on *GitHub*.

### Parameters

**-i** - *(string)* Specifies the instance ID to modify.

**-t** - *(string)* Specifies the Amazon EC2 instance type to switch to.

**-r** - *(switch)* By default, this is unset. If `-r` is set, restarts the instance after the type switch.

**-f** - *(switch)* By default, the script prompts the user to confirm shutting down the instance before making the switch. If `-f` is set, the function doesn't prompt the user before shutting down the instance to make the type switch

**-v** - *(switch)* By default, the script operates silently and displays output only in the event of an error. If `-v` is set, the function displays status throughout its operation.

### Files

**`change_ec2_instance_type.sh`**  
The main script file contains the `change_ec2_instance_type()` function that performs the following tasks:  
- Verifies that the specified Amazon EC2 instance exists.
- Unless `-f` is selected, warns the user before stopping the instance.
- Changes the instance type
- If you set `-r`, restarts the instance and confirms that the instance is running
View the code for [`change_ec2_instance_type.sh`](https://github.com/awsdocs/aws-doc-sdk-examples/blob/main/aws-cli/bash-linux/ec2/change-ec2-instance-type/change_ec2_instance_type.sh) on *GitHub*.

**`test_change_ec2_instance_type.sh`**  
The file `test_change_ec2_instance_type.sh` script tests the various code paths for the `change_ec2_instance_type` function. If all steps in the test script work correctly, the test script removes all resources that it created.  
You can run the test script with the following parameters:  
- **-v** - *(switch)* The each test shows a pass/failure status as they run. By default, the tests runs silently and the output includes only the final overall pass/failure status.
- **-i** - *(switch)* The script pauses after each test to enable you to browse the intermediate results of each step. Enables you to examine the current status of the instance using the Amazon EC2 console. The script proceeds to the next step after you press *ENTER* at the prompt.
View the code for [`test_change_ec2_instance_type.sh`](https://github.com/awsdocs/aws-doc-sdk-examples/blob/main/aws-cli/bash-linux/ec2/change-ec2-instance-type/test_change_ec2_instance_type.sh) on *GitHub*.

**`awsdocs_general.sh`**  
The script file `awsdocs_general.sh` holds general purpose functions used across advanced examples for the AWS CLI.  
View the code for [`awsdocs_general.sh`](https://github.com/awsdocs/aws-doc-sdk-examples/blob/main/aws-cli/bash-linux/ec2/change-ec2-instance-type/awsdocs_general.sh) on *GitHub*.

### References

**AWS CLI reference:**
- [`aws ec2`](https://docs.aws.amazon.com/cli/v1/reference/ec2/index.html)
- [`aws ec2 describe-instances`](https://docs.aws.amazon.com/cli/v1/reference/ec2/describe-instances.html)
- [`aws ec2 modify-instance-attribute`](https://docs.aws.amazon.com/cli/v1/reference/ec2/modify-instance-attribute.html)
- [`aws ec2 start-instances`](https://docs.aws.amazon.com/cli/v1/reference/ec2/start-instances.html)
- [`aws ec2 stop-instances`](https://docs.aws.amazon.com/cli/v1/reference/ec2/stop-instances.html)
- [`aws ec2 wait instance-running`](https://docs.aws.amazon.com/cli/v1/reference/ec2/wait/instance-running.html)
- [`aws ec2 wait instance-stopped`](https://docs.aws.amazon.com/cli/v1/reference/ec2/wait/instance-stopped.html)

**Other reference:**
- [Amazon Elastic Compute Cloud Documentation](https://docs.aws.amazon.com/ec2/)
- To view and contribute to AWS SDK and AWS CLI code examples, see the [AWS Code Examples Repository](https://github.com/awsdocs/aws-doc-sdk-examples/) on *GitHub*.

## Notes

- Corrected from the official docs: the source invokes the sourced function as `./change_ec2_instance_type`; a shell function is called by name.
- Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-services-ec2-instance-type-script.html (Markdown twin https://docs.aws.amazon.com/cli/latest/userguide/cli-services-ec2-instance-type-script.md; retrieved 2026-12-02; guide Document history latest entry 2025-03-20)
- Mechanical change: the source's bold callout labels (Note, Important, Warning) are written as GitHub alerts (`> [!NOTE]` etc.); the text is unchanged.
- Mechanical change: the page-internal links are written as absolute URLs of this page, list-marker and link-text spacing is normalized to satisfy markdownlint, and the Topics list is omitted; the text is unchanged.
- The script stops the instance (the `-f` option skips the confirmation prompt) and the test script launches and terminates an instance in your account. Run it only against instances you may stop, and review the downloadable scripts first (see the source for the GitHub link).
- The commands in this page are examples run against your own AWS account and incur the usual charges. Resource names, IDs, and ARNs in the examples are placeholders; replace them with your own values and run the commands only in an account and Region where changes are acceptable.
- Mechanical change: links that the Markdown twin wraps whole in a code span (a backtick before the opening bracket and after the closing parenthesis, so the link is not rendered) are written as links whose text is code-formatted, as on the rendered page; the text is unchanged.

## Related

- [aws-cli-examples](./README.md)
- [Using Amazon EC2 in the AWS CLI](./cli-services-ec2.md)
- [Launching, listing, and deleting Amazon EC2 instances in the AWS CLI](./cli-services-ec2-instances.md)
