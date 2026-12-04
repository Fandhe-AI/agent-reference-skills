---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/creating-resources-with-cloudformation.html
---

# Create IAM resources with CloudFormation

## Signature / Usage

AWS Identity and Access Management is integrated with AWS CloudFormation, a service that helps you to model and set up your AWS resources so that you can spend less time creating and managing your resources and infrastructure. You create a template that describes all the AWS resources that you want (such as access keys, groups, group policies, instance profiles, managed policies, OIDC providers, inline policies, roles, role policies, SAML providers, server certificates, service-linked roles, users (and adding users to groups), user policies, and virtual MFA devices), and CloudFormation provisions and configures those resources for you. 

When you use CloudFormation, you can reuse your template to set up your IAM resources consistently and repeatedly. Describe your resources once, and then provision the same resources over and over in multiple AWS accounts and Regions. 

### IAM and CloudFormation templates

To provision and configure resources for IAM and related services, you must understand [CloudFormation templates](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/template-guide.html). Templates are formatted text files in JSON or YAML. These templates describe the resources that you want to provision in your CloudFormation stacks. If you're unfamiliar with JSON or YAML, you can use CloudFormation Designer to help you get started with CloudFormation templates. For more information, see [What is CloudFormation Designer?](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/working-with-templates-cfn-designer.html) in the *AWS CloudFormation User Guide*.

IAM supports creating access keys, groups, group policies, instance profiles, managed policies, OIDC providers, inline policies, roles, role policies, SAML providers, server certificates, service-linked roles, users (and adding users to groups), user policies, and virtual MFA devices in CloudFormation. For more information, including examples of JSON and YAML templates for IAM resources, see the [AWS Identity and Access Management resource type reference](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/AWS_IAM.html) in the *AWS CloudFormation User Guide*.

You can also create templates that create related resources, such as roles and managed policies.

Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/tutorial_saml-federated-role.html

```yaml
Resources:
  SAMLFederatedRole:
    Type: 'AWS::IAM::Role'
    Properties:
      RoleName: !If
        - HasCustomRoleName
        - !Ref RoleName
        - !Ref AWS::NoValue
      Description: 'IAM role with SAML provider trust'
      MaxSessionDuration: !Ref RoleSessionDuration
      PermissionsBoundary: !If
        - HasPermissionsBoundary
        - !Ref RolePermissionsBoundary
        - !Ref AWS::NoValue
      Path: !Ref RolePath
      AssumeRolePolicyDocument:
        Version: '2012-10-17'
        Statement:
          - Effect: Allow
            Principal:
              Federated: !Ref SAMLProviderARN
            Action: 'sts:AssumeRoleWithSAML'
            Condition:
              StringEquals:
                'SAML:aud': 'https://signin.aws.amazon.com/saml'
```

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/creating-resources-with-cloudformation.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/creating-resources-with-cloudformation.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/tutorial_saml-federated-role.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed because the page is about creating IAM resources with CloudFormation, and the borrowed excerpt is the Resources section of a template that creates an IAM role (full template, with the fixes described there, in `references/getting-started/tutorial-saml-federated-role.md` of this skill).
- Distance: CloudFormation itself (templates, stacks, StackSets) is covered by the `aws-cloudformation` skill, and Google Cloud infrastructure as code by the `gcp-iac` skill; this page covers only the IAM side.

## Related

- [README](./README.md)
- [Troubleshoot SAML federation with IAM](./troubleshoot-saml.md)
- [Use AWS CloudShell to work with AWS Identity and Access Management](./using-aws-with-cloudshell.md)
