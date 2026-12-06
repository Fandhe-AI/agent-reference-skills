---
source: https://docs.aws.amazon.com/lambda/latest/dg/services-msk-tutorial.html
---

# Tutorial: Using an Amazon MSK event source mapping to invoke a Lambda Event Function

## Signature / Usage

In this tutorial, you perform the following:
- Create a Lambda Event Function in the same AWS account as an existing Amazon MSK cluster.
- Configure networking and authentication for Lambda to communicate with Amazon MSK.
- Set up a Lambda Amazon MSK event source mapping, which runs your function when events show up in the topic.

After you are finished with these steps, when events are sent to Amazon MSK, you can set up a function to process those events automatically with your own custom Lambda code.

 **What can you do with this feature?**

**Example solution: Use an MSK event source mapping to deliver live scores to your customers.**

Consider the following scenario: Your company hosts a web application where your customers can view information about live events, such as sports games. Information updates from the game are provided to your team through a Kafka topic on Amazon MSK. You want to design a solution that consumes updates from the MSK topic to provide an updated view of the live event to customers inside an application you develop. You have decided on the following design approach: Your client applications communicate with a serverless backend hosted in AWS. Clients connect over websocket sessions using the Amazon API Gateway WebSocket API.

In this solution, you need a component that reads MSK events, performs some custom logic to prepare those events for the application layer and then forwards that information to the API Gateway API. You can implement this component with AWS Lambda, by providing your custom logic in a function, then calling it with a AWS Lambda Amazon MSK event source mapping.

