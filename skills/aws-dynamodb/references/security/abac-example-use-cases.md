---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/abac-example-use-cases.html
---

# Examples for using ABAC with DynamoDB tables and indexes

## Signature / Usage

The following examples depict some use cases to implement attribute-based conditions using tags.

### Example 1: Allow an action using aws:ResourceTag

Using the `aws:ResourceTag/tag-key` condition key, you can compare the tag key-value pair that's specified in an IAM policy with the key-value pair that's attached in a DynamoDB table. For example, you can allow a specific action, such as [PutItem](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_PutItem.html), if the tag conditions match in an IAM policy and a table. To do this, perform the following steps:

#### Using the AWS CLI

1. Create a table. The following example uses the [create-table](https://docs.aws.amazon.com/cli/latest/reference/dynamodb/create-table.html) AWS CLI command to create a table named `myMusicTable`.

   ```
   aws dynamodb create-table \
     --table-name myMusicTable \
     --attribute-definitions AttributeName=id,AttributeType=S \
     --key-schema AttributeName=id,KeyType=HASH \
     --provisioned-throughput ReadCapacityUnits=5,WriteCapacityUnits=5 \
     --region {{us-east-1}}
   ```

1. Add a tag to this table. The following [tag-resource](https://docs.aws.amazon.com/cli/latest/reference/dynamodb/tag-resource.html) AWS CLI command example adds the tag key-value pair `Title: ProductManager` to the `myMusicTable`.

   ```
   aws dynamodb tag-resource --region {{us-east-1}} --resource-arn arn:aws:dynamodb:{{us-east-1}}:{{123456789012}}:table/myMusicTable --tags Key=Title,Value=ProductManager
   ```

1. Create an [inline policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_managed-vs-inline.html#inline-policies) and add it to a role which has the [AmazonDynamoDBReadOnlyAccess](https://docs.aws.amazon.com/aws-managed-policy/latest/reference/AmazonDynamoDBReadOnlyAccess.html) AWS managed policy attached to it, as shown in the following example.

   *JSON*

   ```json
   {
     "Version":"2012-10-17",
     "Statement": [
       {
         "Effect": "Allow",
         "Action": "dynamodb:PutItem",
         "Resource": "arn:aws:dynamodb:*:*:table/*",
         "Condition": {
           "StringEquals": {
             "aws:ResourceTag/Title": "ProductManager"
           }
         }
       }
     ]
   }
   ```

   This policy allows the `PutItem` action on the table when the tag key and value attached to the table matches with the tags specified in the policy.

1. Assume the role with the policies described in Step 3.

1. Use the [put-item](https://docs.aws.amazon.com/cli/latest/reference/dynamodb/put-item.html) AWS CLI command to put an item to the `myMusicTable`.

   ```
   aws dynamodb put-item \
       --table-name myMusicTable --region us-east-1 \
       --item '{
           "id": {"S": "2023"},
           "title": {"S": "Happy Day"},
           "info": {"M": {
               "rating": {"N": "9"},
               "Artists": {"L": [{"S": "Acme Band"}, {"S": "No One You Know"}]},
               "release_date": {"S": "2023-07-21"}
           }}
       }'
   ```

1. Scan the table to verify if the item was added to the table.

   ```
   aws dynamodb scan --table-name myMusicTable  --region {{us-east-1}}
   ```

#### Using the AWS SDK for Python (Boto3)

1. Create a table. The following example uses the [CreateTable](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_CreateTable.html) API to create a table named `myMusicTable`.

   ```python
   create_table_response = ddb_client.create_table(
       AttributeDefinitions=[
           {
               'AttributeName': 'id',
               'AttributeType': 'S'
           },
       ],
       TableName='myMusicTable',
       KeySchema=[
           {
               'AttributeName': 'id',
               'KeyType': 'HASH'
           },
       ],
           ProvisionedThroughput={
           'ReadCapacityUnits': 5,
           'WriteCapacityUnits': 5
       },
   )

   table_arn = create_table_response['TableDescription']['TableArn']
   ```

1. Add a tag to this table. The [TagResource](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_TagResource.html) API in the following example adds the tag key-value pair `Title: ProductManager` to the `myMusicTable`.

   ```python
   tag_resouce_response = ddb_client.tag_resource(
       ResourceArn=table_arn,
       Tags=[
           {
               'Key': 'Title',
               'Value': 'ProductManager'
           },
       ]
   )
   ```

1. Create an [inline policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_managed-vs-inline.html#inline-policies) and add it to a role which has the [AmazonDynamoDBReadOnlyAccess](https://docs.aws.amazon.com/aws-managed-policy/latest/reference/AmazonDynamoDBReadOnlyAccess.html) AWS managed policy attached to it, as shown in the following example.

   *JSON*

   ```json
   {
       "Version":"2012-10-17",
       "Statement": [
           {
           "Effect": "Allow",
           "Action": "dynamodb:PutItem",
           "Resource": "arn:aws:dynamodb:*:*:table/*",
           "Condition": {
               "StringEquals": {
               "aws:ResourceTag/Title": "ProductManager"
               }
           }
           }
       ]
       }
   ```

   This policy allows the `PutItem` action on the table when the tag key and value attached to the table matches with the tags specified in the policy.

1. Assume the role with the policies described in Step 3.

1. Use the [PutItem](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_PutItem.html) API to put an item to the `myMusicTable`.

   Adapted (not in the official docs): added the missing comma after `TableName`, used `ddb_client` (as in the earlier steps) instead of the undefined `client`, and wrote `Item` values as typed DynamoDB attribute values because the low-level client requires them.

   ```python
   put_item_response = ddb_client.put_item(
       TableName = 'myMusicTable',
       Item = {
           'id': {'S': '2023'},
           'title': {'S': 'Happy Day'},
           'info': {'M': {
               'rating': {'S': '9'},
               'artists': {'L': [{'S': 'Acme Band'}, {'S': 'No One You Know'}]},
               'release_date': {'S': '2023-07-21'}
           }}
       }
   )
   ```

1. Scan the table to verify if the item was added to the table.

   Adapted (not in the official docs): uses `ddb_client`, the client the earlier Boto3 steps on this page use, instead of the undefined `client`.

   ```python
   scan_response = ddb_client.scan(
       TableName='myMusicTable'
   )
   ```

**Without ABAC**
If ABAC isn't enabled for your AWS account, the tag conditions in the IAM policy and the DynamoDB table aren’t matched. Consequently, the `PutItem` action returns an `AccessDeniedException` because of the effect of the `AmazonDynamoDBReadOnlyAccess` policy.

```
An error occurred (AccessDeniedException) when calling the PutItem operation: User: arn:aws:sts::123456789012:assumed-role/DynamoDBReadOnlyAccess/Alice is not authorized to perform: dynamodb:PutItem on resource: arn:aws:dynamodb:us-east-1:123456789012:table/myMusicTable because no identity-based policy allows the dynamodb:PutItem action.
```

**With ABAC**
If ABAC is enabled for your AWS account, the `put-item` action completes successfully and adds a new item to your table. This is because the inline policy on the table allows the `PutItem` action if the tag conditions in the IAM policy and the table match.

### Example 2: Allow an action using aws:RequestTag

Using the [aws:RequestTag/tag-key](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html#condition-keys-requesttag) condition key, you can compare the tag key-value pair that's passed in your request with the tag pair that's specified in the IAM policy. For example, you can allow a specific action, such as `CreateTable`, using the `aws:RequestTag` if the tag conditions match. To do this, perform the following steps:

#### Using the AWS CLI

1. Create an [inline policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_managed-vs-inline.html#inline-policies) and add it to a role which has the [AmazonDynamoDBReadOnlyAccess](https://docs.aws.amazon.com/aws-managed-policy/latest/reference/AmazonDynamoDBReadOnlyAccess.html) AWS managed policy attached to it, as shown in the following example.

   *JSON*

   ```json
   {
       "Version":"2012-10-17",
       "Statement": [
           {
               "Effect": "Allow",
               "Action": [
                   "dynamodb:CreateTable",
                   "dynamodb:TagResource"
               ],
               "Resource": "arn:aws:dynamodb:*:*:table/*",
               "Condition": {
                   "StringEquals": {
                       "aws:RequestTag/Owner": "John"
                   }
               }
           }
       ]
   }
   ```

1. Create a table that contains the tag key-value pair of `"Owner": "John"`.

   ```
   aws dynamodb create-table \
   --attribute-definitions AttributeName=ID,AttributeType=S \
   --key-schema AttributeName=ID,KeyType=HASH  \
   --provisioned-throughput ReadCapacityUnits=1000,WriteCapacityUnits=500 \
   --region {{us-east-1}} \
   --tags Key=Owner,Value=John \
   --table-name myMusicTable
   ```

#### Using the AWS SDK for Python (Boto3)

1. Create an [inline policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_managed-vs-inline.html#inline-policies) and add it to a role which has the [AmazonDynamoDBReadOnlyAccess](https://docs.aws.amazon.com/aws-managed-policy/latest/reference/AmazonDynamoDBReadOnlyAccess.html) AWS managed policy attached to it, as shown in the following example.

   *JSON*

   ```json
   {
       "Version":"2012-10-17",
       "Statement": [
           {
               "Effect": "Allow",
               "Action": [
                   "dynamodb:CreateTable",
                   "dynamodb:TagResource"
               ],
               "Resource": "arn:aws:dynamodb:*:*:table/*",
               "Condition": {
                   "StringEquals": {
                       "aws:RequestTag/Owner": "John"
                   }
               }
           }
       ]
   }
   ```

1. Create a table that contains the tag key-value pair of `"Owner": "John"`.

   ```python
   ddb_client = boto3.client('dynamodb')

   create_table_response = ddb_client.create_table(
       AttributeDefinitions=[
           {
               'AttributeName': 'id',
               'AttributeType': 'S'
           },
       ],
       TableName='myMusicTable',
       KeySchema=[
           {
               'AttributeName': 'id',
               'KeyType': 'HASH'
           },
       ],
           ProvisionedThroughput={
           'ReadCapacityUnits': 1000,
           'WriteCapacityUnits': 500
       },
       Tags=[
           {
               'Key': 'Owner',
               'Value': 'John'
           },
       ],
   )
   ```

**Without ABAC**
If ABAC isn't enabled for your AWS account, the tag conditions in the inline policy and the DynamoDB table aren’t matched. Consequently, the `CreateTable` request fails and your table isn’t created.

```
An error occurred (AccessDeniedException) when calling the CreateTable operation: User: arn:aws:sts::123456789012:assumed-role/Admin/John is not authorized to perform: dynamodb:CreateTable on resource: arn:aws:dynamodb:us-east-1:123456789012:table/myMusicTable because no identity-based policy allows the dynamodb:CreateTable action.
```

**With ABAC**
If ABAC is enabled for your AWS account, your table creation request completes successfully. Because the tag key-value pair of `"Owner": "John"` is present in the `CreateTable` request, the inline policy allows the user `John` to perform the `CreateTable` action.

## Notes

- Adapted from the official docs: the `put_item` / `scan` example in the PutItem step is corrected (missing comma after `TableName`, the undefined `client` renamed to `ddb_client`, and `Item` written as typed attribute values, which the low-level client's `put_item` requires; see https://docs.aws.amazon.com/boto3/latest/reference/services/dynamodb/client/put_item.html, retrieved 2026-12-08).
- Corrected from the official docs: the source says "if the tag conditions don't match"; the Example 2 policy on this page allows `CreateTable` with `StringEquals` on `aws:RequestTag/Owner`, and the "With ABAC" text of the same example states that the request succeeds because the tag key-value pair `"Owner": "John"` is present in the request, so the action is allowed when the tag conditions match.
- Corrected from the official docs: the source says "https://docs.aws.amazon.com/aws-managed-policy/latest/reference/ReadOnlyAccess.html"; the same sentence elsewhere on this page links `AmazonDynamoDBReadOnlyAccess` to https://docs.aws.amazon.com/aws-managed-policy/latest/reference/AmazonDynamoDBReadOnlyAccess.html (the `ReadOnlyAccess` page is a different managed policy).
- Omitted: the source's "Example 3: Deny an action using aws:TagKeys" (AWS CLI and Boto3 steps, policies and results). Its `Deny` statement applies only when the request carries tag keys (`"Null": {"aws:TagKeys": "false"}`), so a `CreateTable` request with no tags is not denied, which does not match the example's stated purpose of denying `CreateTable` when a specific tag key is not present; fixing it would need a policy statement that is not in the source.
- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/abac-example-use-cases.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/abac-example-use-cases.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Dropped languages: Java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).

## Related

- [Get started with ABAC for DynamoDB tables and indexes](./abac-implementation-ddb-tables.md)
- [Troubleshooting common ABAC errors for DynamoDB tables and indexes](./abac-troubleshooting.md)
- [security](./README.md)
