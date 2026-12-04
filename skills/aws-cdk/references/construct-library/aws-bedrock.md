---
source: https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_bedrock-readme.html
---

# Amazon Bedrock Construct Library

## Signature / Usage

Amazon Bedrock is a fully managed service that offers a choice of foundation models (FMs)
along with a broad set of capabilities for building generative AI applications.

This construct library provides a collection of constructs that can look up existing Bedrock models
for use with other services' CDK constructs, such as AWS Step Functions.

To look up a Bedrock base foundation model:

```ts
import * as bedrock from 'aws-cdk-lib/aws-bedrock';

bedrock.FoundationModel.fromFoundationModelId(
  this,
  'Model',
  bedrock.FoundationModelIdentifier.ANTHROPIC_CLAUDE_V2,
);
```

To look up a Bedrock provisioned throughput model:

```ts
import * as bedrock from 'aws-cdk-lib/aws-bedrock';

bedrock.ProvisionedModel.fromProvisionedModelArn(
  this,
  'Model',
  'arn:aws:bedrock:us-east-2:123456789012:provisioned-model/abc-123',
);
```

L2 constructs for this service are available in the [`@aws-cdk/aws-bedrock-alpha`](https://www.npmjs.com/package/@aws-cdk/aws-bedrock-alpha) package.

You can also use the automatically generated [L1](https://docs.aws.amazon.com/cdk/latest/guide/constructs.html#constructs_l1_using) constructs, in the same way you would use [the CloudFormation AWS::Bedrock resources](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/AWS_Bedrock.html) directly.

## Notes

- Source: https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_bedrock-readme.html (module README in the jsii assembly of the npm package aws-cdk-lib 2.278.0, tarball SHA-256 a4617464cad788ebbbd58fcdc856f4391c28494d985ad6bad18dc7c501f3f6ec; https://github.com/aws/aws-cdk tag v2.278.0; retrieved 2026-12-02)
- Mechanical change: heading levels are shifted under the template sections; the wording is unchanged.
- L1 constructs: the Cfn* classes of this module are generated one-to-one from CloudFormation resource types: CfnAgent ↔ AWS::Bedrock::Agent, CfnAgentAlias ↔ AWS::Bedrock::AgentAlias, CfnApplicationInferenceProfile ↔ AWS::Bedrock::ApplicationInferenceProfile, CfnAutomatedReasoningPolicy ↔ AWS::Bedrock::AutomatedReasoningPolicy, CfnAutomatedReasoningPolicyVersion ↔ AWS::Bedrock::AutomatedReasoningPolicyVersion, CfnBlueprint ↔ AWS::Bedrock::Blueprint, CfnDataAutomationLibrary ↔ AWS::Bedrock::DataAutomationLibrary, CfnDataAutomationProject ↔ AWS::Bedrock::DataAutomationProject, CfnDataSource ↔ AWS::Bedrock::DataSource, CfnEnforcedGuardrailConfiguration ↔ AWS::Bedrock::EnforcedGuardrailConfiguration, CfnFlow ↔ AWS::Bedrock::Flow, CfnFlowAlias ↔ AWS::Bedrock::FlowAlias, CfnFlowVersion ↔ AWS::Bedrock::FlowVersion, CfnGuardrail ↔ AWS::Bedrock::Guardrail, CfnGuardrailVersion ↔ AWS::Bedrock::GuardrailVersion, CfnIntelligentPromptRouter ↔ AWS::Bedrock::IntelligentPromptRouter, CfnKnowledgeBase ↔ AWS::Bedrock::KnowledgeBase, CfnKnowledgeBasePolicy ↔ AWS::Bedrock::KnowledgeBasePolicy, CfnPrompt ↔ AWS::Bedrock::Prompt, CfnPromptVersion ↔ AWS::Bedrock::PromptVersion, CfnResourcePolicy ↔ AWS::Bedrock::ResourcePolicy, CfnRetrievalInstruction ↔ AWS::Bedrock::RetrievalInstruction, CfnSession ↔ AWS::Bedrock::Session
- Distance: Using Amazon Bedrock as the backend of Claude Code is covered by the anthropic-claude-code-deploy skill. CDK is the AWS tool that synthesizes CloudFormation templates; Google Cloud IaC (Terraform / Infrastructure Manager) is the gcp-iac skill and CloudFormation template syntax is the aws-cloudformation skill.

## Related

- [construct-library](./README.md)
- [The CloudFormation layer (L1 constructs)](../developing-cdk-applications/cfn-layer.md)
