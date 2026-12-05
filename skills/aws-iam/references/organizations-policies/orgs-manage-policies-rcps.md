---
source: https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_rcps.html
---

# Resource control policies (RCPs)

## Signature / Usage

> [!NOTE]
> **Service control policies (SCPs) and resource control policies (RCPs)**
> Use an SCP when you need to limit permissions of IAM principals within your organization's member accounts.
> Use an RCP when you need to restrict IAM principals that are external to your organization accounts making requests to access resources within your organization’s member accounts.
> For more information, see [Understanding SCPs and RCPs](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_authorization_policies.html).

Resource control policies (RCPs) are a type of organization policy that you can use to manage permissions in your organization. RCPs offer central control over the maximum available permissions for resources in your organization. RCPs help you to ensure resources in your accounts stay within your organization’s access control guidelines. RCPs are available only in an organization that has [all features enabled](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_org_support-all-features.html). RCPs aren't available if your organization has enabled only the consolidated billing features. For instructions on enabling RCPs, see [Enabling a policy type](https://docs.aws.amazon.com/organizations/latest/userguide/enable-policy-type.html).

RCPs alone are not sufficient in granting permissions to the resources in your organization. No permissions are granted by an RCP. An RCP defines a permissions guardrail, or sets limits, on the actions that identities can take on resources in your organizations. The administrator must still attach identity-based policies to IAM users or roles, or resource-based policies to resources in your accounts to actually grant permissions. For more information, see [Identity-based policies and resource-based policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_identity-vs-resource.html) in the *IAM User Guide*.

