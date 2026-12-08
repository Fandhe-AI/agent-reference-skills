---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/using-identity-based-policies.html
---

# Using identity-based policies with Amazon DynamoDB

## Signature / Usage

This topic covers using identity-based AWS Identity and Access Management (IAM) policies with Amazon DynamoDB and provides examples. The examples show how an account administrator can attach permissions policies to IAM identities (users, groups, and roles) and thereby grant permissions to perform operations on Amazon DynamoDB resources.

The sections in this topic cover the following:
- [IAM permissions required to use the Amazon DynamoDB console](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/using-identity-based-policies.html#console-permissions)
- [AWS managed (predefined) IAM policies for Amazon DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/using-identity-based-policies.html#access-policy-examples-aws-managed)
- [Customer managed policy examples](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/using-identity-based-policies.html#access-policy-examples-for-sdk-cli)

The following is an example of a permissions policy.

### JSON

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "DescribeQueryScanBooksTable",
            "Effect": "Allow",
            "Action": [
                "dynamodb:DescribeTable",
                "dynamodb:Query",
                "dynamodb:Scan"
            ],
            "Resource": "arn:aws:dynamodb:us-west-2:{{111122223333}}:table/Books"
        }
    ]
}
```

 The preceding policy has one statement that grants permissions for three DynamoDB actions (`dynamodb:DescribeTable`, `dynamodb:Query`, and `dynamodb:Scan`) on a table in the `us-west-2` AWS Region, which is owned by the AWS account specified by `{{account-id}}`. The *Amazon Resource Name (ARN)* in the `Resource` value specifies the table that the permissions apply to.

### IAM permissions required to use the Amazon DynamoDB console

To work with the DynamoDB console, a user must have a minimum set of permissions that allow the user to work with their AWS account's DynamoDB resources. In addition to these DynamoDB permissions, the console requires permissions:
- Amazon CloudWatch permissions to display metrics and graphs.
- AWS Data Pipeline permissions to export and import DynamoDB data.
- AWS Identity and Access Management permissions to access roles necessary for exports and imports.
- Amazon Simple Notification Service permissions to notify you whenever a CloudWatch alarm is triggered.
- AWS Lambda permissions to process DynamoDB Streams records.

If you create an IAM policy that is more restrictive than the minimum required permissions, the console won't function as intended for users with that IAM policy. To make sure that those users can still use the DynamoDB console, also attach the `AmazonDynamoDBReadOnlyAccess` AWS managed policy to the user, as described in [AWS managed (predefined) IAM policies for Amazon DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/using-identity-based-policies.html#access-policy-examples-aws-managed).

You don't need to allow minimum console permissions for users who are making calls only to the AWS CLI or the Amazon DynamoDB API.

> [!NOTE]
> If you refer to a VPC endpoint, you will also need to authorize the DescribeEndpoints API call for the requesting IAM principal(s) with the IAM action (dynamodb:DescribeEndpoints). For more information see [Required policy for endpoints](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/inter-network-traffic-privacy.html#inter-network-traffic-DescribeEndpoints).

### AWS managed (predefined) IAM policies for Amazon DynamoDB

AWS addresses some common use cases by providing standalone IAM policies that are created and administered by AWS. These AWS managed policies grant necessary permissions for common use cases so that you can avoid having to investigate which permissions are needed. For more information, see [AWS Managed Policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_managed-vs-inline.html#aws-managed-policies) in the *IAM User Guide*.

The following AWS managed policies, which you can attach to users in your account, are specific to DynamoDB and are grouped by use-case scenario:
- **AmazonDynamoDBReadOnlyAccess** – Grants read-only access to DynamoDB resources through the AWS Management Console.
- **AmazonDynamoDBFullAccess** – Grants full access to DynamoDB resources through the AWS Management Console.

You can review these AWS managed permissions policies by signing in to the IAM console and searching for specific policies there.

> [!IMPORTANT]
> The best practice is to create custom IAM policies that grant [least-privilege](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html#grant-least-privilege) to the users, roles, or groups that require them.

### Customer managed policy examples

In this section, you can find policy examples that grant permissions for various DynamoDB actions. These policies work when you use AWS SDKs or the AWS CLI. When you use the console, you need to grant additional permissions that are specific to the console. For more information, see [IAM permissions required to use the Amazon DynamoDB console](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/using-identity-based-policies.html#console-permissions).

> [!NOTE]
> All of the following policy examples use one of the AWS Regions and contain fictitious account IDs and table names.

Examples:
- [IAM policy to grant permissions to all DynamoDB actions on a table](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/grant-permissions-to-any-action-on-table.html)
- [IAM policy to grant read-only permissions on items in a DynamoDB table](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/read-only-permissions-on-table-items.html)
- [IAM policy to grant access to a specific DynamoDB table and its indexes](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/iam-policy-specific-table-indexes.html)
- [IAM policy to read, write, update, and delete access on a DynamoDB table](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/iam-policy-example-data-crud.html)
- [IAM policy to separate DynamoDB environments in the same AWS account](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/iam-policy-separate-environments.html)
- [IAM policy to prevent the purchase of DynamoDB reserved capacity](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/iam-prevent-purchase-reserved-capacity.html)
- [IAM policy to grant read access for a DynamoDB stream only (not for the table)](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/iam-policy-read-stream-only.html)
- [IAM policy to allow an AWS Lambda function to access DynamoDB stream records](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/iam-policy-example-lamda-process-dynamodb-streams.html)
- [IAM policy for read and write access to a DynamoDB Accelerator (DAX) cluster](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/iam-policy-example-read-write-dax-access.html)
- [IAM policy to grant access to search a vector index](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/iam-policy-example-search-vectors.html)

 The *IAM User Guide*, includes [three additional DynamoDB examples](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_examples.html):
- [Amazon DynamoDB: Allows Access to a Specific Table](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_dynamodb_specific-table.html)
- [Amazon DynamoDB: Allows Access to Specific Columns](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_dynamodb_columns.html)
- [Amazon DynamoDB: Allows Row-Level Access to DynamoDB Based on an Amazon Cognito ID](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_dynamodb_rows.html)

### DynamoDB API permissions: Actions, resources, and conditions reference

When you are setting up [Identity and Access Management for Amazon DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/security-iam.html) and writing a permissions policy that you can attach to an IAM identity (identity-based policies), you can use the list of [Actions, resources, and condition keys for Amazon DynamoDB](https://docs.aws.amazon.com/service-authorization/latest/reference/list_amazondynamodb.html) in the *IAM User Guide* as a reference. The page lists each DynamoDB API operation, the corresponding actions for which you can grant permissions to perform the action, and the AWS resource for which you can grant the permissions. You specify the actions in the policy's `Action` field, and you specify the resource value in the policy's `Resource` field.

You can use AWS-wide condition keys in your DynamoDB policies to express conditions. For a complete list of AWS-wide keys, see the [IAM JSON policy elements reference](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements.html#AvailableKeys) in the *IAM User Guide*.

In addition to the AWS-wide condition keys, DynamoDB has its own specific keys that you can use in conditions. For more information, see [Using IAM policy conditions for fine-grained access control](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/specifying-conditions.html).

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/using-identity-based-policies.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/using-identity-based-policies.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/api-permissions-reference.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/api-permissions-reference.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20): merged as "DynamoDB API permissions: Actions, resources, and conditions reference" (decision 2026-12-02).
- The account IDs in the examples (`111122223333`, `123456789012`) are the source's own placeholders.
- Mechanical change (MD039): spaces inside link text such as `[ text]` were removed; the wording is unchanged.
- Mechanical change (MD051): links to anchors of the source page that are not headings here are written with the absolute URL of the source page; the anchors are unchanged.
- Caution: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ddb-security-iam.awsmanpol.html (retrieved 2026-12-02) says that `AmazonDynamoDBFullAccess` "has been replaced by a scoped-down policy named `AmazonDynamoDBFullAccess_v2`" and "is deprecated and is no longer recommended" (April 28, 2025). See ./ddb-security-iam-awsmanpol.md.

## Related

- [Identity-based policy examples for Amazon DynamoDB](./security-iam-id-based-policy-examples.md)
- [Using IAM policy conditions for fine-grained access control](./specifying-conditions.md)
- [AWS managed policies for Amazon DynamoDB](./ddb-security-iam-awsmanpol.md)
- [security](./README.md)
