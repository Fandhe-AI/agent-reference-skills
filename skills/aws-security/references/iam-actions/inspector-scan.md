---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_inspector-scan.html
---

# Amazon InspectorScan IAM actions, resources and condition keys (`inspector-scan`)

## Signature / Usage

Use `inspector-scan:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `inspector-scan` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/inspector/latest/user/configure-cicd-account.html (lines 36-46 of its Markdown twin https://docs.aws.amazon.com/inspector/latest/user/configure-cicd-account.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
   {
       "Version":"2012-10-17",
       "Statement": [
           {
               "Sid": "VisualEditor0",
               "Effect": "Allow",
               "Action": "inspector-scan:ScanSbom",
               "Resource": "*"
           }
       ]
   }
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `inspector-scan:ScanSbom` | Grants permission to scan the customer provided SBOM and return vulnerabilities detected within | Read | not listed | not listed |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `ScanSbom` | not listed | `inspector-scan:ScanSbom` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_inspector-scan.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/inspector/latest/user/configure-cicd-account.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/inspector/latest/user/configure-cicd-account.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
