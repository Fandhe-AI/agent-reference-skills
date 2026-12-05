---
source: https://docs.aws.amazon.com/rolesanywhere/latest/userguide/quotas.html
---

# Quotas for AWS Identity and Access Management Roles Anywhere

## Signature / Usage

Your AWS account has default quotas, formerly referred to as limits, for each AWS service. Unless otherwise noted, each quota is Region-specific. You can request increases for some quotas, and other quotas cannot be increased.

To view the quotas for AWS Identity and Access Management Roles Anywhere, open the [Service Quotas console](https://console.aws.amazon.com/servicequotas/home). In the navigation pane, choose **AWS services** and select **IAM Roles Anywhere**.

To request a quota increase, see [Requesting a Quota Increase](https://docs.aws.amazon.com/servicequotas/latest/userguide/request-quota-increase.html) in the *Service Quotas User Guide*. If the quota is not yet available in Service Quotas, use the [limit increase form](https://console.aws.amazon.com/support/home#/case/create?issueType=service-limit-increase).

### Throttling

Workloads obtain session credentials by using an endpoint that does not use AWS authenticated principals, which would typically be used to limit the rate of operations. IAM Roles Anywhere will limit the rate of calls to the credential endpoint by the authenticating certificate information and IP address (including VPC Endpoint, if applicable). 

Snippet taken from https://docs.aws.amazon.com/rolesanywhere/latest/userguide/resource-aliases.html

```bash
PROMPT> aws rolesanywhere create-profile \
    --name {{web-servers-profile}} \
    --role-arns {{arn:aws:iam::111122223333:role/WebServerRole}} \
    --alias-name web-servers
```

## Options / Props

### Quotas for AWS Identity and Access Management Roles Anywhere

Your AWS account has the following quotas related to IAM Roles Anywhere and each quota is per AWS Region.

| Resource | Description | Default value | Adjustable | 
| --- | --- | --- | --- | 
| Combined rate of trust anchor requests | The maximum transactions per second for ListTrustAnchors, CreateTrustAnchor, GetTrustAnchor, UpdateTrustAnchor, DeleteTrustAnchor, EnableTrustAnchor, and DisableTrustAnchor requests combined. | 1 per second | Yes | 
| Combined rate of profile requests | The maximum transactions per second for ListProfiles, CreateProfile, GetProfile, UpdateProfile, DeleteProfile, EnableProfile, and DisableProfile requests combined. | 1 per second | Yes | 
| Combined rate of subject requests | The maximum transactions per second for ListSubjects and GetSubject requests combined. | 1 per second | Yes | 
| Combined rate of tagging requests | The maximum transactions per second for TagResource, UntagResource, and ListTagsForResource requests combined. | 1 per second | Yes | 
| Combined rate of CRL requests | The maximum transactions per second for ListCrls, GetCrl, ImportCrl, UpdateCrl, DeleteCrl, EnableCrl, and DisableCrl requests combined. | 1 per second | Yes | 
| Rate of CreateSession requests | The maximum transactions per second for CreateSession requests. | 20 per second | Yes | 
| Trust anchors | The maximum number of trust anchors that you can create within an account. | 50 | Yes | 
| Profiles | The maximum number of profiles that you can create within an account. | 250 | Yes | 
| CRLs per trust anchor | The maximum number of Certificate Revocation Lists (CRLs) that you can create per trust anchor within an account. | 2 | Yes | 
| Trust anchor bundle size | The maximum size of the certificate bundle that you can upload per trust anchor within an account. | 25 KB | Yes | 
| Roles per profile | The maximum number of roles that you can create per profile within an account. | 250 | No | 

## Notes

- Source: https://docs.aws.amazon.com/rolesanywhere/latest/userguide/quotas.html (Markdown twin https://docs.aws.amazon.com/rolesanywhere/latest/userguide/quotas.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-04)
- Snippet taken from https://docs.aws.amazon.com/rolesanywhere/latest/userguide/resource-aliases.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; the quotas apply to the profile and trust anchor operations that the borrowed `create-profile` command calls.

## Related

- [roles-anywhere](./README.md)
- [What is AWS Identity and Access Management Roles Anywhere?](./introduction.md)
- [Using aliases for trust anchors, profiles, and CRLs](./resource-aliases.md)
- [IAM Roles Anywhere CreateSession API](./authentication-create-session.md)
