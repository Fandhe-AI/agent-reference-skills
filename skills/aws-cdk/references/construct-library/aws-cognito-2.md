---
source: https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_cognito-readme.html
---

# Amazon Cognito Construct Library (part 2 of 2)

## Signature / Usage

### User Pools

#### Analytics Configuration

##### When specifying a Pinpoint application from a different account

If you specify the `applicationId`, `externalId`, or `role` properties, do not specify the `application` property.
(In this case, the `applicationId`, `externalId`, and `role` must all be specified.)

Those three attributes are for the cases when Cognito user pool need to be connected to Pinpoint app in other account.

```ts
import * as pinpoint from 'aws-cdk-lib/aws-pinpoint';

declare const userPool: cognito.UserPool;
declare const pinpointApp: pinpoint.CfnApp;
declare const pinpointRole: iam.Role;

new cognito.UserPoolClient(this, 'Client', {
  userPool,
  analytics: {
    // Your Pinpoint project ID
    applicationId: pinpointApp.ref,

    // External ID for the IAM role
    externalId: "sample-external-id",

    // IAM role that Cognito can assume to publish to Pinpoint
    role: pinpointRole,

    // Whether to include user data in analytics events
    shareUserData: true,
  },
});
```

## Notes

- Source: https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_cognito-readme.html (module README in the jsii assembly of the npm package aws-cdk-lib 2.278.0, tarball SHA-256 a4617464cad788ebbbd58fcdc856f4391c28494d985ad6bad18dc7c501f3f6ec; https://github.com/aws/aws-cdk tag v2.278.0; retrieved 2026-12-02)
- Part 2 of 2 of https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_cognito-readme.html
- Mechanical change: heading levels are shifted under the template sections; consecutive blank lines outside code blocks are collapsed to one (MD012); the wording is unchanged. Part 2 holds the source lines 1252-1283 (the "When specifying a Pinpoint application from a different account" section); the "User Pools" and "Analytics Configuration" headings of the source are repeated at the top of this part so that the subsection keeps its parents.
- L1 constructs: the Cfn* classes of this module are generated one-to-one from CloudFormation resource types: CfnIdentityPool ↔ AWS::Cognito::IdentityPool, CfnIdentityPoolPrincipalTag ↔ AWS::Cognito::IdentityPoolPrincipalTag, CfnIdentityPoolRoleAttachment ↔ AWS::Cognito::IdentityPoolRoleAttachment, CfnLogDeliveryConfiguration ↔ AWS::Cognito::LogDeliveryConfiguration, CfnManagedLoginBranding ↔ AWS::Cognito::ManagedLoginBranding, CfnTerms ↔ AWS::Cognito::Terms, CfnUserPool ↔ AWS::Cognito::UserPool, CfnUserPoolClient ↔ AWS::Cognito::UserPoolClient, CfnUserPoolClientSessionConfigurationAttachment ↔ AWS::Cognito::UserPoolClientSessionConfigurationAttachment, CfnUserPoolDomain ↔ AWS::Cognito::UserPoolDomain, CfnUserPoolGroup ↔ AWS::Cognito::UserPoolGroup, CfnUserPoolIdentityProvider ↔ AWS::Cognito::UserPoolIdentityProvider, CfnUserPoolRegionalConfigurationAttachment ↔ AWS::Cognito::UserPoolRegionalConfigurationAttachment, CfnUserPoolReplica ↔ AWS::Cognito::UserPoolReplica, CfnUserPoolResourceServer ↔ AWS::Cognito::UserPoolResourceServer, CfnUserPoolRiskConfigurationAttachment ↔ AWS::Cognito::UserPoolRiskConfigurationAttachment, CfnUserPoolSessionConfigurationAttachment ↔ AWS::Cognito::UserPoolSessionConfigurationAttachment, CfnUserPoolUICustomizationAttachment ↔ AWS::Cognito::UserPoolUICustomizationAttachment, CfnUserPoolUser ↔ AWS::Cognito::UserPoolUser, CfnUserPoolUserToGroupAttachment ↔ AWS::Cognito::UserPoolUserToGroupAttachment
- Corrected from the official docs: the source text says `roleArn`, but the property used in the code example is `role` (an IAM `Role`); the text says `role` (checked 2026-12-05).
- Distance: CDK is the AWS tool that synthesizes CloudFormation templates; Google Cloud IaC (Terraform / Infrastructure Manager) is the gcp-iac skill and CloudFormation template syntax is the aws-cloudformation skill.

## Related

- [construct-library](./README.md)
- [Amazon Cognito Construct Library (part 1 of 2)](./aws-cognito-1.md)
- [The CloudFormation layer (L1 constructs)](../developing-cdk-applications/cfn-layer.md)
