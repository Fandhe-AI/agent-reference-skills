---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_create_role-template.html
---

# Overview of role templates

## Signature / Usage

A role template is a role blueprint used to create new roles. The template sets the role's trust policy and permissions so you get a ready-to-use role for a service without writing the policies yourself.

Role manager uses AWS-managed role templates, but you can also use role templates without role manager. This page explains how role templates work and lists the template for each service.

### How role templates work

A role template contains a trust policy and permissions, and has an Amazon Resource Name (ARN). The trust policy defines which principals can assume the role. The permissions define what the role can do. Template versions are immutable. When AWS updates a template, it publishes a new version rather than changing an existing one.

Role templates may accept additional parameters to customize and scope the role's properties and permissions. For example, a template might take a `RoleName` for the role it creates, or a resource identifier such as a `bucketName`. When role manager creates a role in the console, it applies the parameters to the permissions and trust policy for the role. When you create a role from a template directly with the IAM API, you supply these parameters.

To create a role from a template, use the `iam:AcquireRole` API with the template's ARN and pass the parameters that the template requires.

A role template's definitions can change between versions. To see the current trust policy and permissions for a template, retrieve it with `iam:GetRoleTemplateVersion` using the template ARN. AWS recommends inspecting the template before relying on it, especially for a template that grants broad access.

### How role manager uses templates

When creating a resource in a supported service console, role manager provides a role from the template that matches the service and use case. Role manager chooses the template and supplies the parameters for you. The result is the same role that you would get calling `iam:AcquireRole`. To enable role manager, see [Manage access to role manager](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_create_role-manager_enable-use.html).

### Role template directory

The following table lists the role template for each service that role manager supports, with the template ARN and the parameters it takes. Use the ARN to create a role from the template, or to review what role manager grants for that service. Services are listed alphabetically.

