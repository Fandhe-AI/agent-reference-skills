---
source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/iac-generator-create-template-from-scanned-resources.html
---

# Create a CloudFormation template from resources scanned with IaC generator

## Signature / Usage

This topic explains how to create a template from resources that were scanned using the IaC generator feature.

### Create a template from scanned resources (console)

**To create a stack template from scanned resources**

1. Open the [IaC generator page](https://console.aws.amazon.com/cloudformation/home?#iac-generator) of the CloudFormation console.

1. On the navigation bar at the top of the screen, choose the AWS Region that contains the scanned resources.

1. From the **Templates** section, choose **Create template**.

1. Choose **Start from a new template**.

   1. For **Template name**, provide a name for your template.

   1. (Optional) Configure your **Deletion policy** and **Update replace policy**.

   1. Choose **Next** to add scanned resources to the template.

1. For **Add scanned resources**, browse the list of scanned resources and select the resources you want to add to your template. You can filter the resources by resource identifier, resource type, or tags. The filters are mutually inclusive.

1. When you've added all needed resources to your template, choose **Next** to exit the **Add scanned resources** page and proceed to the **Add related resources** page.

1. Review a recommended list of related resources. Related resources, such as Amazon EC2 instances and security groups, are interdependent and typically belong to the same workload. Select the related resources that you want to include in the generated template.

> [!NOTE]
> We suggest that you add all related resources to this template.

1. Review the template details, scanned resources, and related resources.

1. Choose **Create template** to exit the **Review and create** page and create the template.

### Create a template from scanned resources (AWS CLI)

**To create a stack template from scanned resources**

1. Use the [list-resource-scan-resources](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/list-resource-scan-resources.html) command to list the resources found during the scan, optionally specifying the `--resource-identifier` option to limit the output. For the `--resource-scan-id` option, replace the sample ARN with the actual ARN.

   ```
   aws cloudformation list-resource-scan-resources \
     --resource-scan-id {{arn:aws:cloudformation:us-east-1:123456789012:resourceScan/0a699f15-489c-43ca-a3ef-3e6ecfa5da60}} \
     --resource-identifier {{MyApp}}
   ```

   The following is an example response, where `ManagedByStack` indicates whether CloudFormation manages the resource already. Copy the output. You need it for the next step.

   Adapted (not in the official docs): the `AWS::EKS::Cluster` `ResourceIdentifier` is corrected from `"ClusterName": "MyAppClusterName"` to `"Name": "MyAppClusterName"`, because the primary identifier of `AWS::EKS::Cluster` is `Name`.

   ```json
   {
       "Resources": [
           {
               "ResourceType": "AWS::EKS::Cluster",
               "ResourceIdentifier": {
                   "Name": "MyAppClusterName"
               },
               "ManagedByStack": false
           },
           {
               "ResourceType": "AWS::AutoScaling::AutoScalingGroup",
               "ResourceIdentifier": {
                   "AutoScalingGroupName": "MyAppASGName"
               },
               "ManagedByStack": false
           }
       ]
   }
   ```

   For a description of the fields in the output, see [ScannedResource](https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_ScannedResource.html) in the *AWS CloudFormation API Reference*.

1. Use the `cat` command to store the resource types and identifiers in a JSON file named `resources.json` in your home directory. The following is example JSON based on the example output in the previous step.

   Adapted (not in the official docs): the `AWS::EKS::Cluster` `ResourceIdentifier` is corrected from `"ClusterName": "MyAppClusterName"` to `"Name": "MyAppClusterName"`, because the primary identifier of `AWS::EKS::Cluster` is `Name`.

   ```json
   $ cat > resources.json
   [
       {
           "ResourceType": "AWS::EKS::Cluster",
           "ResourceIdentifier": {
               "Name": "MyAppClusterName"
           }
       },
       {
           "ResourceType": "AWS::AutoScaling::AutoScalingGroup",
           "ResourceIdentifier": {
               "AutoScalingGroupName": "MyAppASGName"
           }
       }
   ]
   ```

1. Use the [list-resource-scan-related-resources](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/list-resource-scan-related-resources.html) command, along with the `resources.json` file you created, to list the resources related to your scanned resources.

   ```
   aws cloudformation list-resource-scan-related-resources \
     --resource-scan-id {{arn:aws:cloudformation:us-east-1:123456789012:resourceScan/0a699f15-489c-43ca-a3ef-3e6ecfa5da60}} \
     --resources {{file://resources.json}}
   ```

   The following is an example response, where `ManagedByStack` indicates whether CloudFormation manages the resource already. Add these resources to the JSON file you created in the previous step. You'll need it to create your template.

   Adapted (not in the official docs): the `AWS::IAM::Role` `ResourceIdentifier` is corrected from `"RoleId": "arn:aws::iam::...:role/MyAppIAMRole"` (invalid ARN, and `RoleId` is not the primary identifier) to `"RoleName": "MyAppIAMRole"`, the primary identifier of `AWS::IAM::Role`.

   Adapted (not in the official docs): the `AWS::EKS::Nodegroup` `ResourceIdentifier` additionally includes `"ClusterName": "MyAppClusterName"`, because the identifier of `AWS::EKS::Nodegroup` is `ClusterName` and `NodegroupName` together.

   ```json
   {
       "RelatedResources": [
           {
               "ResourceType": "AWS::EKS::Nodegroup",
               "ResourceIdentifier": {
                   "ClusterName": "MyAppClusterName",
                   "NodegroupName": "MyAppNodegroupName"
               },
               "ManagedByStack": false
           },
           {
               "ResourceType": "AWS::IAM::Role",
               "ResourceIdentifier": {
                   "RoleName": "MyAppIAMRole"
               },
               "ManagedByStack": false
           }
       ]
   }
   ```

   For a description of the fields in the output, see [ScannedResource](https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_ScannedResource.html) in the *AWS CloudFormation API Reference*.

> [!NOTE]
> The input list of resources can't exceed a length of 100. To list related resources for more than 100 resources, run the **list-resource-scan-related-resources** command in batches of 100 and consolidate the results.
> Be aware that the output may contain duplicated resources in the list.

1. Use the [create-generated-template](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/create-generated-template.html) command to create a new stack template, as follows, with these modifications:
   - Replace `{{us-east-1}}` with the AWS Region that contains the scanned resources.
   - Replace `{{MyTemplate}}` with the name of the template to create.

   ```
   aws cloudformation create-generated-template --region {{us-east-1}} \
    --generated-template-name {{MyTemplate}} \
     --resources {{file://resources.json}}
   ```

   The following is an example `resources.json` file.

   Adapted (not in the official docs): the `AWS::IAM::Role` `ResourceIdentifier` is corrected from `"RoleId": "arn:aws::iam::...:role/MyAppIAMRole"` (invalid ARN, and `RoleId` is not the primary identifier) to `"RoleName": "MyAppIAMRole"`, the primary identifier of `AWS::IAM::Role`.

   Adapted (not in the official docs): the `AWS::EKS::Nodegroup` `ResourceIdentifier` additionally includes `"ClusterName": "MyAppClusterName"`, because the identifier of `AWS::EKS::Nodegroup` is `ClusterName` and `NodegroupName` together.

   Adapted (not in the official docs): the `AWS::EKS::Cluster` `ResourceIdentifier` is corrected from `"ClusterName": "MyAppClusterName"` to `"Name": "MyAppClusterName"`, because the primary identifier of `AWS::EKS::Cluster` is `Name`.

   ```json
   [
       {
           "ResourceType": "AWS::EKS::Cluster",
           "LogicalResourceId":"MyCluster",
           "ResourceIdentifier": {
               "Name": "MyAppClusterName"
           }
       },
       {
           "ResourceType": "AWS::AutoScaling::AutoScalingGroup",
           "LogicalResourceId":"MyASG",
           "ResourceIdentifier": {
               "AutoScalingGroupName": "MyAppASGName"
           }
       },
       {
           "ResourceType": "AWS::EKS::Nodegroup",
           "LogicalResourceId":"MyNodegroup",
           "ResourceIdentifier": {
               "ClusterName": "MyAppClusterName",
               "NodegroupName": "MyAppNodegroupName"
           }
       },
       {
           "ResourceType": "AWS::IAM::Role",
           "LogicalResourceId":"MyRole",
           "ResourceIdentifier": {
               "RoleName": "MyAppIAMRole"
           }
       }
   ]
   ```

   If successful, this command returns the following.

   Adapted (not in the official docs): the response is corrected from `"Arn"` and `"Name"` to `"GeneratedTemplateId"`, the only member of `CreateGeneratedTemplateOutput`.

   ```json
   {
     "GeneratedTemplateId":
       "arn:aws:cloudformation:{{region}}:{{account-id}}:generatedtemplate/{{7fc8512c-d8cb-4e02-b266-d39c48344e48}}"
   }
   ```

## Notes

- Source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/iac-generator-create-template-from-scanned-resources.html (Markdown twin https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/iac-generator-create-template-from-scanned-resources.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Source inconsistency: the source's example output shows `"RoleId": "arn:aws::iam::{{account-id}}:role/MyAppIAMRole"` (a doubled colon after `aws`, and an ARN under `RoleId`); the primary identifier of `AWS::IAM::Role` in the CloudFormation resource type reference (https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-iam-role.html) is `RoleName`, so `ResourceIdentifier` takes `{"RoleName": "<role name>"}`. The two fences containing it are adapted to `"RoleName": "MyAppIAMRole"`.
- Source inconsistency: the source's `AWS::EKS::Nodegroup` `ResourceIdentifier` examples give only `NodegroupName`; the primary identifier of `AWS::EKS::Nodegroup` is `ClusterName` plus `NodegroupName` (https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-eks-nodegroup.html), so both fences add `"ClusterName": "MyAppClusterName"`.
- Source inconsistency: the source's `AWS::EKS::Cluster` `ResourceIdentifier` examples use `ClusterName`; the primary identifier of `AWS::EKS::Cluster` is `Name` (https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-eks-cluster.html), so the three fences use `"Name": "MyAppClusterName"`. The `ClusterName` in `AWS::EKS::Nodegroup` identifiers is unchanged.
- Source inconsistency: the source's `create-generated-template` response example shows `"Arn"` and `"Name"`; the response of `CreateGeneratedTemplate` has only `GeneratedTemplateId`. The AWS CloudFormation API Reference (https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_CreateGeneratedTemplate.html, retrieved 2026-12-03) states "The following element is returned by the service." followed by `GeneratedTemplateId` ("The ID of the generated template."), and the example in the Smithy model (`smithy.api#examples` of `CreateGeneratedTemplate`, api-models-aws `5f67801665323ce243c208079783ed895324e99a`) returns `GeneratedTemplateId` with the generated template ARN. The response fence is adapted to `"GeneratedTemplateId"` with the source's ARN value.

## Related

- [iac-generator](./README.md)
- [Start a resource scan with CloudFormation IaC generator](./iac-generator-start-resource-scan.md)
- [Create a CloudFormation stack from scanned resources](./iac-generator-create-stack-from-scanned-resources.md)
