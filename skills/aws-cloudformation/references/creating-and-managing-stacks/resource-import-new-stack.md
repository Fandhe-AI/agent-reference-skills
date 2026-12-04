---
source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/resource-import-new-stack.html
---

# Creating a stack from existing resources

## Signature / Usage

This topic shows you how to create a stack from existing AWS resources by describing them in a template. To instead scan for existing resources and automatically generate a template that you can use to import existing resources into CloudFormation or replicate resources in a new account, see [Generate templates from existing resources with IaC generator](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/generate-IaC.html).

**Prerequisites**

Before you begin, you must have the following:
- A template that describes all of the resources that you want in the new stack. Save the template locally or in an Amazon S3 bucket.
- For each resource you want to import, include the following:
  - the properties and property values that define the resource's current configuration.
  - the unique identifier for the resource, such as the resource name. For more information, see [Resource identifiers](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/import-resources-manually.html#resource-import-identifiers-unique-ids).
  - the [DeletionPolicy attribute](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-attribute-deletionpolicy.html).

### Example template

In this walkthrough, we assume you're using the following example template, called `TemplateToImport.json`, that specifies two DynamoDB tables that were created outside of CloudFormation. `ServiceTable` and `GamesTable` are the targets of the import.

> [!NOTE]
> This template is meant as an example only. To use it for your own testing purposes, replace the sample resources with resources from your account.

```json
{
    "AWSTemplateFormatVersion": "2010-09-09",
    "Description": "Import test",
    "Resources": {
        "ServiceTable": {
            "Type": "AWS::DynamoDB::Table",
            "DeletionPolicy": "Retain",
            "Properties": {
                "TableName": "Service",
                "AttributeDefinitions": [
                    {
                        "AttributeName": "key",
                        "AttributeType": "S"
                    }
                ],
                "KeySchema": [
                    {
                        "AttributeName": "key",
                        "KeyType": "HASH"
                    }
                ],
                "ProvisionedThroughput": {
                    "ReadCapacityUnits": 5,
                    "WriteCapacityUnits": 1
                }
            }
        },
        "GamesTable": {
            "Type": "AWS::DynamoDB::Table",
            "DeletionPolicy": "Retain",
            "Properties": {
                "TableName": "Games",
                "AttributeDefinitions": [
                    {
                        "AttributeName": "key",
                        "AttributeType": "S"
                    }
                ],
                "KeySchema": [
                    {
                        "AttributeName": "key",
                        "KeyType": "HASH"
                    }
                ],
                "ProvisionedThroughput": {
                    "ReadCapacityUnits": 5,
                    "WriteCapacityUnits": 1
                }
            }
        }
    }
}
```

### Create a stack from existing resources using the AWS Management Console

1. Sign in to the AWS Management Console and open the CloudFormation console at [https://console.aws.amazon.com/cloudformation](https://console.aws.amazon.com/cloudformation/).

1. On the **Stacks** page, choose **Create stack**, and then choose **With existing resources (import resources)**.

1. Read the **Import overview** page for a list of things you're required to provide during this operation. Then, choose **Next**.

1. On the **Specify template** page, provide your template using one of the following methods, and then choose **Next**.
   - Choose **Amazon S3 URL**, and then specify the URL for your template in the text box.
   - Choose **Upload a template file**, and then browse for your template.

1. On the **Identify resources** page, identify each target resource. For more information, see [Resource identifiers](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/import-resources-manually.html#resource-import-identifiers-unique-ids).

   1. Under **Identifier property**, choose the type of resource identifier. For example, the `AWS::DynamoDB::Table` resource can be identified using the `TableName` property.

   1. Under **Identifier value**, type the actual property value. For example, the `TableName` for the `GamesTable` resource in the example template is `{{Games}}`.

   1. Choose **Next**.

1. On the **Specify stack details** page, modify any parameters, and then choose **Next**. This automatically creates a change set.

> [!IMPORTANT]
> The import operation fails if you modify existing parameters that initiate a create, update, or delete operation.

1. On the **Review {{stack-name}}** page, confirm that the correct resources are being imported, and then choose **Import resources**. This automatically executes the change set created in the last step.

   The **Events** pane of the **Stack details** page for your new stack displays.

1. (Optional) Run drift detection on the stack to make sure the template and actual configuration of the imported resources match. For more information about detecting drift, see [Detect drift on an entire CloudFormation stack](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/detect-drift-stack.html).

1. (Optional) If your imported resources don't match their expected template configurations, either correct the template configurations or update the resources directly. In this walkthrough, we correct the template configurations to match their actual configurations.

   1. [Revert the import operation](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/resource-import-revert.html#resource-import-revert-console) for the affected resources.

   1. Add the import targets to your template again, making sure that the template configurations match the actual configurations.

   1. Repeat steps 2 – 8 using the modified template to import the resources again.

### Create a stack from existing resources using the AWS CLI

1. To learn which properties identify each resource type in the template, run the **get-template-summary** command, specifying the S3 URL of the template. For example, the `AWS::DynamoDB::Table` resource can be identified using the `TableName` property. For the `GamesTable` resource in the example template, the value of `TableName` is `Games`. You'll need this information in the next step.

   ```
   aws cloudformation get-template-summary \
       --template-url {{https://amzn-s3-demo-bucket.s3.us-west-2.amazonaws.com/TemplateToImport.json}}
   ```

   For more information, see [Resource identifiers](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/import-resources-manually.html#resource-import-identifiers-unique-ids).

1. Compose a list of the actual resources from your template and their unique identifiers in the following JSON string format.

   ```text
   [{"ResourceType":"AWS::DynamoDB::Table","LogicalResourceId":"GamesTable","ResourceIdentifier":{"TableName":"Games"}},{"ResourceType":"AWS::DynamoDB::Table","LogicalResourceId":"ServiceTable","ResourceIdentifier":{"TableName":"Service"}}]
   ```

   Alternatively, you can specify the JSON-formatted parameters in a configuration file.

   For example, to import `ServiceTable` and `GamesTable`, you might create a {{ResourcesToImport.txt}} file that contains the following configuration.

   ```json
   [
      {
         "ResourceType":"AWS::DynamoDB::Table",
         "LogicalResourceId":"GamesTable",
         "ResourceIdentifier":{
            "TableName":"Games"
         }
      },
      {
         "ResourceType":"AWS::DynamoDB::Table",
         "LogicalResourceId":"ServiceTable",
         "ResourceIdentifier":{
            "TableName":"Service"
         }
      }
   ]
   ```

1. To create a change set, use the following **create-change-set** command and replace the placeholder text. For the `--change-set-type` option, specify a value of **IMPORT**. For the `--resources-to-import` option, replace the sample JSON string with the actual JSON string you just created.

   ```
   aws cloudformation create-change-set \
       --stack-name {{TargetStack}} --change-set-name {{ImportChangeSet}} \
       --change-set-type IMPORT \
       --template-url {{https://amzn-s3-demo-bucket.s3.us-west-2.amazonaws.com/TemplateToImport.json}} \
       --resources-to-import {{'[{"ResourceType":"AWS::DynamoDB::Table","LogicalResourceId":"GamesTable","ResourceIdentifier":{"TableName":"Games"}},{"ResourceType":"AWS::DynamoDB::Table","LogicalResourceId":"ServiceTable","ResourceIdentifier":{"TableName":"Service"}}]'}}
   ```

> [!NOTE]
> `--resources-to-import` doesn't support inline YAML. The requirements for escaping quotes in the JSON string vary depending on your terminal. For more information, see [Using quotation marks inside strings](https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-parameters-quoting-strings.html#cli-usage-parameters-quoting-strings-containing) in the *AWS Command Line Interface User Guide*.

   Alternatively, you can use a file URL as input for the `--resources-to-import` option, as shown in the following example.

   ```
   --resources-to-import {{file://ResourcesToImport.txt}}
   ```

1. Review the change set to make sure the correct resources will be imported.

   ```
   aws cloudformation describe-change-set \
       --change-set-name {{ImportChangeSet}} --stack-name {{TargetStack}}
   ```

1. To initiate the change set and import the resources, use the following **execute-change-set** command and replace the placeholder text. On successful completion of the operation `(IMPORT_COMPLETE)`, the resources are successfully imported.

   ```
   aws cloudformation execute-change-set \
       --change-set-name {{ImportChangeSet}} --stack-name {{TargetStack}}
   ```

1. (Optional) Run drift detection on the `IMPORT_COMPLETE` stack to make sure the template and actual configuration of the imported resources match. For more information on detecting drift, see [Detect drift on individual stack resources](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/detect-drift-resource.html).

   1. Run drift detection on the specified stack.

      ```
      aws cloudformation detect-stack-drift --stack-name {{TargetStack}}
      ```

      If successful, this command returns the following sample output.

      ```json
      { "Stack-Drift-Detection-Id" : "624af370-311a-11e8-b6b7-500cexample" }
      ```

   1. View the progress of a drift detection operation for the specified stack drift detection ID.

      ```
      aws cloudformation describe-stack-drift-detection-status \
          --stack-drift-detection-id {{624af370-311a-11e8-b6b7-500cexample}}
      ```

   1. View drift information for the resources that have been checked for drift in the specified stack.

      ```
      aws cloudformation describe-stack-resource-drifts --stack-name {{TargetStack}}
      ```

1. (Optional) If your imported resources don't match their expected template configurations, either correct the template configurations or update the resources directly. In this walkthrough, we correct the template configurations to match their actual configurations.

   1. [Revert the import operation](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/resource-import-revert.html#resource-import-revert-cli) for the affected resources.

   1. Add the import targets to your template again, making sure that the template configurations match the actual configurations.

   1. Repeat steps 3 – 6 using the modified template to import the resources again.

## Notes

- Source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/resource-import-new-stack.html (Markdown twin https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/resource-import-new-stack.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)

## Related

- [Creating and managing stacks](./README.md)
- [Import AWS resources into a CloudFormation stack manually](./import-resources-manually.md)
- [Importing existing resources into a stack](./resource-import-existing-stack.md)