For more information about implementing solutions using the Amazon API Gateway WebSocket API, see [WebSocket API tutorials](https://docs.aws.amazon.com/apigateway/latest/developerguide/websocket-api-chat-app.html) in the API Gateway documentation.

### Prerequisites

An AWS account with the following preconfigured resources:

**To fulfill these prerequisites, we recommend following [Getting started using Amazon MSK](https://docs.aws.amazon.com/msk/latest/developerguide/getting-started.html) in the Amazon MSK documentation.**
- An Amazon MSK cluster. See [Create an Amazon MSK cluster](https://docs.aws.amazon.com/msk/latest/developerguide/create-cluster.html) in *Getting started using Amazon MSK*.
- The following configuration:
  - Ensure **IAM role-based authentication** is **Enabled** in your cluster security settings. This improves your security by limiting your Lambda Event Function to only access the Amazon MSK resources needed. This is enabled by default on new Amazon MSK clusters.
  - Ensure **Public access** is off in your cluster networking settings. Restricting your Amazon MSK cluster's access to the internet improves your security by limiting how many intermediaries handle your data. This is enabled by default on new Amazon MSK clusters.
- A Kafka topic in your Amazon MSK cluster to use for this solution. See [Create a topic](https://docs.aws.amazon.com/msk/latest/developerguide/create-topic.html) in *Getting started using Amazon MSK*.
- A Kafka admin host set up to retrieve information from your Kafka cluster and send Kafka events to your topic for testing, such as an Amazon EC2 instance with the Kafka admin CLI and Amazon MSK IAM library installed. See [Create a client machine](https://docs.aws.amazon.com/msk/latest/developerguide/create-client-machine.html) in *Getting started using Amazon MSK*.

Once you have set up these resources, gather the following information from your AWS account to confirm that you are ready to continue.
- The name of your Amazon MSK cluster. You can find this information in the Amazon MSK console.
- The cluster UUID, part of the ARN for your Amazon MSK cluster, which you can find in the Amazon MSK console. Follow the procedures in [Listing clusters](https://docs.aws.amazon.com/msk/latest/developerguide/msk-list-clusters.html) in the Amazon MSK documentation to find this information.
- The security groups associated with your Amazon MSK cluster. You can find this information in the Amazon MSK console. In the following steps, refer to these as your {{clusterSecurityGroups}}.
- The id of the Amazon VPC containing your Amazon MSK cluster. You can find this information by identifying subnets associated with your Amazon MSK cluster in the Amazon MSK console, then identifying the Amazon VPC associated with the subnet in the Amazon VPC Console.
- The name of the Kafka topic used in your solution. You can find this information by calling your Amazon MSK cluster with the Kafka `topics` CLI from your Kafka admin host. For more information about the topics CLI, see [Adding and removing topics](https://kafka.apache.org/documentation/#basic_ops_add_topic) in the Kafka documentation.
- The name of a consumer group for your Kafka topic, suitable for use by your Lambda Event Function. This group can be created automatically by Lambda, so you don't need to create it with the Kafka CLI. If you do need to manage your consumer groups, to learn more about the consumer-groups CLI, see [Managing Consumer Groups](https://kafka.apache.org/documentation/#basic_ops_consumer_group) in the Kafka documentation.

The following permissions in your AWS account:
- Permission to create and manage a function.
- Permission to create IAM policies and associate them with your function.
- Permission to create Amazon VPC endpoints and alter networking configuration in the Amazon VPC hosting your Amazon MSK cluster.

#### Install the AWS Command Line Interface

If you have not yet installed the AWS Command Line Interface, follow the steps at [Installing or updating the latest version of the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html) to install it.

The tutorial requires a command line terminal or shell to run commands. In Linux and macOS, use your preferred shell and package manager.

> [!NOTE]
> In Windows, some Bash CLI commands that you commonly use with Lambda (such as `zip`) are not supported by the operating system's built-in terminals. To get a Windows-integrated version of Ubuntu and Bash, [install the Windows Subsystem for Linux](https://docs.microsoft.com/en-us/windows/wsl/install-win10).

### Configure network connectivity for Lambda to communicate with Amazon MSK

 Use AWS PrivateLink to connect Lambda and Amazon MSK. You can do so by creating interface Amazon VPC endpoints in the Amazon VPC console. For more information about networking configuration, see [Configuring your Amazon MSK cluster and Amazon VPC network for Lambda](https://docs.aws.amazon.com/lambda/latest/dg/with-msk-cluster-network.html).

When a Amazon MSK event source mapping runs on the behalf of a Lambda Event Function, it assumes the function's execution role. This IAM role authorizes the mapping to access resources secured by IAM, such as your Amazon MSK cluster. Although the components share an execution role, the Amazon MSK mapping and your function have separate connectivity requirements for their respective tasks, as shown in the following diagram.

Your event source mapping belongs to your Amazon MSK cluster security group. In this networking step, create Amazon VPC endpoints from your Amazon MSK cluster VPC to connect the event source mapping to the Lambda and STS services. Secure these endpoints to accept traffic from your Amazon MSK cluster security group. Then, adjust the Amazon MSK cluster security groups to allow the event source mapping to communicate with the Amazon MSK cluster.

 You can configure the following steps using the AWS Management Console.

**To configure interface Amazon VPC endpoints to connect Lambda and Amazon MSK**

1. Create a security group for your interface Amazon VPC endpoints, {{endpointSecurityGroup}}, that allows inbound TCP traffic on 443 from {{clusterSecurityGroups}}. Follow the procedure in [Create a security group](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/working-with-security-groups.html#creating-security-group) in the Amazon EC2 documentation to create a security group. Then, follow the procedure in [Add rules to a security group](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/working-with-security-groups.html#adding-security-group-rule) in the Amazon EC2 documentation to add appropriate rules.

   **Create a security group with the following information:**

   When adding your inbound rules, create a rule for each security group in {{clusterSecurityGroups}}. For each rule:
   - For **Type**, select **HTTPS**.
   - For **Source**, select one of {{clusterSecurityGroups}}.

1. Create an endpoint connecting the Lambda service to the Amazon VPC containing your Amazon MSK cluster. Follow the procedure in [Create an interface endpoint](https://docs.aws.amazon.com/vpc/latest/privatelink/create-interface-endpoint.html).

   **Create an interface endpoint with the following information:**
   - For **Service name**, select `com.amazonaws.{{regionName}}.lambda`, where {{regionName}} hosts your function.
   - For **VPC**, select the Amazon VPC containing your Amazon MSK cluster.
   - For **Security groups**, select {{endpointSecurityGroup}}, which you created earlier.
   - For **Subnets**, select the subnets that host your Amazon MSK cluster.
   - For **Policy**, provide the following policy document, which secures the endpoint for use by the Lambda service principal for the `lambda:InvokeFunction` action.

     ```
     {
         "Statement": [
             {
                 "Action": "lambda:InvokeFunction",
                 "Effect": "Allow",
                 "Principal": {
                     "Service": [
                         "lambda.amazonaws.com"
                     ]
                 },
                 "Resource": "*"
             }
         ]
     }
     ```
   - Ensure **Enable DNS name** remains set.

1. Create an endpoint connecting the AWS STS service to the Amazon VPC containing your Amazon MSK cluster. Follow the procedure in [Create an interface endpoint](https://docs.aws.amazon.com/vpc/latest/privatelink/create-interface-endpoint.html).

   **Create an interface endpoint with the following information:**
   - For **Service name**, select AWS STS.
   - For **VPC**, select the Amazon VPC containing your Amazon MSK cluster.
   - For **Security groups**, select {{endpointSecurityGroup}}.
   - For **Subnets**, select the subnets that host your Amazon MSK cluster.
   - For **Policy**, provide the following policy document, which secures the endpoint for use by the Lambda service principal for the `sts:AssumeRole` action.

     ```
     {
         "Statement": [
             {
                 "Action": "sts:AssumeRole",
                 "Effect": "Allow",
                 "Principal": {
                     "Service": [
                         "lambda.amazonaws.com"
                     ]
                 },
                 "Resource": "*"
             }
         ]
     }
     ```
   - Ensure **Enable DNS name** remains set.

1. For each security group associated with your Amazon MSK cluster, that is, in {{clusterSecurityGroups}}, allow the following:
   - Allow all inbound and outbound TCP traffic on 9098 to all of {{clusterSecurityGroups}}, including within itself.
   - Allow all outbound TCP traffic on 443.

   Some of this traffic is allowed by default security group rules, so if your cluster is attached to a single security group, and that group has default rules, additional rules are not necessary. To adjust security group rules, follow the procedures in [Add rules to a security group](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/working-with-security-groups.html#adding-security-group-rule) in the Amazon EC2 documentation.

   **Add rules to your security groups with the following information:**
   - For each inbound rule or outbound rule for port 9098, provide
     - For **Type**, select **Custom TCP**.
     - For **Port range**, provide 9098.
     - For **Source**, provide one of {{clusterSecurityGroups}}.
   - For each inbound rule for port 443, for **Type**, select **HTTPS**.

### Create an IAM role for Lambda to read from your Amazon MSK topic

Identify the auth requirements for Lambda to read from your Amazon MSK topic, then define them in a policy. Create a role, {{lambdaAuthRole}}, that authorizes Lambda to use those permissions. Authorize actions on your Amazon MSK cluster using `kafka-cluster` IAM actions. Then, authorize Lambda to perform Amazon MSK `kafka` and Amazon EC2 actions needed to discover and connect to your Amazon MSK cluster, as well as CloudWatch actions so Lambda can log what it has done.

**To describe the auth requirements for Lambda to read from Amazon MSK**

1. Write an IAM policy document (a JSON document), {{clusterAuthPolicy}}, that allows Lambda to read from your Kafka topic in your Amazon MSK cluster using your Kafka consumer group. Lambda requires a Kafka consumer group to be set when reading.

   Alter the following template to align with your prerequisites:

   *JSON*

   ```json
   {
       "Version":"2012-10-17",
       "Statement": [
           {
               "Effect": "Allow",
               "Action": [
                   "kafka-cluster:Connect",
                   "kafka-cluster:DescribeGroup",
                   "kafka-cluster:AlterGroup",
                   "kafka-cluster:DescribeTopic",
                   "kafka-cluster:ReadData",
                   "kafka-cluster:DescribeClusterDynamicConfiguration"
               ],
               "Resource": [
                   "arn:aws:kafka:{{us-east-1}}:{{111122223333}}:cluster/{{mskClusterName}}/{{cluster-uuid}}",
                   "arn:aws:kafka:{{us-east-1}}:{{111122223333}}:topic/{{mskClusterName}}/{{cluster-uuid}}/{{mskTopicName}}",
                   "arn:aws:kafka:{{us-east-1}}:{{111122223333}}:group/{{mskClusterName}}/{{cluster-uuid}}/{{mskGroupName}}"
               ]
           }
       ]
   }
   ```

   For more information, consult [Configuring Lambda permissions for Amazon MSK event source mappings](https://docs.aws.amazon.com/lambda/latest/dg/with-msk-permissions.html). When writing your policy:
   - Replace {{us-east-1}} and {{111122223333}} with the AWS Region and AWS account of your Amazon MSK cluster.
   - For {{mskClusterName}}, provide the name of your Amazon MSK cluster.
   - For {{cluster-uuid}}, provide the UUID in the ARN for your Amazon MSK cluster.
   - For {{mskTopicName}}, provide the name of your Kafka topic.
   - For {{mskGroupName}}, provide the name of your Kafka consumer group.

1. Identify the Amazon MSK, Amazon EC2 and CloudWatch permissions required for Lambda to discover and connect your Amazon MSK cluster, and log those events.

   The `AWSLambdaMSKExecutionRole` managed policy permissively defines the required permissions. Use it in the following steps.

   In a production environment, assess `AWSLambdaMSKExecutionRole` to restrict your execution role policy based on the principle of least privilege, then write a policy for your role that replaces this managed policy.

For details about the IAM policy language, see the [IAM documentation](https://docs.aws.amazon.com/iam/).

Now that you have written your policy document, create an IAM policy so you can attach it to your role. You can do this using the console with the following procedure.

**To create an IAM policy from your policy document**

1. Sign in to the AWS Management Console and open the IAM console at [https://console.aws.amazon.com/iam/](https://console.aws.amazon.com/iam/).

1. In the navigation pane on the left, choose **Policies**.

1. Choose **Create policy**.

1. In the **Policy editor** section, choose the **JSON** option.

1. Paste {{clusterAuthPolicy}}.

1. When you are finished adding permissions to the policy, choose **Next**.

1. On the **Review and create** page, type a **Policy Name** and a **Description** (optional) for the policy that you are creating. Review **Permissions defined in this policy** to see the permissions that are granted by your policy.

1. Choose **Create policy** to save your new policy.

For more information, see [Creating IAM policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_create.html) in the IAM documentation.

Now that you have appropriate IAM policies, create a role and attach them to it. You can do this using the console with the following procedure.

**To create an execution role in the IAM console**

1. Open the [Roles page](https://console.aws.amazon.com/iam/home#/roles) in the IAM console.

1. Choose **Create role**.

1. Under **Trusted entity type**, choose **AWS service**.

1. Under **Use case**, choose **Lambda**.

1. Choose **Next**.

1. Select the following policies:
   - {{clusterAuthPolicy}}
   - `AWSLambdaMSKExecutionRole`

1. Choose **Next**.

1. For **Role name**, enter {{lambdaAuthRole}} and then choose **Create role**.

For more information, see [Defining Lambda Event Function permissions with an execution role](https://docs.aws.amazon.com/lambda/latest/dg/lambda-intro-execution-role.html).

### Create a Lambda Event Function to read from your Amazon MSK topic

Create a Lambda Event Function configured to use your IAM role. You can create your function using the console.

**To create a function using your auth configuration**

1. Open the Lambda console and select **Create Event Function** from the header.

1. Select **Author from scratch**.

1. For **Function name**, provide an appropriate name of your choice.

1. For **Runtime**, choose the **Latest supported** version of `Node.js` to use the code provided in this tutorial.

1. Choose **Change default execution role**.

1. Select **Use an existing role**.

1. For **Existing role**, select {{lambdaAuthRole}}.

In a production environment, you usually need to add further policies to the execution role for your Lambda Event Function to meaningfully process your Amazon MSK events. For more information on adding policies to your role, see [Add or remove identity permissions](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_manage-attach-detach.html#add-policies-console) in the IAM documentation.

### Create an event source mapping to your Lambda Event Function

Your Amazon MSK event source mapping provides the Lambda service the information necessary to invoke your Lambda when appropriate Amazon MSK events occur. You can create a Amazon MSK mapping using the console. Create a Lambda trigger, then the event source mapping is automatically set up.

**To create a Lambda trigger (and event source mapping)**

1. Navigate to your Lambda Event Function's overview page.

1. In the Event Function overview section, choose **Add trigger** on the bottom left.

1. In the **Select a source** dropdown, select **Amazon MSK**.

1. Don't set **authentication**.

1. For **MSK cluster**, select your cluster's name.

1. For **Batch size**, enter 1. This step makes this feature easier to test, and is not an ideal value in production.

1. For **Topic name**, provide the name of your Kafka topic.

1. For **Consumer group ID**, provide the id of your Kafka consumer group.

### Update your Lambda Event Function to read your streaming data

 Lambda provides information about Kafka events through the event method parameter. For an example structure of a Amazon MSK event, see [Example event](https://docs.aws.amazon.com/lambda/latest/dg/with-msk.html#msk-sample-event). After you understand how to interpret Lambda forwarded Amazon MSK events, you can alter your Lambda Event Function code to use the information they provide.

 Provide the following code to your Lambda Event Function to log the contents of a Lambda Amazon MSK event for testing purposes:

#### JavaScript

**SDK for JavaScript (v3)**
 There's more on GitHub. Find the complete example and learn how to set up and run in the [Serverless examples](https://github.com/aws-samples/serverless-snippets/tree/main/integration-msk-to-lambda) repository.
Consuming an Amazon MSK event with Lambda using JavaScript.

```javascript
exports.handler = async (event) => {
    // Iterate through keys
    for (let key in event.records) {
      console.log('Key: ', key)
      // Iterate through records
      event.records[key].map((record) => {
        console.log('Record: ', record)
        // Decode base64
        const msg = Buffer.from(record.value, 'base64').toString()
        console.log('Message:', msg)
      }) 
    }
}
```
Consuming an Amazon MSK event with Lambda using TypeScript.

```javascript
import { MSKEvent, Context } from "aws-lambda";
import { Buffer } from "buffer";
import { Logger } from "@aws-lambda-powertools/logger";

const logger = new Logger({
  logLevel: "INFO",
  serviceName: "msk-handler-sample",
});

export const handler = async (
  event: MSKEvent,
  context: Context
): Promise<void> => {
  for (const [topic, topicRecords] of Object.entries(event.records)) {
    logger.info(`Processing key: ${topic}`);

    // Process each record in the partition
    for (const record of topicRecords) {
      try {
        // Decode the message value from base64
        const decodedMessage = Buffer.from(record.value, 'base64').toString();

        logger.info({
          message: decodedMessage
        });
      }
      catch (error) {
        logger.error('Error processing event', { error });
        throw error;
      }
    };
  }
}
```

#### Python

**SDK for Python (Boto3)**
 There's more on GitHub. Find the complete example and learn how to set up and run in the [Serverless examples](https://github.com/aws-samples/serverless-snippets/tree/main/integration-msk-to-lambda) repository.
Consuming an Amazon MSK event with Lambda using Python.

```python
import base64

def lambda_handler(event, context):
    # Iterate through keys
    for key in event['records']:
        print('Key:', key)
        # Iterate through records
        for record in event['records'][key]:
            print('Record:', record)
            # Decode base64
            msg = base64.b64decode(record['value']).decode('utf-8')
            print('Message:', msg)
```

#### Rust

**SDK for Rust**
 There's more on GitHub. Find the complete example and learn how to set up and run in the [Serverless examples](https://github.com/aws-samples/serverless-snippets/tree/main/integration-msk-to-lambda) repository.
Consuming an Amazon MSK event with Lambda using Rust.

```rust
use aws_lambda_events::event::kafka::KafkaEvent;
use lambda_runtime::{run, service_fn, tracing, Error, LambdaEvent};
use base64::prelude::*;
use serde_json::{Value};
use tracing::{info};

/// Pre-Requisites:
/// 1. Install Cargo Lambda - see https://www.cargo-lambda.info/guide/getting-started.html
/// 2. Add packages tracing, tracing-subscriber, serde_json, base64
///
/// This is the main body for the function.
/// Write your code inside it.
/// There are some code example in the following URLs:
/// - https://github.com/awslabs/aws-lambda-rust-runtime/tree/main/examples
/// - https://github.com/aws-samples/serverless-rust-demo/

async fn function_handler(event: LambdaEvent<KafkaEvent>) -> Result<Value, Error> {

    let payload = event.payload.records;

    for (_name, records) in payload.iter() {

        for record in records {

         let record_text = record.value.as_ref().ok_or("Value is None")?;
         info!("Record: {}", &record_text);

         // perform Base64 decoding
         let record_bytes = BASE64_STANDARD.decode(record_text)?;
         let message = std::str::from_utf8(&record_bytes)?;
         
         info!("Message: {}", message);
        }

    }

    Ok(().into())
}

#[tokio::main]
async fn main() -> Result<(), Error> {

    // required to enable CloudWatch error logging by the runtime
    tracing::init_default_subscriber();
    info!("Setup CW subscriber!");

    run(service_fn(function_handler)).await
}
```

You can provide function code to your Lambda using the console.

**To update function code using the console code editor**

1. Open the [Event Functions page](https://console.aws.amazon.com/lambda/home#/functions) of the Lambda console and select your function.

1. Select the **Code** tab.

1. In the **Code source** pane, select your source code file and edit it in the integrated code editor.

1. In the **DEPLOY** section, choose **Deploy** to update your function's code:

### Test your Lambda Event Function to verify it is connected to your Amazon MSK topic

You can now verify whether or not your Lambda is being invoked by the event source by inspecting CloudWatch event logs.

**To verify whether your Lambda Event Function is being invoked**

1. Use your Kafka admin host to generate Kafka events using the `kafka-console-producer` CLI. For more information, see [Write some events into the topic](https://kafka.apache.org/documentation/#quickstart_send) in the Kafka documentation. Send enough events to fill up the batch defined by batch size for your event source mapping defined in the previous step, or Lambda waits for more information to invoke.

1. If your function runs, Lambda writes what happened to CloudWatch. In the console, navigate to your Lambda Event Function's detail page.

1. Select the **Configuration** tab.

1. From the sidebar, select **Monitoring and operations tools**.

1. Identify the **CloudWatch log group** under **Logging configuration**. The log group should start with `/aws/lambda`. Choose the link to the log group.

1. In the CloudWatch console, inspect the **Log events** for the log events Lambda has sent to the log stream. Identify if there are log events containing the message from your Kafka event, as in the following image. If there are, you have successfully connected a Lambda Event Function to Amazon MSK with a Lambda event source mapping.

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/services-msk-tutorial.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/services-msk-tutorial.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Dropped languages: .NET, Go, Java, PHP, Ruby (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- Omitted: 3 image(s) (figures and screenshots); sentences that refer to them are kept, and the figures are not reproduced.
- The `{{...}}` values in the commands, code and text are placeholders as written in the source page (the replaceable values of the Markdown twin), not literal values; replace them before running the commands or building the code.
- Caution: this tutorial changes an existing AWS environment: it creates a security group and interface Amazon VPC endpoints in the VPC of your existing Amazon MSK cluster, an IAM policy and role, a Lambda Event Function and an event source mapping. Run it in a test account or environment, and review and delete the resources you no longer need.
- Intentionally broad: the Lambda and AWS STS interface endpoint policy examples use `"Resource": "*"` with the principal limited to the Lambda service principal; narrow them for real use.

## Related

- [integrating-other-services](./README.md)