The [effective permissions](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_rcps.html#rcp-effects-on-permissions) are the logical intersection between what is allowed by the RCPs and [service control policies (SCPs)](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps.html) and what is allowed by the identity-based and resource-based policies.

**RCPs don't affect resources in the management account**  
RCPs don't affect resources in the management account. They only affect resources in the member accounts within your organization. This also means that RCPs apply to member accounts that are designated as delegated administrators.

### List of AWS services that support RCPs

RCPs apply to actions for the following AWS services:
- [Amazon AppFlow](https://docs.aws.amazon.com/appflow) `(prefix:appflow)`
- [Amazon AppIntegrations](https://docs.aws.amazon.com/connect/latest/APIReference/API_Operations_Amazon_AppIntegrations_Service.html) `(prefix:app-integrations)`
- [Amazon AppStream](https://docs.aws.amazon.com/appstream2) `(prefix:appstream)`
- [Amazon Aurora DSQL](https://docs.aws.amazon.com/aurora-dsql) `(prefix:dsql)`
- [Amazon Bedrock AgentCore](https://docs.aws.amazon.com/bedrock-agentcore) `(prefix:bedrock-agentcore)`
- [Amazon Cloud Directory](https://docs.aws.amazon.com/clouddirectory) `(prefix:clouddirectory)`
- [Amazon CloudFront](https://docs.aws.amazon.com/cloudfront) `(prefix:cloudfront)`
- [Amazon CloudSearch](https://docs.aws.amazon.com/cloudsearch) `(prefix:cloudsearch)`
- [Amazon CloudWatch](https://docs.aws.amazon.com/cloudwatch) `(prefix:cloudwatch)`
- [Amazon CloudWatch Internet Monitor](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-InternetMonitor.html) `(prefix:internetmonitor)`
- [Amazon CloudWatch Logs](https://docs.aws.amazon.com/cloudwatch) `(prefix:logs)`
- [Network Synthetic Monitor](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/what-is-network-monitor.html) `(prefix:networkmonitor)`
- [Amazon CloudWatch RUM](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-RUM.html) `(prefix:rum)`
- [Amazon Cognito](https://docs.aws.amazon.com/cognito) `(prefix:cognito-identity)`
- [Amazon Cognito User Pools](https://docs.aws.amazon.com/cognito) `(prefix:cognito-idp)`
- [Amazon Comprehend](https://docs.aws.amazon.com/comprehend) `(prefix:comprehend)`
- [Amazon Comprehend Medical](https://docs.aws.amazon.com/comprehend-medical) `(prefix:comprehendmedical)`
- [Amazon Data Firehose](https://docs.aws.amazon.com/firehose) `(prefix:firehose)`
- [Amazon DevOps Guru](https://docs.aws.amazon.com/devops-guru) `(prefix:devops-guru)`
- [Amazon DynamoDB](https://docs.aws.amazon.com/dynamodb) `(prefix:dynamodb)`
- [DynamoDB Accelerator](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.html) `(prefix:dax)`
- [Amazon EC2 Auto Scaling](https://docs.aws.amazon.com/autoscaling) `(prefix:autoscaling)`
- [Amazon Elastic Block Store](https://docs.aws.amazon.com/ebs) `(prefix:ebs)`
- [Amazon Elastic Container Registry](https://docs.aws.amazon.com/ecr) `(prefix:ecr)`
- [Amazon Elastic Container Registry Public](https://docs.aws.amazon.com/AmazonECR/latest/public) `(prefix:ecr-public)`
- [Amazon Elastic File System](https://docs.aws.amazon.com/efs) `(prefix:elasticfilesystem)`
- [Amazon EventBridge Schemas](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-schema.html) `(prefix:schemas)`
- [Amazon GameLift Servers](https://docs.aws.amazon.com/gameliftservers) `(prefix:gamelift)`
- [Amazon Inspector Scan](https://docs.aws.amazon.com/inspector) `(prefix:inspector-scan)`
- [Amazon Kendra](https://docs.aws.amazon.com/kendra) `(prefix:kendra)`
- [Amazon Kinesis Video Streams](https://docs.aws.amazon.com/kinesisvideostreams/latest/dg/what-is-kinesis-video) `(prefix:kinesisvideo)`
- [Amazon Lex V2](https://docs.aws.amazon.com/lexv2/latest/dg/what-is.html) `(prefix:lexv2-runtime)`
- [Amazon Macie](https://docs.aws.amazon.com/macie) `(prefix:macie2)`
- [Amazon Managed Blockchain](https://docs.aws.amazon.com/managed-blockchain) `(prefix:managedblockchain)`
- [Amazon Managed Grafana](https://docs.aws.amazon.com/grafana) `(prefix:grafana)`
- [Amazon MemoryDB](https://docs.aws.amazon.com/memorydb) `(prefix:memorydb)`
- [Amazon OpenSearch Serverless](https://docs.aws.amazon.com/opensearch-service) `(prefix:aoss)`
- [Amazon Personalize](https://docs.aws.amazon.com/personalize) `(prefix:personalize)`
- [Amazon Polly](https://docs.aws.amazon.com/polly) `(prefix:polly)`
- [Amazon S3](https://docs.aws.amazon.com/s3) `(prefix:s3)`
- [Amazon Security Lake](https://docs.aws.amazon.com/security-lake) `(prefix:securitylake)`
- [Amazon Simple Notification Service](https://docs.aws.amazon.com/sns) `(prefix:sns)`
- [Amazon Simple Workflow Service](https://docs.aws.amazon.com/amazonswf/latest/developerguide) `(prefix:swf)`
- [Amazon SQS](https://docs.aws.amazon.com/sqs) `(prefix:sqs)`
- [Amazon Textract](https://docs.aws.amazon.com/textract) `(prefix:textract)`
- [Amazon Timestream for InfluxDB](https://docs.aws.amazon.com/timestream/latest/developerguide/timestream-for-influxdb) `(prefix:timestream-influxdb)`
- [Amazon Transcribe](https://docs.aws.amazon.com/transcribe) `(prefix:transcribe)`
- [Amazon Translate](https://docs.aws.amazon.com/translate) `(prefix:translate)`
- [Amazon WorkSpaces](https://docs.aws.amazon.com/workspaces) `(prefix:workspaces)`
- [AWS Agent Registry](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/registry.html) `(prefix:agent-registry)`
- [AWS Amplify](https://docs.aws.amazon.com/amplify) `(prefix:amplify)`
- [AWS AppConfig](https://docs.aws.amazon.com/appconfig) `(prefix:appconfig)`
- [Application Auto Scaling](https://docs.aws.amazon.com/autoscaling/application/userguide/what-is-application-auto-scaling.html) `(prefix:application-autoscaling)`
- [AWS Audit Manager](https://docs.aws.amazon.com/audit-manager) `(prefix:auditmanager)`
- [AWS Auto Scaling](https://docs.aws.amazon.com/autoscaling/plans/userguide) `(prefix:autoscaling-plans)`
- [AWS Backup](https://docs.aws.amazon.com/aws-backup) `(prefix:backup)`
- [AWS Budgets](https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-managing-costs.html) `(prefix:budgets)`
- [AWS Clean Rooms](https://docs.aws.amazon.com/clean-rooms) `(prefix:cleanrooms)`
- [AWS Cloud Map](https://docs.aws.amazon.com/cloud-map) `(prefix:servicediscovery)`
- [AWS CloudTrail Data Service](https://docs.aws.amazon.com/awscloudtraildata/latest/APIReference) `(prefix:cloudtrail-data)`
- [AWS CodeArtifact](https://docs.aws.amazon.com/codeartifact) `(prefix:codeartifact)`
- [AWS CodeBuild](https://docs.aws.amazon.com/codebuild) `(prefix:codebuild)`
- [AWS CodeCommit](https://docs.aws.amazon.com/codecommit) `(prefix:codecommit)`
- [AWS CodePipeline](https://docs.aws.amazon.com/codepipeline) `(prefix:codepipeline)`
- [AWS Compute Optimizer](https://docs.aws.amazon.com/compute-optimizer) `(prefix:compute-optimizer)`
- [AWS Cost Optimization Hub](https://docs.aws.amazon.com/cost-management/latest/userguide/cost-optimization-hub) `(prefix:cost-optimization-hub)`
- [Amazon EventBridge](https://docs.aws.amazon.com/eventbridge) `(prefix:events)`
- [AWS Firewall Manager](https://docs.aws.amazon.com/waf/latest/developerguide/fms-chapter.html) `(prefix:fms)`
- [AWS Fault Injection Service](https://docs.aws.amazon.com/fis) `(prefix:fis)`
- [AWS Health](https://docs.aws.amazon.com/health) `(prefix:health)`
- [IAM Roles Anywhere](https://docs.aws.amazon.com/rolesanywhere/latest/userguide) `(prefix:rolesanywhere)`
- [AWS Key Management Service](https://docs.aws.amazon.com/kms) `(prefix:kms)`
- [AWS Migration Hub Refactor Spaces](https://docs.aws.amazon.com/migrationhub-refactor-spaces/latest/userguide/what-is-mhub-refactor-spaces.html) `(prefix:refactor-spaces)`
- [Amazon OpenSearch Service](https://docs.aws.amazon.com/opensearch-service) `(prefix:opensearch)`
- [AWS Pricing Calculator](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/price-changes.html) `(prefix:pricing)`
- [AWS Private CA Connector for Active Directory](https://docs.aws.amazon.com/privateca/latest/userguide/connector-for-ad) `(prefix:pca-connector-ad)`
- [AWS Private Certificate Authority](https://docs.aws.amazon.com/privateca) `(prefix:acm-pca)`
- [AWS Resilience Hub](https://docs.aws.amazon.com/resilience-hub) `(prefix:resiliencehub)`
- [AWS Resource Groups](https://docs.aws.amazon.com/ARG/latest/userguide) `(prefix:resource-groups)`
- [AWS Secrets Manager](https://docs.aws.amazon.com/secretsmanager) `(prefix:secretsmanager)`
- [AWS Systems Manager Incident Manager](https://docs.aws.amazon.com/systems-manager) `(prefix:ssm-incidents)`
- [AWS Security Token Service](https://docs.aws.amazon.com/iam/#sts) `(prefix:sts)`
- [AWS Sign-In](https://docs.aws.amazon.com/signin) `(prefix:signin)`
- [AWS Signer](https://docs.aws.amazon.com/signer) `(prefix:signer)`
- [AWS Support](https://docs.aws.amazon.com/aws-support) `(prefix:support)`
- [AWS Transfer Family](https://docs.aws.amazon.com/transfer) `(prefix:transfer)`
- [AWS User Notifications](https://docs.aws.amazon.com/notifications) `(prefix:notifications)`
- [AWS WAF](https://docs.aws.amazon.com/waf) `(prefix:wafv2)`
- [AWS X-Ray](https://docs.aws.amazon.com/xray) `(prefix:xray)`

### Testing effects of RCPs

AWS strongly recommends that you don't attach RCPs to the root of your organization without thoroughly testing the impact that the policy has on resources in your accounts. You can begin by attaching RCPs to individual test accounts, moving them up to OUs lower in the hierarchy, and then working your way up through the organization structure as needed. One way to determine impact is to review AWS CloudTrail logs for Access Denied errors.

### Maximum size of RCPs

All characters in your RCP count against its [maximum size](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_reference_limits.html#min-max-values). The examples in this guide show the RCPs formatted with extra white space to improve their readability. However, to save space if your policy size approaches the maximum size, you can delete any white space, such as space characters and line breaks that are outside quotation marks.

> [!TIP]
> Use the visual editor to build your RCP. It automatically removes extra white space.

### Attaching RCPs to different levels in the organization

You can attach RCPs directly to individual accounts, OUs, or the organization root. For a detailed explanation of how RCPs work, see [RCP evaluation](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_rcps_evaluation.html).

### RCP effects on permissions

RCPs are a type of AWS Identity and Access Management (IAM) policy. They are most closely related to [resource-based policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_identity-vs-resource.html). However, an RCP never grants permissions. Instead, RCPs are access controls that specify the maximum available permissions for resources in your organization. For more information, see [Policy evaluation logic](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic.html) in the *IAM User Guide*.
- RCPs apply to resources for a subset of AWS services. For more information, see [List of AWS services that support RCPs](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_rcps.html#rcp-supported-services).
- RCPs ***affect only resources*** that are managed by accounts that are part of the organization which has attached the RCPs. They don't affect resources from accounts outside the organization. For example, consider an Amazon S3 bucket that's owned by Account A in an organization. The bucket policy (a resource-based policy) grants access to users from Account B outside the organization. Account A has an RCP attached. That RCP applies to the S3 bucket in Account A even when accessed by users from Account B. However, that RCP does not apply to resources in Account B when accessed by users in Account A.
- An RCP restricts permissions for resources in member accounts. Any resource in an account has only those permissions permitted by ***every*** parent above it. If a permission is blocked at any level above the account, a resource in the affected account does not have that permission, even if the resource owner attaches a resource-based policy that allows full access to any user.
- RCPs apply to the resources that are authorized as part of an operation request. These resources can be found in the “Resource type” column of the Action table in the [Service Authorization Reference](https://docs.aws.amazon.com/service-authorization/latest/reference/reference_policies_actions-resources-contextkeys.html#actions_table). If a resource is specified in the "Resource type" column, then the RCPs of the resource owner's account are applied. For example, `s3:GetObject` authorizes the object resource. Whenever a `GetObject` request is made, an applicable RCP will apply to determine whether the requesting principal can invoke the `GetObject` operation. An *applicable RCP* is an RCP that has been attached to an account, to an organizational unit (OU), or to the root of the organization that owns the resource being accessed.
- RCPs affect only resources in ***member*** accounts in the organization. They have no effect on resources in the management account. This also means that RCPs apply to member accounts that are designated as delegated administrators. For more information, see [Best practices for the management account](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_best-practices_mgmt-acct.html).
- When a principal makes a request to access a resource within an account that has an attached RCP (a resource with an applicable RCP), the RCP is included in the policy evaluation logic to determine whether the principal is allowed or denied access.
- RCPs impact the effective permissions of principals trying to access resources in a member account with an applicable RCP, regardless of whether the principals belong to the same organizations or not. This includes root users. The exception is when principals are service-linked roles because RCPs do not apply to calls made by service-linked roles. Service-linked roles enable AWS services to perform necessary actions on your behalf and can't be restricted by RCPs.
- Users and roles must still be granted permissions with appropriate IAM permission policies, including identity-based and resource-based policies. A user or role without any IAM permission policies has no access, even if an applicable RCP allows all services, all actions, and all resources.

### Resources and entities not restricted by RCPs

You ***can't*** use RCPs to restrict the following:
- Any action on resources in the management account.
- RCPs do not impact the effective permissions of any service-linked role. Service-linked roles are a unique type of IAM role that is linked directly to an AWS service and include all the permissions that the service requires to call other AWS services on your behalf. The permissions of service-linked roles can't be restricted by RCPs. RCPs also do not impact AWS services' ability to assume a service-linked role; that is, the service-linked role's trust policy is also not impacted by RCPs.
- RCPs do not apply to [AWS managed keys for AWS Key Management Service](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#aws-managed-cmk). AWS managed keys are created, managed, and used on your behalf by an AWS service. You cannot change or manage their permissions.
- RCPs do not impact following permissions:

<table>
<thead>
  <tr><th>Service</th><th>API</th><th>Resources not authorized by RCPs</th></tr>
</thead>
<tbody>
  <tr><td>AWS Key Management Service</td><td><code>kms:RetireGrant</code></td><td>RCPs do not impact the <code>kms:RetireGrant</code> permission. For more information on how permission to <code>kms:RetireGrant</code> is determined, see <a href="https://docs.aws.amazon.com/kms/latest/developerguide/grant-delete.html">Retiring and revoking grants</a> in the <i>AWS KMS Developer Guide</i>.</td></tr>
</tbody>
</table>

Snippet taken from https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_rcps_syntax.html

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Deny",
            "Principal": "*",
            "Action": "s3:*",
            "Resource": "*",
            "Condition": {
                "BoolIfExists": {
                    "aws:SecureTransport": "false"
                }
            }
        }
    ]
}
```

### RCP evaluation

> [!NOTE]
> The information in this section does ***not*** apply to declarative policy types, including backup policies, tag policies, chat applications policies, or AI services opt-out policies. For more information, see [Understanding declarative policy inheritance](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_inheritance_mgmt.html).

As you can attach multiple resource control policies (RCPs) at different levels in AWS Organizations, understanding how RCPs are evaluated can help you write RCPs that yield the right outcome.

#### Strategy for using RCPs

The `RCPFullAWSAccess` policy is an AWS managed policy. It is automatically attached to the organization root, every OU, and every account in your organization, when you enable resource control policies (RCPs). You cannot detach this policy. This default RCP allows all principals and actions access to pass through RCP evaluation, meaning until you start creating and attaching RCPs, all your existing IAM permissions continue to operate as they did. This AWS managed policy does not grant access.

You can make use of `Deny` statements to block access to resources in your organization. For a permission to be **denied** for a resource in a specific account, **any RCP** from the root through each OU in the direct path to the account (including the target account itself) can deny that permission.

`Deny` statements are a powerful way to implement restrictions that should be true for a broader part of your organization. For example, you can attach a policy to help prevent identities external to your organization from accessing your resources root level, and that will be effective for all accounts in the organization. AWS strongly recommends that you don't attach RCPs to the root of your organization without thoroughly testing the impact that the policy has on resources in your accounts.

In Figure 1, there is an RCP attached to the Production OU that has an explicit `Deny` statement specified for a given service. As a result, both Account A and Account B will be denied access to the service as a deny policy attached to any level in the organization is evaluated for all the OUs and member accounts underneath it.

*Figure 1: Example organization structure with an `Deny` statement attached at Production OU and its impact on Account A and Account B*

## Notes

- Source: https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_rcps.html (Markdown twin https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_rcps.md; retrieved 2026-12-02; guide Document history latest entry 2026-09-25)
- Source: https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_rcps_evaluation.html (Markdown twin https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_rcps_evaluation.md; retrieved 2026-12-02; guide Document history latest entry 2026-09-25): merged as "RCP evaluation" (decision 2026-12-02).
- Snippet taken from https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_rcps_syntax.html (retrieved 2026-12-02): borrowed because the page is about RCPs and this snippet is an RCP; the source page has no code.
- The image of figure 1 in the merged "RCP evaluation" section is not reproduced; the sentence that refers to it and the figure caption are kept as in the source.
- Safety: the borrowed snippet is an RCP that denies `s3:*` for every principal (`"Principal": "*"`, `"Resource": "*"`) when `aws:SecureTransport` is false; it is an intentionally broad illustration that must be adapted and tested before it is attached to an organization, an OU or an account.

## Related

- [README](./README.md)
- [RCP syntax](./orgs-manage-policies-rcps-syntax.md)
- [Authorization policies in AWS Organizations](./orgs-manage-policies-authorization-policies.md)
