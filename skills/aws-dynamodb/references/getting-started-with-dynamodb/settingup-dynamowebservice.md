---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/SettingUp.DynamoWebService.html
---

# Setting up DynamoDB (web service)

## Signature / Usage

 To use the Amazon DynamoDB web service: 

1. [Sign up for an AWS account](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/SettingUp.DynamoWebService.html#sign-up-for-aws) 

1. [Configure your credentials](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/SettingUp.DynamoWebService.html#SettingUp.DynamoWebService.ConfigureCredentials) (used to access DynamoDB programmatically). 

   > [!NOTE]
   > If you plan to interact with DynamoDB only through the AWS Management Console, you don't need an AWS access key, and you can skip ahead to [Using the console](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/AccessingDynamoDB.html#ConsoleDynamoDB).

### Signing up for AWS

#### Sign up for an AWS account

To get started with AWS, you need an AWS account. There are two ways to sign up for AWS. If you want complete control over account configuration and where your content is stored, or if you have regulated workloads such as HIPAA or FedRAMP, use [Sign up for AWS (advanced)](https://docs.aws.amazon.com/accounts/latest/reference/getting-started.html). If you are a new user and want to use a login you already own to sign in to AWS and create an AWS environment with preconfigured defaults in select [AWS Regions](https://docs.aws.amazon.com/accounts/latest/reference/project-regions.html), use [Sign up for AWS](https://docs.aws.amazon.com/accounts/latest/reference/sign-in-new.html).

### Configuring your credentials

 Before you can access DynamoDB programmatically or through the AWS CLI, you must configure your credentials to enable authorization for your applications. 

 There are several ways to do this. For example, you can manually create the credentials file to store your access key ID and secret access key. You also can use the AWS CLI command `aws configure` to automatically create the file. Alternatively, you can use environment variables. For more information about configuring your credentials, see the programming-specific AWS SDK developer guide.

 To install and configure the AWS CLI, see [Using the AWS CLI](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/AccessingDynamoDB.html#Tools.CLI). 

### Integrating with other DynamoDB services

You can integrate DynamoDB with many other AWS services. For more information, see the following: 
- [Using DynamoDB with other AWS services](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/OtherServices.html)
- [CloudFormation for DynamoDB](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-dynamodb-table.html)
- [Using AWS Backup with DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/backuprestore_HowItWorksAWS.html)
- [AWS Identity and Access Management (IAM) and DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/identity-and-access-mgmt.html)
- [Using AWS Lambda with Amazon DynamoDB](https://docs.aws.amazon.com/lambda/latest/dg/with-ddb.html)

Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/AccessingDynamoDB.html

```
aws dynamodb create-table \
    --table-name Music \
    --attribute-definitions \
        AttributeName=Artist,AttributeType=S \
        AttributeName=SongTitle,AttributeType=S \
    --key-schema AttributeName=Artist,KeyType=HASH AttributeName=SongTitle,KeyType=RANGE \
    --billing-mode PAY_PER_REQUEST \
    --table-class STANDARD
```

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/SettingUp.DynamoWebService.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/SettingUp.DynamoWebService.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/AccessingDynamoDB.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed because this page configures credentials for the AWS CLI and the borrowed `create-table` command is the first AWS CLI example of the Accessing DynamoDB page, which this page links to for installing and configuring the AWS CLI.
- The AWS CLI in general is covered by the aws-cli skill and the AWS SDKs by aws-sdk-js, aws-sdk-python and aws-sdk-rust; this skill covers DynamoDB only.

## Related

- [getting-started-with-dynamodb](./README.md)
- [dynamodb-resources-first-time-users](./dynamodb-resources-first-time-users.md)
- [accessingdynamodb](./accessingdynamodb.md)
- [getting-started-step-1-1](./getting-started-step-1-1.md)
