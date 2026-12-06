---
source: https://docs.aws.amazon.com/lambda/latest/dg/with-documentdb-tutorial.html
---

# Tutorial: Using AWS Lambda with Amazon DocumentDB Streams

## Signature / Usage

 In this tutorial, you create a basic Lambda Event Function that consumes events from an Amazon DocumentDB (with MongoDB compatibility) change stream. To complete this tutorial, you go through the following stages:
- Set up your Amazon DocumentDB cluster, connect to it, and activate change streams on it.
- Create your Lambda Event Function, and configure your Amazon DocumentDB cluster as an event source for your function.
- Test the setup by inserting items into your Amazon DocumentDB database.

### Create the Amazon DocumentDB cluster

1. Open the [Amazon DocumentDB console](https://console.aws.amazon.com/docdb/home#). Under **Clusters**, choose **Create**.

1. Create a cluster with the following configuration:
   - For **Cluster type**, choose **Instance-based cluster**. This is the default option.
   - Under **Cluster configuration**, make sure that **Engine version** 5.0.0 is selected. This is the default option.
   - Under **Instance configuration**:
     - For **DB instance class**, select **Memory optimized classes**. This is the default option.
     - For **Number of regular replica instances**, choose 1.
     - For **Instance class**, use the default selection.
   - Under **Authentication**, enter a username for the primary user, and then choose **Self managed**. Enter a password, then confirm it.
   - Keep all other default settings.

1. Choose **Create cluster**.

### Create the secret in Secrets Manager

While Amazon DocumentDB is creating your cluster, create an AWS Secrets Manager secret to store your database credentials. You'll provide this secret when you create the Lambda event source mapping in a later step.

**To create the secret in Secrets Manager**

1. Open the [Secrets Manager](https://console.aws.amazon.com/secretsmanager/home#) console and choose **Store a new secret**.

1. For **Choose secret type**, choose the following options:
   - Under **Basic details**:
     - **Secret type**: Credentials for your Amazon DocumentDB database
     - Under **Credentials**, enter the same username and password that you used to create your Amazon DocumentDB cluster.
     - **Database**: Choose your Amazon DocumentDB cluster.
     - Choose **Next**.

1. For **Configure secret**, choose the following options:
   - **Secret name**: `DocumentDBSecret`
   - Choose **Next**.

1. Choose **Next**.

1. Choose **Store**.

1. Refresh the console to verify that you successfully stored the `DocumentDBSecret` secret.

Note the **Secret ARN**. You'll need it in a later step.

### Connect to the cluster

**Connect to your Amazon DocumentDB cluster using AWS CloudShell**

1. On the Amazon DocumentDB management console, under **Clusters**, locate the cluster you created. Choose your cluster by selecting the check box next to it.

1. Choose **Connect to cluster**. The CloudShell **Run command** screen appears.

1. In the **New environment name** field, enter a unique name, such as "test" and choose **Create and run**.

1. When prompted, enter your password. When the prompt becomes `rs0 [direct: primary] <env-name>>`, you are successfully connected to your Amazon DocumentDB cluster.

### Activate change streams

For this tutorial, you'll track changes to the `products` collection of the `docdbdemo` database in your Amazon DocumentDB cluster. You do this by activating [change streams](https://docs.aws.amazon.com/documentdb/latest/developerguide/change_streams.html).

**To create a new database within your cluster**

1. Run the following command to create a new database called `docdbdemo`:

   ```bash
   use docdbdemo
   ```

1. In the terminal window, use the following command to insert a record into `docdbdemo`:

   ```
   db.products.insertOne({"hello":"world"})
   ```

   You should see an output like this:

   ```
   {
     acknowledged: true,
     insertedId: ObjectId('67f85066ca526410fd531d59')
   }
   ```

1. Next, activate change streams on the `products` collection of the `docdbdemo` database using the following command:

   ```
   db.adminCommand({modifyChangeStreams: 1,
       database: "docdbdemo",
       collection: "products", 
       enable: true});
   ```

    You should see output that looks like this:

   ```
   { "ok" : 1, "operationTime" : Timestamp(1680126165, 1) }
   ```

### Create interface VPC endpoints

Next, create [interface VPC endpoints](https://docs.aws.amazon.com/vpc/latest/privatelink/create-interface-endpoint.html#create-interface-endpoint-aws) to ensure that Lambda, AWS STS and Secrets Manager (used later to store our cluster access credentials) can connect to your default VPC.

**To create interface VPC endpoints**

1. Open the [VPC console](https://console.aws.amazon.com/vpc/home#). In the left menu, under **Virtual private cloud**, choose **Endpoints**.

1. Choose **Create endpoint**. Create an endpoint with the following configuration:
   - For **Name tag**, enter `lambda-default-vpc`.
   - For **Service category**, choose AWS services.
   - For **Services**, enter `lambda` in the search box. Choose the service with format `com.amazonaws.<region>.lambda`.
   - For **VPC**, choose the VPC that your Amazon DocumentDB cluster is in. This is typically the [default VPC](https://docs.aws.amazon.com/vpc/latest/userguide/default-vpc.html).
   - For **Subnets**, check the boxes next to each availability zone. Choose the correct subnet ID for each availability zone.
   - For **IP address type**, select IPv4.
   - For **Security groups**, choose the security group that your Amazon DocumentDB cluster uses. This is typically the `default` security group.
   - Keep all other default settings.
   - Choose **Create endpoint**.

1. Again, choose **Create endpoint**. Create an endpoint with the following configuration:
   - For **Name tag**, enter `secretsmanager-default-vpc`.
   - For **Service category**, choose AWS services.
   - For **Services**, enter `secretsmanager` in the search box. Choose the service with format `com.amazonaws.<region>.secretsmanager`.
   - For **VPC**, choose the VPC that your Amazon DocumentDB cluster is in. This is typically the [default VPC](https://docs.aws.amazon.com/vpc/latest/userguide/default-vpc.html).
   - For **Subnets**, check the boxes next to each availability zone. Choose the correct subnet ID for each availability zone.
   - For **IP address type**, select IPv4.
   - For **Security groups**, choose the security group that your Amazon DocumentDB cluster uses. This is typically the `default` security group.
   - Keep all other default settings.
   - Choose **Create endpoint**.

Adapted (not in the official docs): the following step adds an AWS STS interface endpoint, because the event source mapping must reach STS (see Configure network security in the Amazon DocumentDB event source guide); the source tutorial creates only the Lambda and Secrets Manager endpoints.

1. Again, choose **Create endpoint**. Create an endpoint with the following configuration:
   - For **Name tag**, enter `sts-default-vpc`.
   - For **Service category**, choose AWS services.
   - For **Services**, enter `sts` in the search box. Choose the service with format `com.amazonaws.<region>.sts`.
   - For **VPC**, choose the VPC that your Amazon DocumentDB cluster is in. This is typically the [default VPC](https://docs.aws.amazon.com/vpc/latest/userguide/default-vpc.html).
   - For **Subnets**, check the boxes next to each availability zone. Choose the correct subnet ID for each availability zone.
   - For **IP address type**, select IPv4.
   - For **Security groups**, choose the security group that your Amazon DocumentDB cluster uses. This is typically the `default` security group.
   - Keep all other default settings.
   - Choose **Create endpoint**.

 This completes the cluster setup portion of this tutorial.

### Create the execution role

 In the next set of steps, you'll create your Lambda Event Function. First, you need to create the execution role that gives your function permission to access your cluster. You do this by creating an IAM policy first, then attaching this policy to an IAM role.

**To create IAM policy**

1. Open the [Policies page](https://console.aws.amazon.com/iam/home#/policies) in the IAM console and choose **Create policy**.

1. Choose the **JSON** tab. In the following policy, replace the Secrets Manager resource ARN in the final line of the statement with your secret ARN from earlier, and copy the policy into the editor.

   *JSON*

   ```json
   {
       "Version":"2012-10-17",
       "Statement": [
           {
               "Sid": "LambdaESMNetworkingAccess",
               "Effect": "Allow",
               "Action": [
                   "ec2:CreateNetworkInterface",
                   "ec2:DescribeNetworkInterfaces",
                   "ec2:DescribeVpcs",
                   "ec2:DeleteNetworkInterface",
                   "ec2:DescribeSubnets",
                   "ec2:DescribeSecurityGroups",
                   "kms:Decrypt"
               ],
               "Resource": "*"
           },
           {
               "Sid": "LambdaDocDBESMAccess",
               "Effect": "Allow",
               "Action": [
                   "rds:DescribeDBClusters",
                   "rds:DescribeDBClusterParameters",
                   "rds:DescribeDBSubnetGroups"
               ],
               "Resource": "*"
           },
           {
               "Sid": "LambdaDocDBESMGetSecretValueAccess",
               "Effect": "Allow",
               "Action": [
                   "secretsmanager:GetSecretValue"
               ],
               "Resource": "{{arn:aws:secretsmanager:us-east-1:123456789012:secret:DocumentDBSecret}}"
           }
       ]
   }
   ```

1. Choose **Next: Tags**, then choose **Next: Review**.

1. For **Name**, enter `AWSDocumentDBLambdaPolicy`.

1. Choose **Create policy**.

**To create the IAM role**

1. Open the [Roles page](https://console.aws.amazon.com/iam/home#/roles) in the IAM console and choose **Create role**.

1. For **Select trusted entity**, choose the following options:
   - **Trusted entity type**: AWS service
   - **Service or use case**: Lambda
   - Choose **Next**.

1. For **Add permissions**, choose the `AWSDocumentDBLambdaPolicy` policy you just created, as well as the `AWSLambdaBasicExecutionRole` to give your function permissions to write to Amazon CloudWatch Logs.

1. Choose **Next**.

1. For **Role name**, enter `AWSDocumentDBLambdaExecutionRole`.

1. Choose **Create role**.

### Create the Lambda Event Function

This tutorial uses the Python 3.14 runtime, but we've also provided example code files for other runtimes. You can select the tab in the following box to see the code for the runtime you're interested in.

The code receives an Amazon DocumentDB event input and processes the message that it contains.

**To create the Lambda Event Function**

1. Open the [Event Functions page](https://console.aws.amazon.com/lambda/home#/functions) of the Lambda console.

1. Choose **Create Event Function**.

1. Choose **Author from scratch**

1. Under **Basic information**, do the following:

   1. For **Function name**, enter `ProcessDocumentDBRecords`

   1. For **Runtime**, choose **Python 3.14**.

   1. For **Architecture**, choose **x86\_64**.

1. In the **Change default execution role** tab, do the following:

   1. Expand the tab, then choose **Use an existing role**.

   1. Select the `AWSDocumentDBLambdaExecutionRole` you created earlier.

1. Choose **Create Event Function**.

**To deploy the Event Function code**

1. Choose the **Python** tab in the following box and copy the code.

   *JavaScript*

**SDK for JavaScript (v3)**
 There's more on GitHub. Find the complete example and learn how to set up and run in the [Serverless examples](https://github.com/aws-samples/serverless-snippets/tree/main/integration-docdb-to-lambda) repository.
Consuming a Amazon DocumentDB event with Lambda using JavaScript.

   ```javascript
   console.log('Loading function');
   exports.handler = async (event, context) => {
       event.events.forEach(record => {
           logDocumentDBEvent(record);
       });
       return 'OK';
   };
   
   const logDocumentDBEvent = (record) => {
       console.log('Operation type: ' + record.event.operationType);
       console.log('db: ' + record.event.ns.db);
       console.log('collection: ' + record.event.ns.coll);
       console.log('Full document:', JSON.stringify(record.event.fullDocument, null, 2));
   };
   ```
Consuming a Amazon DocumentDB event with Lambda using TypeScript

   ```javascript
   import { DocumentDBEventRecord, DocumentDBEventSubscriptionContext } from 'aws-lambda';
   
   console.log('Loading function');
   
   export const handler = async (
     event: DocumentDBEventSubscriptionContext,
     context: any
   ): Promise<string> => {
     event.events.forEach((record: DocumentDBEventRecord) => {
       logDocumentDBEvent(record);
     });
     return 'OK';
   };
   
   const logDocumentDBEvent = (record: DocumentDBEventRecord): void => {
     console.log('Operation type: ' + record.event.operationType);
     console.log('db: ' + record.event.ns.db);
     console.log('collection: ' + record.event.ns.coll);
     console.log('Full document:', JSON.stringify(record.event.fullDocument, null, 2));
   };
   ```

   *Python*

**SDK for Python (Boto3)**
 There's more on GitHub. Find the complete example and learn how to set up and run in the [Serverless examples](https://github.com/aws-samples/serverless-snippets/tree/main/integration-docdb-to-lambda) repository.
Consuming a Amazon DocumentDB event with Lambda using Python.

   ```python
   import json
   
   def lambda_handler(event, context):
       for record in event.get('events', []):
           log_document_db_event(record)
       return 'OK'
   
   def log_document_db_event(record):
       event_data = record.get('event', {})
       operation_type = event_data.get('operationType', 'Unknown')
       db = event_data.get('ns', {}).get('db', 'Unknown')
       collection = event_data.get('ns', {}).get('coll', 'Unknown')
       full_document = event_data.get('fullDocument', {})
   
       print(f"Operation type: {operation_type}")
       print(f"db: {db}")
       print(f"collection: {collection}")
       print("Full document:", json.dumps(full_document, indent=2))
   ```

   *Rust*

**SDK for Rust**
 There's more on GitHub. Find the complete example and learn how to set up and run in the [Serverless examples](https://github.com/aws-samples/serverless-snippets/tree/main/integration-docdb-to-lambda) repository.
Consuming a Amazon DocumentDB event with Lambda using Rust.

   ```rust
   use lambda_runtime::{service_fn, tracing, Error, LambdaEvent};
   use aws_lambda_events::{
       event::documentdb::{DocumentDbEvent, DocumentDbInnerEvent},
      };
   
   
   // Built with the following dependencies:
   //lambda_runtime = "0.11.1"
   //serde_json = "1.0"
   //tokio = { version = "1", features = ["macros"] }
   //tracing = { version = "0.1", features = ["log"] }
   //tracing-subscriber = { version = "0.3", default-features = false, features = ["fmt"] }
   //aws_lambda_events = "0.15.0"
   
   async fn function_handler(event: LambdaEvent<DocumentDbEvent>) ->Result<(), Error> {
       
       tracing::info!("Event Source ARN: {:?}", event.payload.event_source_arn);
       tracing::info!("Event Source: {:?}", event.payload.event_source);
     
       let records = &event.payload.events;
      
       if records.is_empty() {
           tracing::info!("No records found. Exiting.");
           return Ok(());
       }
   
       for record in records{
           log_document_db_event(record);
       }
   
       tracing::info!("Document db records processed");
   
       // Prepare the response
       Ok(())
   
   }
   
   fn log_document_db_event(record: &DocumentDbInnerEvent)-> Result<(), Error>{
       tracing::info!("Change Event: {:?}", record.event);
       
       Ok(())
   
   }
   
   #[tokio::main]
   async fn main() -> Result<(), Error> {
       tracing_subscriber::fmt()
       .with_max_level(tracing::Level::INFO)
       .with_target(false)
       .without_time()
       .init();
   
       let func = service_fn(function_handler);
       lambda_runtime::run(func).await?;
       Ok(())
       
   }
   ```

1. In the **Code source** pane on the Lambda console, paste the code into the code editor, replacing the code that Lambda created.

1. In the **DEPLOY** section, choose **Deploy** to update your function's code:
![Deploy button in the Lambda console code editor](https://docs.aws.amazon.com/lambda/latest/dg/images/getting-started-tutorial/deploy-console.png)

### Create the Lambda event source mapping

 Create the event source mapping that associates your Amazon DocumentDB change stream with your Lambda Event Function. After you create this event source mapping, AWS Lambda immediately starts polling the stream.

**To create the event source mapping**

1. Open the [Event Functions page](https://console.aws.amazon.com/lambda/home#/functions) in the Lambda console.

1. Choose the `ProcessDocumentDBRecords` function you created earlier.

1. Choose the **Configuration**tab, then choose **Triggers** in the left menu.

1. Choose **Add trigger**.

1. Under **Trigger configuration**, for the source, select **Amazon DocumentDB**.

1. Create the event source mapping with the following configuration:
   - **Amazon DocumentDB cluster**: Choose the cluster you created earlier.
   - **Database name**: docdbdemo
   - **Collection name**: products
   - **Batch size**: 1
   - **Starting position**: Latest
   - **Authentication**: BASIC\_AUTH
   - **Secrets Manager key**: Choose the `DocumentDBSecret` secret that you created earlier.
   - **Batch window**: 1
   - **Full document configuration**: UpdateLookup

1. Choose **Add**. Creating your event source mapping can take a few minutes.

### Test your Event Function

Wait for the event source mapping to reach the **Enabled** state. This can take several minutes. Then, test the end-to-end setup by inserting, updating, and deleting database records. Before you begin:

1. [Reconnect to your Amazon DocumentDB cluster](https://docs.aws.amazon.com/lambda/latest/dg/with-documentdb-tutorial.html#docdb-connect-to-cluster) in your CloudShell environment.

1. Run the following command to ensure that you're using the `docdbdemo` database:

   ```bash
   use docdbdemo
   ```

#### Insert a record

Insert a record into the `products` collection of the `docdbdemo` database:

```
db.products.insertOne({"name":"Pencil", "price": 1.00})
```

Verify that your function successfully processed this event by [checking CloudWatch Logs](https://docs.aws.amazon.com/lambda/latest/dg/monitoring-cloudwatchlogs-view.html#monitoring-cloudwatchlogs-console). You should see a log entry like this:

![CloudWatch log stream for database record insertion.](https://docs.aws.amazon.com/lambda/latest/dg/images/documentdb-insert-log.png)

#### Update a record

Update the record you just inserted with the following command:

```
db.products.updateOne(
    { "name": "Pencil" },
    { $set: { "price": 0.50 }}
)
```

Verify that your function successfully processed this event by [checking CloudWatch Logs](https://docs.aws.amazon.com/lambda/latest/dg/monitoring-cloudwatchlogs-view.html#monitoring-cloudwatchlogs-console). You should see a log entry like this:

![CloudWatch log stream for database record update.](https://docs.aws.amazon.com/lambda/latest/dg/images/documentdb-update-log.png)

#### Delete a record

Delete the record that you just updated with the following command:

```
db.products.deleteOne( { "name": "Pencil" } )
```

Verify that your function successfully processed this event by [checking CloudWatch Logs](https://docs.aws.amazon.com/lambda/latest/dg/monitoring-cloudwatchlogs-view.html#monitoring-cloudwatchlogs-console). You should see a log entry like this:

![CloudWatch log stream for database record deletion.](https://docs.aws.amazon.com/lambda/latest/dg/images/documentdb-delete-log.png)

### Troubleshooting

If you don't see any database events in your function's CloudWatch logs, check the following:
- Make sure that the Lambda event source mapping (also known as a trigger) is in the **Enabled** state. Event source mappings can take several minutes to create.
- If the event source mapping is **Enabled** but you still don't see database events in CloudWatch:
  - Make sure that the **Database name** in the event source mapping is set to `docdbdemo`.
![Lambda event source mapping details.](https://docs.aws.amazon.com/lambda/latest/dg/images/documentdb-trigger.png)
  - Check the event source mapping **Last processing result** field for the following message "PROBLEM: Connection error. Your VPC must be able to connect to Lambda and STS, as well as Secrets Manager if authentication is required." If you see this error, make sure that you [created the Lambda and Secrets Manager VPC interface endpoints](https://docs.aws.amazon.com/lambda/latest/dg/with-documentdb-tutorial.html#docdb-create-interface-vpc-endpoints), and that the endpoints use the same VPC and subnets that your Amazon DocumentDB cluster uses.
![Lambda event source mapping details.](https://docs.aws.amazon.com/lambda/latest/dg/images/documentdb-lastprocessingresult.png)

### Clean up your resources

 You can now delete the resources that you created for this tutorial, unless you want to retain them. By deleting AWS resources that you're no longer using, you prevent unnecessary charges to your AWS account.

**To delete the Lambda Event Function**

1. Open the [Event Functions page](https://console.aws.amazon.com/lambda/home#/functions) of the Lambda console.

1. Select the Event Function that you created.

1. Choose **Actions**, **Delete**.

1. Type **confirm** in the text input field and choose **Delete**.

**To delete the execution role**

1. Open the [Roles page](https://console.aws.amazon.com/iam/home#/roles) of the IAM console.

1. Select the execution role that you created.

1. Choose **Delete**.

1. Enter the name of the role in the text input field and choose **Delete**.

**To delete the VPC endpoints**

1. Open the [VPC console](https://console.aws.amazon.com/vpc/home#). In the left menu, under **Virtual private cloud**, choose **Endpoints**.

1. Select the endpoints you created.

1. Choose **Actions**, **Delete VPC endpoints**.

1. Enter **delete** in the text input field.

1. Choose **Delete**.

**To delete the Amazon DocumentDB cluster**

1. Open the [Amazon DocumentDB console](https://console.aws.amazon.com/docdb/home#).

1. Choose the Amazon DocumentDB cluster you created for this tutorial, and disable deletion protection.

1. In the main **Clusters** page, choose your Amazon DocumentDB cluster again.

1. Choose **Actions**, **Delete**.

1. For **Create final cluster snapshot**, select **No**.

1. Enter **delete** in the text input field.

1. Choose **Delete**.

**To delete the secret in Secrets Manager**

1. Open the [Secrets Manager](https://console.aws.amazon.com/secretsmanager/home#) console.

1. Choose the secret you created for this tutorial.

1. Choose **Actions**, **Delete secret**.

1. Choose **Schedule deletion**.

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/with-documentdb-tutorial.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/with-documentdb-tutorial.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Dropped languages: .NET, Go, Java, PHP, Ruby (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- The `{{...}}` values in the commands, code and text are placeholders as written in the source page (the replaceable values of the Markdown twin), not literal values; replace them before running the commands or building the code.
- Caution: this tutorial creates resources that incur charges and changes an existing AWS environment: an Amazon DocumentDB cluster in the default VPC with the default security group, a secret in Secrets Manager that stores the cluster password, interface Amazon VPC endpoints, an IAM policy and role, and a Lambda Event Function with an event source mapping. Run it in a test account or environment. Before you reuse any of it in production, narrow the security group rules, the `"Resource": "*"` statements of the execution role policy and the VPC endpoint policies, and review deletion protection.
- Corrected from the official docs: the **Secrets Manager key** of the event source mapping is the `DocumentDBSecret` secret created earlier in this tutorial (the source named a `rds!cluster-...` secret, which this tutorial does not create and the execution role does not allow).
- Intentionally broad: the execution role policy of the tutorial allows the Amazon EC2, AWS KMS and Amazon RDS actions with `"Resource": "*"` as in the source; narrow the resources for real use.
- The **Clean up your resources** section of the source deletes the resources that the tutorial created (the Lambda Event Function, the Amazon DocumentDB cluster, the Secrets Manager secret, the VPC endpoints and the IAM role and policy); check the resource names before you delete anything.
- Mechanical change (MD051): the in-page fragment links (`#docdb-connect-to-cluster`, `#docdb-create-interface-vpc-endpoints`) were made absolute URLs of this page (https://docs.aws.amazon.com/lambda/latest/dg/with-documentdb-tutorial.html#<fragment>); the wording is unchanged.
- Adapted (not in the official docs): an AWS STS interface VPC endpoint (`com.amazonaws.<region>.sts`) step was added to the network setup, because with-documentdb requires the event source mapping to reach STS and the troubleshooting text of this page lists STS as required. A NAT gateway is an alternative route. Delete the endpoint with the others during cleanup.

## Related

- [integrating-other-services](./README.md)
- [with-documentdb](./with-documentdb.md)
- [lambda-services](./lambda-services.md)
