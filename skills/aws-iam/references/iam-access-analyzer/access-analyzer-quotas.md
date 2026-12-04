---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-quotas.html
---

# IAM Access Analyzer quotas

## Signature / Usage

IAM Access Analyzer has the following quotas:

¹Some quotas are customer-configurable using [Service Quotas](https://docs.aws.amazon.com/servicequotas/latest/userguide/intro.html).

Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-policy-generation.html

```json
{
  "Sid": "AllowUserToGeneratePolicy",
  "Effect": "Allow",
  "Action": [
    "access-analyzer:CancelPolicyGeneration",
    "access-analyzer:GetGeneratedPolicy",
    "access-analyzer:ListPolicyGenerations",
    "access-analyzer:StartPolicyGeneration"
  ],
  "Resource": "*"
}
```

## Options / Props

### IAM Access Analyzer quotas

| Resource | Default quota | Maximum quota | 
| --- | --- | --- | 
| Maximum account-level analyzers per analyzer type per AWS account per Region | 1 | 1 | 
| Maximum organization-level external or unused access analyzers per analyzer type per AWS account per Region | 5 | 20¹ | 
| Maximum organization-level internal access analyzers per AWS organization per Region | 1 | 1 | 
| Maximum archive rules per analyzer | 100<br />Each archive rule can have up to 20 values per criterion. | 1,000¹ | 
| Maximum number of access previews per analyzer per hour | 1,000 | 1,000 | 
| AWS CloudTrail log files processed per policy generations | 100,000 | 100,000 | 
| Concurrent policy generations | 1 | 1 | 
| Policy generation AWS CloudTrail data size | 25 GB | 25 GB | 
| Policy generation AWS CloudTrail time range | 90 days | 90 days | 
| Policy generations per day | Africa (Cape Town): 5<br />Asia Pacific (Hong Kong): 5<br />Asia Pacific (Jakarta): 5<br />Europe (Milan): 5<br />Middle East (Bahrain): 5<br />All other supported regions: 50 Canceled policy generation requests apply to the daily quota.  | Africa (Cape Town): 5<br />Asia Pacific (Hong Kong): 5<br />Asia Pacific (Jakarta): 5<br />Europe (Milan): 5<br />Middle East (Bahrain): 5<br />All other supported regions: 50 | 

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-quotas.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-quotas.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-policy-generation.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed because five of the quotas above limit policy generation, the operation that these permissions allow.
- Caution: the borrowed policy uses `"Resource": "*"` as in the source; scope it down where the actions allow it.
- This page is kept separate instead of being merged into another page, because the other pages of the same batch are row-split parts of one table and cannot carry a second table.

## Related

- [README](./README.md)
- [IAM Access Analyzer policy generation](./access-analyzer-policy-generation.md)
- [IAM Access Analyzer policy generation services (part 5 of 5)](./access-analyzer-policy-generation-action-last-accessed-support-part-5.md)
