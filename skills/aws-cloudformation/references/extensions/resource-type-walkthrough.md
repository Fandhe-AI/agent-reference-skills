---
source: https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-walkthrough.html
---

# Walkthrough: Develop a resource type

## Signature / Usage

In this walkthrough, we'll use the CloudFormation CLI to create a sample resource type, `Example::Testing::WordPress`. This includes modeling the schema, developing the handlers to test those handlers, all the way to performing a dry run to get the resource type ready to submit to the CloudFormation registry. We'll be coding our new resource type in Java, and using the `us-west-2` Region.

> [!NOTE]
> This walkthrough may reference sample resources that have been deleted. For a resource creation workflow, including a walkthrough of an example resource type in Python, see the [Resource Types walkthrough](https://catalog.workshops.aws/cfn101/en-US/advanced/resource-types) in the [CloudFormation Workshop](https://catalog.workshops.aws/cfn101/en-US/).

### Prerequisites

For purposes of this walkthrough, it's assumed you have already set up the CloudFormation CLI and associated tooling for your Java development environment:

[Set up your environment for extension development and install the CLI](https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/what-is-cloudformation-cli.html#resource-type-setup)

### Create the resource type development project

Before we can actually design and implement our resource type, we'll need to generate a new resource type project, and then import it into our IDE.

> [!NOTE]
> This walkthrough uses the Community Edition of the [IntelliJ IDEA](https://www.jetbrains.com/idea/).

#### Initiate the project

1. Use the `init` command to create your resource type project and generate the files it requires.

   ```sh
   $ cfn init
   Initializing new project
   ```

1. The `init` command launches a wizard that walks you through setting up the project, including specifying the resource name. For this walkthrough, specify `Example::Testing::WordPress`.

   ```
   Enter resource type identifier (Organization::Service::Resource): Example::Testing::WordPress
   ```

   The wizard then enables you to select the appropriate language plugin. In this example, only the Java language plugin is installed, so the wizard defaults to it:

   ```
   One language plugin found, defaulting to java
   ```

1. Specify the package name. For this walkthrough, use `com.example.testing.wordpress`

   ```
   Enter a package name (empty for default 'com.example.testing.wordpress'): com.example.testing.wordpress
   Initialized a new project in /workplace/tobflem/example-testing-wordpress
   ```

Initiating the project includes generating the files needed to develop the resource type. For example:

```
$ ls -1
README.md
example-testing-wordpress.json
lombok.config
pom.xml
rpdk.log
src
target
template.yml
```

#### Import the project into your IDE

In order to guarantee that any project dependencies are correctly resolved, you must import the generated project into your IDE with Maven support.

For example, if you are using IntelliJ IDEA, you would need to do the following:

1. From the **File** menu, choose **New**, then choose **Project From Existing Sources**.

1. Navigate to the project directory.

1. In the **Import Project** dialog box, choose **Import project from external model** and then choose **Maven**.

1. Choose **Next** and accept any defaults to complete importing the project.

### Model the resource type

When you initiate the resource type project, an example resource type schema file is included to help start you modeling your resource type. This is a JSON file named for your resource, and contains an example of a typical resource type schema. In the case of our example resource, the schema file is named `example-testing-wordpress.json`.

1. In your IDE, open `example-testing-wordpress.json`.

1. Paste the following schema in place of the default example schema currently in the file.

   This schema defines a resource, `Example::Testing::WordPress`, that provisions a WordPress site. The resource itself contains four properties, only two of which can be set by users: `Name`, and `SubnetId`. The other two properties, `InstanceId` and `PublicIp`, are read-only, meaning they can't be set by users, but will be assigned during resource creation. Both of these properties also serve as identifiers for the resource when it's provisioned.

   As we'll see later in the walkthrough, creating a WordPress site actually requires more information than represented in our resource model. However, we'll be handling that information on behalf of the user in the code for the resource `create` handler.

   Adapted (not in the official docs): the `SubnetId` pattern is anchored and uses 8 or 17 hex digits.

   ```json
   {
     "typeName": "Example::Testing::WordPress",
     "description": "An example resource that creates a website based on WordPress 5.2.2.",
     "sourceUrl": "https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-walkthrough.html",
     "properties": {
       "Name": {
         "description": "A name associated with the website.",
         "type": "string",
         "pattern": "^[a-zA-Z0-9]{1,219}\\Z",
         "minLength": 1,
         "maxLength": 219
       },
       "SubnetId": {
         "description": "A subnet in which to host the website.",
         "pattern": "^(subnet-[a-f0-9]{8}|subnet-[a-f0-9]{17})\\Z",
         "type": "string"
       },
       "InstanceId": {
         "description": "The ID of the instance that backs the WordPress site.",
         "type": "string"
       },
       "PublicIp": {
         "description": "The public IP for the WordPress site.",
         "type": "string"
       }
     },
     "required": [
       "Name",
       "SubnetId"
     ],
   "handlers": {
       "create": {
         "permissions": [
           "ec2:AuthorizeSecurityGroupIngress",
           "ec2:CreateSecurityGroup",
           "ec2:DeleteSecurityGroup",
           "ec2:DescribeInstances",
           "ec2:DescribeSubnets",
           "ec2:CreateTags",
           "ec2:RunInstances"
         ]
       },
       "read": {
         "permissions": [
           "ec2:DescribeInstances"
         ]
       },
       "delete": {
         "permissions": [
           "ec2:DeleteSecurityGroup",
           "ec2:DescribeInstances",
           "ec2:TerminateInstances"
         ]
       }
     },
     "additionalProperties": false,
     "primaryIdentifier": [
       "/properties/PublicIp",
       "/properties/InstanceId"
     ],
     "readOnlyProperties": [
       "/properties/PublicIp",
       "/properties/InstanceId"
     ]
   }
   ```

1. Update the auto-generated files in the resource type package so that they reflect the changes we've made to the resource type schema.

   When we first initiated the resource type project, the CloudFormation CLI generated supporting files and code for our resource type. Since we've made changes to the resource type schema, we'll need to regenerate that code to ensure that it reflects the updated schema. To do this, we use the generate command:

   ```sh
   $ cfn generate
   Generated files for Example::Testing::WordPress
   ```

> [!NOTE]
> When using Maven, as part of the build process the `generate` command is automatically run before the code is compiled. So your changes will never get out of sync with the generated code.  
> Be aware the CloudFormation CLI must be in a location Maven/the system can find. For more information, see [Set up your environment for extension development and install the CLI](https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/what-is-cloudformation-cli.html#resource-type-setup).

### Implement the Resource handler

Now that we have our resource type schema specified, we can start implementing the behavior we want the resource type to exhibit during each resource operation. To do this, we'll have to implement the various event handlers, including:
- Adding any necessary dependencies
- Writing code to implement the various resource operation handlers.

> [!IMPORTANT]
> The Java handler implementation steps are omitted from this page (see Notes), so this page alone cannot complete creating and deleting the WordPress resource. Follow the official implementation steps in the source walkthrough ([Walkthrough: Develop a resource type](https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-walkthrough.html)) for the `CallbackContext`, `CreateHandler`, and `DeleteHandler` code before running the test, submit, and provisioning steps below, which depend on those handlers.

#### Implement the Create handler

With the necessary dependency specified, we can now start writing the handlers that actually implement the resource's functionality. For our example resource, we'll implement just the `create` and `delete` operation handlers.

To create a WordPress site, our resource `create` handler will have to accomplish the following:
- Gather and define inputs that we'll need to create the underlying AWS resources on behalf of the user. These are details we're managing for them, since this is a very high-level resource type.
- Create an Amazon EC2 instance using a special AMI vended by Bitnami from the AMI Marketplace that bootstraps WordPress.
- Create a security group that the instance will belong to so you can access the WordPress site from your browser.
- Change the security group rules to dictate what the networking rules are for web access to the WordPress site.
- If something goes wrong with creating the resource, attempt to delete the security group.

##### Define the CallbackContext

Because our create handler is more complex than simply calling a single API, it takes some time to complete. However, each handler times out after one minute. To work around this issue, we'll write our handlers as state machines. A handler can exit with one of three states: `SUCCESS`, `IN_PROGRESS`, and `FAILED`. To wait on stabilization of underlying resources, we can return an `IN_PROGRESS` state with a CallbackContext. The CallbackContext will hold details about the current state of the execution. When we return an `IN_PROGRESS` state and a CallbackContext, CloudFormation will re-invoke the handler and pass the CallbackContext in with the request. You can then make decisions based on what is included in the context.

The CallbackContext is modeled as a POJO so you can define what information you want to pass between state transitions explicitly.

1. In your IDE, open the `CallbackContext.java` file, located in the `src/main/java/com/example/testing/wordpress` folder.

##### Code the Create handler

1. In your IDE, open the `CreateHandler.java` file, located in the `src/main/java/com/example/testing/wordpress/CreateHandler.java` folder.

##### Update the Create handler unit test

Because our resource type is a high-level abstraction, a lot of implementation behavior isn't apparent by the name alone. As such, we'll need to make some additions to our unit tests so that we're not calling the live API operations that are necessary to create the WordPress site.

1. In your IDE, open the `CreateHandlerTest.java` file, located in the `src/test/java/com/example/testing/wordpress` folder.

#### Implement the Delete handler

We'll also need to implement a delete handler. At a high level, the delete handler needs to accomplish the following:

1. Find the security groups attached to the Amazon EC2 instance that's hosting the WordPress page.

1. Delete the instance.

1. Delete the security groups.

Again, we'll implement the delete handler as a state machine.

##### Code the Delete handler

1. In your IDE, open the `DeleteHandler.java` file, located in the `src/main/java/com/example/testing/wordpress` folder.

##### Update the Delete handler unit test

We'll also need to update the unit test for the delete handler.

1. In your IDE, open the `DeleteHandlerTest.java` file, located in the `src/test/java/com/example/testing/wordpress` folder.

### Test the resource type

Next, we'll use the AWS SAM CLI to test locally that our resource will work as expected once we submit it to the CloudFormation registry. To do this, we'll need to define tests for the SAM to run against our create and delete handlers.

#### Create the SAM test files

1. Create two files:
   - `{{package-root}}/sam-tests/create.json`
   - `{{package-root}}/sam-tests/delete.json`

   Where {{package-root}} is the root of the resource project. For our walkthrough example, the files would be:
   - `example-testing-wordpress/sam-tests/create.json`
   - `example-testing-wordpress/sam-tests/delete.json`

1. In `example-testing-wordpress/sam-tests/create.json`, paste the following test.

   Add the necessary information, such as credentials and log group name, and remove any comments in the file before testing.

   For `credentials`, use temporary credentials for an IAM role (such as `PowerUserAccess` or `Developer`) in your personal AWS account. Specify the `accessKeyId`, `secretAccessKey`, and `sessionToken` with their corresponding values. For instructions on how to copy IAM role credentials from the AWS access portal, see [Manual credential refresh](https://docs.aws.amazon.com/singlesignon/latest/userguide/howtogetcredentials.html#how-to-get-temp-credentials-manual) in the *AWS IAM Identity Center User Guide*. The settings for the IAM role you choose determine [how long the temporary credentials are valid](https://docs.aws.amazon.com/singlesignon/latest/userguide/howtosessionduration.html).

   Using the AWS CLI, you can call an [AWS STS API](https://docs.aws.amazon.com/STS/latest/APIReference/) like `AssumeRole` or `GetFederationToken` and then capture the resulting output. For more information, see [Using temporary credentials with AWS resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_use-resources.html) in the *IAM User Guide*.

> [!NOTE]
> In the past, it was common practice to use persistent credentials, such as IAM user credentials or even root credentials, but this is not recommended. For more information, see [Security best practices in IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html) in the *IAM User Guide*.

   ```json
   {
       "credentials": {
           # Real credentials need to go here.
           "accessKeyId": "",
           "secretAccessKey": "",
           "sessionToken": ""
       },
       "action": "CREATE",
       "request": {
           "clientRequestToken": "4b90a7e4-b790-456b-a937-0cfdfa211dfe", # Can be any UUID.
           "desiredResourceState": {
               "Name": "MyBlog",
               "SubnetId": "subnet-0bc6136e" # This should be a real subnet that exists in the account you're testing against.
           },
           "logicalResourceIdentifier": "MyResource"
       },
       "callbackContext": null
   }
   ```

1. In `example-testing-wordpress/sam-tests/delete.json`, paste the following test.

   Add the necessary information, such as credentials and log group name, and remove any comments in the file before testing.

   For `credentials`, use temporary credentials for an IAM role (such as `PowerUserAccess` or `Developer`) in your personal AWS account. Specify the `accessKeyId`, `secretAccessKey`, and `sessionToken` with their corresponding values. For instructions on how to copy IAM role credentials from the AWS access portal, see [Manual credential refresh](https://docs.aws.amazon.com/singlesignon/latest/userguide/howtogetcredentials.html#how-to-get-temp-credentials-manual) in the *AWS IAM Identity Center User Guide*. The settings for the IAM role you choose determine [how long the temporary credentials are valid](https://docs.aws.amazon.com/singlesignon/latest/userguide/howtosessionduration.html).

   Using the AWS CLI, you can call an [AWS STS API](https://docs.aws.amazon.com/STS/latest/APIReference/) like `AssumeRole` or `GetFederationToken` and then capture the resulting output. For more information, see [Using temporary credentials with AWS resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_use-resources.html) in the *IAM User Guide*.

> [!NOTE]
> In the past, it was common practice to use persistent credentials, such as IAM user credentials or even root credentials, but this is not recommended. For more information, see [Security best practices in IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html) in the *IAM User Guide*.

   ```json
   {
       "credentials": {
           # Real credentials need to go here.
           "accessKeyId": "",
           "secretAccessKey": "",
           "sessionToken": ""
       },
       "action": "DELETE",
       "request": {
           "clientRequestToken": "4b90a7e4-b790-456b-a937-0cfdfa211dfe",  # Can be any UUID.
           "desiredResourceState": {
               "Name": "MyBlog",
               "InstanceId": "i-0167b19dd4c1efbf3", # This should be the instance ID that was created in the "create.json" test.
               "SubnetId": "subnet-0bc6136e" # This should be a real subnet that exists in the account you're testing against.
           },
           "logicalResourceIdentifier": "MyResource"
       },
       "callbackContext": null
   }
   ```

#### Test the Create handler

Once you've created the `example-testing-wordpress/sam-tests/create.json` test file, you can use it to test your create handler.

Ensure Docker is running on your computer.

1. Invoke the SAM function from the resource package root directory using the following commands.

   ```sh
   $ sam local invoke TestEntrypoint --event sam-tests/create.json
   ```

> [!NOTE]
> Occasionally these tests will fail with a retry-able error. In such a case, run the tests again to determine whether the issue was transient.

   Because the create handler was written as a state machine, invoking the tests will return an output that represents a state. For example:

   Adapted (not in the official docs): replaced the account ID in the sample output with the documentation placeholder account ID `111122223333`.

   ```json
   {
       "callbackDelaySeconds": 0,
       "resourceModel": {
           "SubnetId": "subnet-0bc6136e",
           "Name": "MyBlog"
       },
       "callbackContext": {
           "instance": {
               "subnetId": "subnet-0bc6136e",
               "virtualizationType": "hvm",
               "capacityReservationSpecification": {
                   "capacityReservationPreference": "open"
               },
               "amiLaunchIndex": 0,
               "elasticInferenceAcceleratorAssociations": [],
               "sourceDestCheck": true,
               "stateReason": {
                   "code": "pending",
                   "message": "pending"
               },
               "instanceId": "i-0b6978477c0e9d358",
               "vpcId": "vpc-eb80788e",
               "hypervisor": "xen",
               "rootDeviceName": "/dev/sda1",
               "productCodes": [],
               "state": {
                   "code": 0,
                   "name": "pending"
               },
               "architecture": "x86_64",
               "ebsOptimized": false,
               "imageId": "ami-04fb0368671b6f138",
               "blockDeviceMappings": [],
               "stateTransitionReason": "",
               "clientToken": "207dc686-e95c-4df9-8fcb-ee22bbdde963",
               "instanceType": "m4.large",
               "cpuOptions": {
                   "threadsPerCore": 2,
                   "coreCount": 1
               },
               "monitoring": {
                   "state": "disabled"
               },
               "publicDnsName": "",
               "privateIpAddress": "172.0.0.133",
               "rootDeviceType": "ebs",
               "tags": [
                   {
                       "value": "MyBlog",
                       "key": "Name"
                   }
               ],
               "launchTime": 1567718644000,
               "elasticGpuAssociations": [],
               "licenses": [],
               "networkInterfaces": [
                   {
                       "networkInterfaceId": "eni-0e450b35a159b60fe",
                       "privateIpAddresses": [
                           {
                               "privateIpAddress": "172.0.0.133",
                               "primary": true
                           }
                       ],
                       "subnetId": "subnet-0bc6136e",
                       "description": "",
                       "groups": [
                           {
                               "groupName": "MyBlog-cbb70fca-4704-430b-b67b-7d6d550e0592",
                               "groupId": "sg-063679dc7681610c3"
                           }
                       ],
                       "ipv6Addresses": [],
                       "ownerId": "111122223333",
                       "sourceDestCheck": true,
                       "privateIpAddress": "172.0.0.133",
                       "interfaceType": "interface",
                       "macAddress": "02:e1:4b:d1:f7:40",
                       "attachment": {
                           "attachmentId": "eni-attach-0a01c63e4b45c4a5d",
                           "deleteOnTermination": true,
                           "deviceIndex": 0,
                           "attachTime": 1567718644000,
                           "status": "attaching"
                       },
                       "vpcId": "vpc-eb80788e",
                       "status": "in-use"
                   }
               ],
               "privateDnsName": "ip-172-0-0-133.us-west-2.compute.internal",
               "securityGroups": [
                   {
                       "groupName": "MyBlog-cbb70fca-4704-430b-b67b-7d6d550e0592",
                       "groupId": "sg-063679dc7681610c3"
                   }
               ],
               "placement": {
                   "groupName": "",
                   "tenancy": "default",
                   "availabilityZone": "us-west-2b"
               }
           },
           "stabilizationRetriesRemaining": 60
       },
       "status": "IN_PROGRESS"
   }
   ```

1. From the test response, copy the contents of the `callbackContext`, and paste it into the `callbackContext` section of the `example-testing-wordpress/sam-tests/create.json` file.

1. Invoke the `TestEntrypoint` function again.

   ```sh
   $ sam local invoke TestEntrypoint --event sam-tests/create.json
   ```

   If the resource has yet to complete provisioning, the test returns a response with a `status` of `IN_PROGRESS`. Once the resource has completed provisioning, the test returns a response with a `status` of `SUCCESS`. For example:

   ```json
   {
       "callbackDelaySeconds": 0,
       "resourceModel": {
           "InstanceId": "i-0b6978477c0e9d358",
           "PublicIp": "34.211.69.121",
           "SubnetId": "subnet-0bc6136e",
           "Name": "MyBlog"
       },
       "status": "SUCCESS"
   }
   ```

1. Repeat the previous two steps until the resource has completed.

When the resource completes provisioning, the test response contains both its `PublicIp` and `InstanceId`:
- You can use the `PublicIp` value to navigate to the WordPress site.
- You can use the `InstanceId` value to test the delete handler, as described below.

#### Test the Delete handler

Once you've created the `example-testing-wordpress/sam-tests/delete.json` test file, you can use it to test your delete handler.

Ensure Docker is running on your computer.

1. Invoke the `TestEntrypoint` function from the resource package root directory using the following commands.

   ```sh
   $ sam local invoke TestEntrypoint --event sam-tests/delete.json
   ```

> [!NOTE]
> Occasionally these tests will fail with a retriable error. In such a case, run the tests again to determine whether the issue was transient.

   As with the create handler, the delete handler was written as a state machine, so invoking the test will return an output that represents a state.

1. From the test response, copy the contents of the `callbackContext`, and paste it into the `callbackContext` section of the `example-testing-wordpress/sam-tests/delete.json` file.

1. Invoke the `TestEntrypoint` function again.

   ```sh
   $ sam local invoke TestEntrypoint --event sam-tests/delete.json
   ```

   If the resource has yet to complete provisioning, the test returns a response with a `status` of `IN_PROGRESS`. Once the resource has completed provisioning, the test returns a response with a `status` of `SUCCESS`.

1. Repeat the previous two steps until the resource has completed.

#### Performing resource contract tests

Resource contract tests verify that the resource type schema you've defined properly catches property values that will fail when passed to the underlying APIs called from within your resource handlers. This provides a way of validating user input before passing it to the resource handlers. For example, in the `Example::Testing::WordPress` resource type provide schema (in the `example-testing-wordpress.json` file), we specified regex patterns for the `Name` and `SubnetId` properties, and set the maximum length of `Name` as 219 characters. Contract tests are intended to stress and validate those input definitions.

##### Specify resource contract test override values

The CloudFormation CLI performs resource contract tests using input that's generated from the patterns you define in your resource's property definitions. However, some inputs can't be randomly generated. For example, the `Example::Testing::WordPress` resource requires an actual subnet ID for testing, not just a string that matches the appearance of a subnet ID. To test this property, we need to include a file with actual values for the resource contract tests to use `overrides.json` at the root of our project that looks like this:

1. Navigate to the root of your project.

1. Create a file named `overrides.json`.

1. Include the following override, specifying an actual subnet ID to use when performing resource contract tests.

   ```json
   {
       "CREATE": {
           "/SubnetId": "subnet-0bc6136e" # This should be a real subnet that exists in the account you're testing against.
       }
   }
   ```

##### Run the resource contract tests

To run resource contract tests, you'll need two shell sessions.

1. In a new session, run the following command:

   ```sh
   $ sam local start-lambda
   ```

1. From the resource package root directory, in a session that's aware of the CloudFormation CLI, run the `test` command:

   ```sh
   $ cfn test
   ```

   The session that's running `sam local start-lambda` will display information about the status of your tests.

### Submit the resource type

Once you have completed implementing and testing your resource provided, the final step is to submit it to the CloudFormation registry. This makes it available for use in stack operations in the account and region in which it was submitted.
- In a terminal, run the `submit` command to register the resource type in the us-west-2 region.

  ```sh
  $ cfn submit -v --region us-west-2
  ```

  The CloudFormation CLI validates the included resource type schema, packages your resource provide project and uploads it to the CloudFormation registry, and then returns a registration token.

  Adapted (not in the official docs): replaced the registration token in the sample output with a placeholder value that ends in `EXAMPLE`.

  ```
  Validating your resource specification...
  Packaging Java project
  Creating managed upload infrastructure stack
  Managed upload infrastructure stack was successfully created
  Registration in progress with token: 3c27b9e6-dca4-4892-ba4e-3c0EXAMPLE
  ```

Resource type registration is an asynchronous operation. You can use the supplied registration token to track the progress of your type registration request using the [DescribeTypeRegistration](https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_DescribeTypeRegistration.html) action of the CloudFormation API.

> [!NOTE]
> If you update your resource type, you can submit a new version of that resource type. Every time you submit your resource type, CloudFormation generates a new version of that resource type.  
> To set the default version of a resource type, use [`set-type-default-version`](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/set-type-default-version.html). For example:

```sh
$ aws cloudformation set-type-default-version \
  --type "RESOURCE" \
  --type-name "Example::Testing::WordPress" \
  --version-id "00000002"
```
To retrieve information about the versions of a resource type, use [`list-type-versions`](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/list-type-versions.html). For example:

```sh
$ aws cloudformation list-type-versions \
  --type "RESOURCE" \
  --type-name "Example::Testing::WordPress"
```

### Provision the resource in a CloudFormation stack

Once the registration request for your resource type has completed successfully, you can create a stack including resources of that type.

> [!NOTE]
> Use [DescribeTypeRegistration](https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_DescribeTypeRegistration.html) to determine when your resource type is successfully registration registered with a status of `COMPLETE`. You should also see your new resource type listed in the CloudFormation console.

1. Save the following JSON as a stack template, with the name `stack.json`.

   ```json
   {
       "AWSTemplateFormatVersion": "2010-09-09",
       "Description": "WordPress stack",
       "Resources": {
           "MyWordPressSite": {
               "Type": "Example::Testing::WordPress",
               "Properties": {
                   "SubnetId": "{{subnet-0bc6136e}}", ## Note that this should be replaced with a subnet that exists in your account.
                   "Name": "MyWebsite"
               }
           }
       }
   }
   ```

1. Use the template to create a stack.

> [!NOTE]
> This resource uses an official WordPress image on AWS Marketplace. In order to create the stack, you'll first need to visit the [AWS Marketplace](https://aws.amazon.com/marketplace/pp?sku=7eyp7o9i35afqvpvvh5gujt8w) and accept the terms and subscribe.

   Navigate to the folder in which you saved the `stack.json` file, and create a stack named `wordpress`.

   Adapted (not in the official docs): added the missing line-continuation backslash after `create-stack`.

   ```sh
   $ aws cloudformation create-stack \
     --region us-west-2 \
     --template-body "file://stack.json" \
     --stack-name "wordpress"
   ```

   As CloudFormation creates the stack, it should invoke your resource type create handler to provision a resource of type `Example::Testing::WordPress` as part of the `wordpress` stack.

As a final test of the resource type delete handler, you can delete the `wordpress` stack.

```sh
$ aws cloudformation delete-stack \
  --region us-west-2 \
  --stack-name wordpress
```

## Notes

- Source: https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-walkthrough.html (Markdown twin https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-walkthrough.md; retrieved 2026-12-02; guide Document history latest entry 2023-12-08)
- Dropped languages: Java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- Required step omitted here: the Java implementation of `CallbackContext`, `CreateHandler`, and `DeleteHandler` (and their unit tests) is not reproduced. The test, submit, and provisioning steps after it need those handlers, so follow the official implementation steps at the source URL first; this page alone does not complete creating and deleting the WordPress resource.
- Omitted: the Java code blocks and the Maven `pom.xml` dependency step (the `Add dependencies` subsection, which only introduces the Java SDK dependency).
- The `{{...}}` markers in the code blocks are placeholders from the source (values to replace), so the blocks are not valid as written until the markers are replaced.
- Adapted (not in the official docs): the source says "$ aws cloudformation create-stack "; the line-continuation backslash after `create-stack` is missing in the source, so the following options would run as separate commands, and it is added here.
- Adapted (not in the official docs): the sample output shows an account ID in `ownerId`; it is replaced with the documentation placeholder account ID `111122223333`.
- Adapted (not in the official docs): the sample output of `cfn submit` shows a registration token; it is replaced with a placeholder value that ends in `EXAMPLE`.
- Caution: the JSON examples are shown as in the source and are not valid JSON as written (the `credentials` examples contain `#` comment lines, and `stack.json` must have such comment lines removed before it is passed to `create-stack`).
- The `delete-stack` example deletes the stack and the resources that it created (subject to each resource deletion policy); confirm the stack name first and enable termination protection where appropriate.
- Corrected from the official docs: the source says "Currently, the only language plugin available is for Java"; https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/what-is-cloudformation-cli.html (retrieved 2026-12-02) shows "Currently, plugins are available for the following languages:" Go, Java, Python, and TypeScript. The wizard output "One language plugin found, defaulting to java" means that only the Java plugin is installed in this environment.
- Corrected from the official docs: the source `SubnetId` pattern `^(subnet-[a-f0-9]{13})|(subnet-[a-f0-9]{8})\\Z` specifies 13 hex digits and the alternation is not anchored as a whole. EC2 subnet IDs use 8 or 17 hex digits, so the pattern is `^(subnet-[a-f0-9]{8}|subnet-[a-f0-9]{17})\\Z`, which anchors both alternatives.
- Mechanical change: links that the Markdown twin wraps whole in a code span (a backtick before the opening bracket and after the closing parenthesis, so the link is not rendered) are written as links whose text is code-formatted, as on the rendered page; the text is unchanged.

## Related

- [extensions](./README.md)
- [Progress chaining, stabilization, and callback pattern](./resource-type-develop-stabilize.md)
- [Resource type troubleshooting](./resource-type-troubleshooting.md)