| Service | Role template | Template ARN | Parameters | 
| --- | --- | --- | --- | 
| AWS Backup | AWSBackupDefaultServiceRoleTemplate | arn:aws:iam::aws:role-template/backup.amazonaws.com/AWSBackupDefaultServiceRoleTemplate:1 | accountId, RoleName | 
| Amazon Bedrock | AmazonBedrockCloudwatchIntegrationRoleTemplate | arn:aws:iam::aws:role-template/bedrock.amazonaws.com/AmazonBedrockCloudwatchIntegrationRoleTemplate:1 | RoleName, accountId, logGroup, region | 
| Amazon Bedrock | AmazonBedrockImportModelRoleTemplate | arn:aws:iam::aws:role-template/bedrock.amazonaws.com/AmazonBedrockImportModelRoleTemplate:2 | CREATE\_NETWORK\_INTERFACE\_ENABLED, RoleName, accountId, bucket\_name\_and\_prefix, region, resourceAccountId, security\_group\_ids, subnet\_ids | 
| Amazon Bedrock | AmazonBedrockModelEvaluationRoleTemplate | arn:aws:iam::aws:role-template/bedrock.amazonaws.com/AmazonBedrockModelEvaluationRoleTemplate:1 | RoleName, accountId, region | 
| AWS CloudFormation | PowerUserRoleTemplate | arn:aws:iam::aws:role-template/iam.amazonaws.com/PowerUserRoleTemplate:1 | AWSServiceName, RoleName | 
| Amazon Cognito | AmazonCognitoIdentityPoolRoleTemplate | arn:aws:iam::aws:role-template/cognito-idp.amazonaws.com/AmazonCognitoIdentityPoolRoleTemplate:1 | AUTHENTICATED\_FLOW, identityPoolId, RoleName | 
| Amazon Cognito | AmazonCognitoIdentityPoolPushSynchronizationRoleTemplate | arn:aws:iam::aws:role-template/cognito-sync.amazonaws.com/AmazonCognitoIdentityPoolPushSynchronizationRoleTemplate:1 | RoleName, accountId, platformApplications, region | 
| Amazon Cognito | AmazonCognitoIdentityPoolStreamsRoleTemplate | arn:aws:iam::aws:role-template/cognito-sync.amazonaws.com/AmazonCognitoIdentityPoolStreamsRoleTemplate:1 | RoleName, accountId, streamName, streamRegion | 
| Amazon Cognito | AmazonCognitoUserPoolSmsConfigurationRoleTemplate | arn:aws:iam::aws:role-template/cognito-idp.amazonaws.com/AmazonCognitoUserPoolSmsConfigurationRoleTemplate:1 | RoleName, externalId | 
| Amazon Cognito | AmazonCognitoUserPoolUserImportRoleTemplate | arn:aws:iam::aws:role-template/cognito-idp.amazonaws.com/AmazonCognitoUserPoolUserImportRoleTemplate:1 | accountid, region, RoleName | 
| Amazon EKS | AmazonEKSAutoClusterRoleTemplate | arn:aws:iam::aws:role-template/eks.amazonaws.com/AmazonEKSAutoClusterRoleTemplate:1 | RoleName | 
| Amazon EKS | AmazonEKSAutoNodeRoleTemplate | arn:aws:iam::aws:role-template/ec2.amazonaws.com/AmazonEKSAutoNodeRoleTemplate:1 | RoleName | 
| AWS Elastic Beanstalk | PowerUserRoleTemplate | arn:aws:iam::aws:role-template/iam.amazonaws.com/PowerUserRoleTemplate:1 | AWSServiceName, RoleName | 
| Amazon EventBridge | PowerUserRoleTemplate | arn:aws:iam::aws:role-template/iam.amazonaws.com/PowerUserRoleTemplate:1 | AWSServiceName, RoleName | 
| AWS Glue | AWSGlueCrawlerS3PathsRoleTemplate | arn:aws:iam::aws:role-template/glue.amazonaws.com/AWSGlueCrawlerS3PathsRoleTemplate:1 | RoleName, accountId, s3path | 
| AWS Glue | AWSGluePowerUserRoleTemplate | arn:aws:iam::aws:role-template/glue.amazonaws.com/AWSGluePowerUserRoleTemplate:1 | accountId, RoleName | 
| AWS Lambda | PowerUserRoleTemplate | arn:aws:iam::aws:role-template/iam.amazonaws.com/PowerUserRoleTemplate:1 | AWSServiceName, RoleName | 
| Amazon RDS | AmazonRDSDirectoryServiceIntegrationRoleTemplate | arn:aws:iam::aws:role-template/rds.amazonaws.com/AmazonRDSDirectoryServiceIntegrationRoleTemplate:1 | RoleName, accountId | 
| Amazon RDS | AmazonRDSExportToS3RoleTemplate | arn:aws:iam::aws:role-template/rds.amazonaws.com/AmazonRDSExportToS3RoleTemplate:1 | RoleName, accountId, bucketName | 
| Amazon RDS | AmazonRDSImportFromS3RoleTemplate | arn:aws:iam::aws:role-template/rds.amazonaws.com/AmazonRDSImportFromS3RoleTemplate:1 | CUSTOM\_KMS\_KEY, RoleName, accountId, bucketName, keyAccountId, keyRegion, kmsKeyId, prefix | 
| Amazon RDS | AmazonRDSMonitoringRoleTemplate | arn:aws:iam::aws:role-template/rds.amazonaws.com/AmazonRDSMonitoringRoleTemplate:1 | RoleName, accountId | 
| Amazon RDS | AmazonRDSProxyRoleTemplate | arn:aws:iam::aws:role-template/rds.amazonaws.com/AmazonRDSProxyRoleTemplate:2 | PROXY\_WITH\_CUSTOM\_KEY, PROXY\_WITH\_DB\_CONNECTION, PROXY\_WITH\_SECRET, RoleName, accountId, dbResourceId, dbUser, keyId, region, secretId | 
| Amazon RDS | AmazonRDSSecretAccessForDMSRoleTemplate | arn:aws:iam::aws:role-template/rds.amazonaws.com/AmazonRDSSecretAccessForDMSRoleTemplate:1 | CUSTOM\_KMS\_KEY, RoleName, accountId, kmsKeyId, region, secretId | 
| Amazon SageMaker Unified Studio | AmazonSageMakerAdminIAMPermissiveExecutionRoleTemplate | arn:aws:iam::aws:role-template/datazone.amazonaws.com/AmazonSageMakerAdminIAMPermissiveExecutionRoleTemplate:1 | CMK\_ENABLED, RoleName, accountId, keyAccountId, keyRegion, kmsKeyId | 
| Amazon SageMaker Unified Studio | AmazonSageMakerUserIAMPermissiveExecutionRoleTemplate | arn:aws:iam::aws:role-template/datazone.amazonaws.com/AmazonSageMakerUserIAMPermissiveExecutionRoleTemplate:1 | RoleName, accountId | 
| AWS Secrets Manager | AWSSecretsManagerRotationRoleTemplate | arn:aws:iam::aws:role-template/secretsmanager.amazonaws.com/AWSSecretsManagerRotationRoleTemplate:1 | ADMIN\_RESOURCE\_ENABLED, CMK\_ENABLED, RoleName, accountId, adminType, kmsKeyArn, region, resourceType | 
| Amazon CloudWatch | PowerUserRoleTemplate | arn:aws:iam::aws:role-template/iam.amazonaws.com/PowerUserRoleTemplate:1 | AWSServiceName, RoleName | 

Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_create_role-manager.html

```
aws iam put-account-properties --properties RoleManager/Enabled=true
```

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_create_role-template.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_create_role-template.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_create_role-manager.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; it is the AWS CLI command that enables role manager, which uses role templates.

## Related

- [identities](./README.md)
- [id-roles-create-role-manager-enable-use](./id-roles-create-role-manager-enable-use.md)
