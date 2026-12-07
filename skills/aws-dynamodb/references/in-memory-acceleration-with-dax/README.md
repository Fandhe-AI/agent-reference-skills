# in-memory-acceleration-with-dax

| Name | Description | Path |
| --- | --- | --- |
| DAX: How it works | Explore how the DynamoDB in-memory cache service DAX can accelerate read access for your critical workloads, with information about Amazon VPC, node makeup, security groups, and networking. | [dax-concepts.md](./dax-concepts.md) |
| DAX cluster components | Explore the key components and operational aspects of the DAX, a fully managed, highly available, in-memory data store that provides fast read performance for applications using DynamoDB. | [dax-concepts-cluster.md](./dax-concepts-cluster.md) |
| Creating a DAX cluster |  | [dax-create-cluster.md](./dax-create-cluster.md) |
| DAX and IPv6 | DynamoDB DAX now supports IPv6 addressing, that allows you to create clusters that operate in IPv4-only, IPv6-only, or dual-stack networking modes. | [dax-create-cluster-dax-and-ipv6.md](./dax-create-cluster-dax-and-ipv6.md) |
| Creating a DAX cluster using the AWS CLI | Explore step-by-step instructions on how to create a DAX cluster using the AWS CLI, including setting up an IAM service role, creating a subnet group, and configuring security group inbound rules. | [dax-create-cluster-cli.md](./dax-create-cluster-cli.md) |
| Creating a DAX cluster using the AWS Management Console | Use the console to set up and use DAX (the DynamoDB in-memory caching layer) in your default Amazon VPC environment by creating a basic cluster. | [dax-create-cluster-console.md](./dax-create-cluster-console.md) |
| DAX and DynamoDB consistency models | Understand the consistency models of DAX and DynamoDB to make sure your application behaves as expected when using the DAX caching service. | [dax-consistency.md](./dax-consistency.md) |
| Step 1: Launch an Amazon EC2 instance | Launch an Amazon EC2 instance in your default Amazon VPC, and then install and run the DAX client software on that instance. | [dax-client-launch-ec2-instance.md](./dax-client-launch-ec2-instance.md) |
| Step 2: Create a user and policy | Learn how to create an administrative user and configure a policy that grants access to DAX clusters and DynamoDB for secure interaction with your DAX cluster. | [dax-client-create-user-policy.md](./dax-client-create-user-policy.md) |
| Step 3: Configure an Amazon EC2 instance | Configure an Amazon EC2 instance to use with DAX. | [dax-client-configure-ec2-instance.md](./dax-client-configure-ec2-instance.md) |
| Node.js and DAX |  | [dax-client-run-application-nodejs-3.md](./dax-client-run-application-nodejs-3.md) |
| Default client configuration for Node.js | Explore the default configuration settings for the DAX JavaScript client, including key parameters for region, endpoint, timeouts, retries, credentials, and cluster health monitoring. | [dax-client-config-js.md](./dax-client-config-js.md) |
| Migrating to DAX Node.js SDK V3 | This migration guide will help you transition your existing DAX Node.js applications. | [dax-client-run-application-nodejs-3-migrating.md](./dax-client-run-application-nodejs-3-migrating.md) |
| TryDax.js |  | [dax-client-tutorial-trydax.md](./dax-client-tutorial-trydax.md) |
| DAX SDK for Go |  | [dax-client-run-application-go-2.md](./dax-client-run-application-go-2.md) |
| Default client configuration for Go | Explore the default configuration settings for the DAX Go client, including key parameters for region, endpoint, timeouts, retries, credentials, and cluster health monitoring. | [dax-client-config-go.md](./dax-client-config-go.md) |
| Python and DAX |  | [dax-client-run-application-python.md](./dax-client-run-application-python.md) |
| 01-create-table.py | Test DAX functionality using the 01-create-table.py program in the Python sample application. | [dax-client-run-application-python-01-create-table.md](./dax-client-run-application-python-01-create-table.md) |
| 02-write-data.py | Test DAX functionality using the 02-write-data.py program in the Python sample application. | [dax-client-run-application-python-02-write-data.md](./dax-client-run-application-python-02-write-data.md) |
| 03-getitem-test.py | Test DAX functionality using the 03-getitem-test.py program in the Python sample application. | [dax-client-run-application-python-03-getitem-test.md](./dax-client-run-application-python-03-getitem-test.md) |
| 04-query-test.py | Test DAX functionality using the 04-query-test.py program in the Python sample application. | [dax-client-run-application-python-04-query-test.md](./dax-client-run-application-python-04-query-test.md) |
| 05-scan-test.py | Test DAX functionality using the 05-scan-test.py program in the Python sample application. | [dax-client-run-application-python-05-scan-test.md](./dax-client-run-application-python-05-scan-test.md) |
| 06-delete-table.py | Test DAX functionality using the 06-delete-table.py program in the Python sample application. | [dax-client-run-application-python-06-delete-table.md](./dax-client-run-application-python-06-delete-table.md) |
| Modifying an existing application to use DAX | Modify a Java application that uses DynamoDB so that it can access a DAX cluster. | [dax-client-modify-your-app.md](./dax-client-modify-your-app.md) |
| Managing DAX clusters | Discover the common management tasks necessary to operate and maintain a high-performance and scalable caching tier for Amazon DynamoDB with DynamoDB Accelerator (DAX) | [dax-cluster-management.md](./dax-cluster-management.md) |
| Monitoring tools for DynamoDB Accelerator | Learn how to monitor DAX using automated CloudWatch metrics, alarms, logs, and events. | [dax-monitoring-automated-manual.md](./dax-monitoring-automated-manual.md) |
| Viewing DAX metrics and dimensions | View DAX metrics and dimensions for CloudWatch. | [dax-metrics-dimensions-dax.md](./dax-metrics-dimensions-dax.md) |
