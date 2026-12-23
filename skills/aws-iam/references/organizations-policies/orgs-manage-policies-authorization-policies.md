---
source: https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_authorization_policies.html
---

# Authorization policies in AWS Organizations

## Signature / Usage

Authorization policies in AWS Organizations enable you to centrally configure and manage access for principals and resources in your member accounts. How those policies affect the organizational units (OUs) and accounts that you apply them to depends on the type of authorization policy that you apply.

There are two different types of authorization policies in AWS Organizations: service control policies (SCPs) and resource control policies (RCPs).

### Differences between SCPs and RCPs

SCPs are principal-centric controls. SCPs create a permissions guardrail, or set limits, on the maximum permissions available to principals in your member accounts. You can use an SCP when you want to centrally enforce consistent access controls on principals in your organization. This can include specifying which services your IAM users and IAM roles can access, which resources they can access, or the conditions under which they can make requests (for example, from specific regions or networks).

RCPs are resource-centric controls. RCPs create a permissions guardrail, or set limits, on the maximum permissions available for resources in your member accounts. You can use an RCP when you want to centrally enforce consistent access controls across resources in your organization. This can restrict access to your resources so that they can only be accessed by identities that belong to your organization, or specifying the conditions under which identities external to your organization can access your resources.

Some controls can be applied in a similar way through SCPs and RCPs. For example, you might want to [prevent your users from uploading unencrypted objects to S3](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps_examples_s3.html#example-s3-1) which can be written as an SCP to enforce a control on the actions that your principals can take on your S3 buckets. This control can also be written as an RCP to require encryption whenever any principal uploads objects to your S3 bucket. The second option might be preferred if your bucket allows principals outside of your organization, such as third-party vendors, to upload objects to your S3 bucket. However, some controls can only be implemented in an RCP, and some controls can only be implemented in an SCP. For more information, see [General use cases for SCPs and RCPs](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_authorization_policies.html#scps-rcps-general-use-cases).

### Using SCPs and RCPs

SCPs and RCPs are independent controls. You can choose to enable only SCPs or RCPs, or use both policy types together. By using both SCPs and RCPs, you can create a [data perimeter](https://aws.amazon.com/identity/data-perimeters-on-aws/) around your identities and your resources.

SCPs provide an ability to control which resources your identities can access. For example, you may want to allow your identities to access resources in your AWS organization. However, you may want to prevent your identities from accessing resources outside of your organization. You can enforce this control using SCPs.

RCPs provide an ability to control which identities can access your resources. For example, you may want to allow identities in your organization to be able to access resources in your organization. However, you may want to prevent identities external to your organization from accessing your resources. You can enforce this control using RCPs. RCPs provide an ability to impact the effective permissions for principals external to your organization that are accessing your resources. SCPs can only impact the effective permissions for principals within your AWS organization.

#### General use cases for SCPs and RCPs

The following table details general use cases for using an SCP and RCPs

<table>
<thead>
  <tr><th colspan="2"></th><th colspan="4"><b>Impacts</b></th></tr>
</thead>
<tbody>
  <tr><th><b>Use case</b></th><th><b>Policy type</b></th><th><b>Your identities</b></th><th><b>External identities</b></th><th><b>Your Resources</b></th><th><b>External resources (target of the request)</b></th></tr>
  <tr><td>Restrict which services or actions your identities can use</td><td>SCP</td><td>Yes</td><td>No</td><td>Yes</td><td>Yes</td></tr>
  <tr><td>Restrict which resources your identities can access</td><td>SCP</td><td>Yes</td><td>No</td><td>Yes</td><td>Yes</td></tr>
  <tr><td>Enforce requirements on how your identities can access resources</td><td>SCP</td><td>Yes</td><td>No</td><td>Yes</td><td>Yes</td></tr>
  <tr><td>Restrict which identities can access your resources</td><td>RCP</td><td>Yes</td><td>Yes</td><td>Yes</td><td>No</td></tr>
  <tr><td>Protect sensitive resources in your organization</td><td>RCP</td><td>Yes</td><td>Yes</td><td>Yes</td><td>No</td></tr>
  <tr><td>Enforce requirements on how your resources can be accessed</td><td>RCP</td><td>Yes</td><td>Yes</td><td>Yes</td><td>No</td></tr>
</tbody>
</table>

Snippet taken from https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps_evaluation.html

```json
{
"Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "ec2:*",
                "cloudwatch:*",
                "organizations:*"
            ],
            "Resource": "*"
        }
    ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_authorization_policies.html (Markdown twin https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_authorization_policies.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-22)
- Snippet taken from https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps_evaluation.html (retrieved 2026-12-24): borrowed because the page introduces SCPs and RCPs, and this snippet is an SCP; the source page has no code.
- Safety: the borrowed snippet is an SCP that allows `ec2:*`, `cloudwatch:*` and `organizations:*` on `"Resource": "*"`; it is an intentionally broad illustration that must be adapted and tested before it is attached to an organization, an OU or an account.

## Related

- [README](./README.md)
- [Service control policies (SCPs)](./orgs-manage-policies-scps.md)
- [Resource control policies (RCPs)](./orgs-manage-policies-rcps.md)
