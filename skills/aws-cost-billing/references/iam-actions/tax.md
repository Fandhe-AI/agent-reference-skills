---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_taxsettings.html
---

# AWS Tax Settings IAM actions, resources and condition keys (`tax`)

## Signature / Usage

Use `tax:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `tax` from the Service Authorization Reference.

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `tax:BatchDeleteTaxRegistration` | Grants permission to batch delete tax registration data | Write | not listed | not listed |
| `tax:BatchPutTaxRegistration` | Grants permission to batch update tax registrations | Write | not listed | not listed |
| `tax:CancelDocument` | Grants permission to cancel documents such as withholding slips | Write | not listed | not listed |
| `tax:CreateDocument` | Grants permission to upload new documents such as withholding slips | Write | not listed | not listed |
| `tax:DeleteSupplementalTaxRegistration` | Grants permission to delete supplemental tax registration data | Write | not listed | not listed |
| `tax:DeleteTaxRegistration` | Grants permission to delete tax registration data | Write | not listed | not listed |
| `tax:GetDocument` | Grants permission to retrieve documents such as withholding slips | Read | not listed | not listed |
| `tax:GetDocumentUploadUrl` | Grants permission to retrieve a generated URL to upload documents | Read | not listed | not listed |
| `tax:GetExemptions` | Grants permission to view tax exemptions data | Read | not listed | not listed |
| `tax:GetTaxInheritance` | Grants permission to view tax inheritance status | Read | not listed | not listed |
| `tax:GetTaxRegistration` | Grants permission to view tax registrations data | Read | not listed | not listed |
| `tax:GetTaxRegistrationDocument` | Grants permission to download tax registration documents | Read | not listed | not listed |
| `tax:ListDocuments` | Grants permission to view documents such as withholding slips | Read | not listed | not listed |
| `tax:ListSupplementalTaxRegistrations` | Grants permission to view supplemental tax registrations | Read | not listed | not listed |
| `tax:ListTaxRegistrations` | Grants permission to view tax registrations | Read | not listed | not listed |
| `tax:ListWithholdingEligibleInvoices` | Grants permission to view eligible withholding invoices | Read | not listed | not listed |
| `tax:PutSupplementalTaxRegistration` | Grants permission to update supplemental tax registrations data | Write | not listed | not listed |
| `tax:PutTaxInheritance` | Grants permission to set tax inheritance | Write | not listed | not listed |
| `tax:PutTaxRegistration` | Grants permission to update tax registrations data | Write | not listed | not listed |
| `tax:UpdateExemptions` | Grants permission to update tax exemptions data | Write | not listed | not listed |
| `tax:GetTaxInfoReportingDocument` | Grants permission to view/download tax documents/forms | Read | not listed | not listed |
| `tax:GetTaxInterview` | Grants permission to retrieve tax interview data | Read | not listed | not listed |
| `tax:PutTaxInterview` | Grants permission to update tax interview data | Write | not listed | not listed |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `BatchDeleteTaxRegistration` | not listed | `tax:BatchDeleteTaxRegistration` |
| `BatchGetTaxExemptions` | not listed | `tax:GetExemptions` |
| `BatchPutTaxRegistration` | not listed | `tax:BatchPutTaxRegistration` |
| `DeleteSupplementalTaxRegistration` | not listed | `tax:DeleteSupplementalTaxRegistration` |
| `DeleteTaxRegistration` | not listed | `tax:DeleteTaxRegistration` |
| `GetTaxExemptionTypes` | not listed | `tax:GetExemptions` |
| `GetTaxInheritance` | not listed | `tax:GetTaxInheritance` |
| `GetTaxRegistration` | not listed | `tax:GetTaxRegistration` |
| `GetTaxRegistrationDocument` | not listed | `tax:GetTaxRegistrationDocument` |
| `ListSupplementalTaxRegistrations` | not listed | `tax:ListSupplementalTaxRegistrations` |
| `ListTaxExemptions` | not listed | `tax:GetExemptions` |
| `ListTaxRegistrations` | not listed | `tax:ListTaxRegistrations` |
| `PutSupplementalTaxRegistration` | not listed | `tax:PutSupplementalTaxRegistration` |
| `PutTaxExemption` | not listed | `tax:UpdateExemptions` |
| `PutTaxInheritance` | not listed | `tax:PutTaxInheritance` |
| `PutTaxRegistration` | not listed | `tax:PutTaxRegistration` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_taxsettings.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- No policy example: none of the searched AWS documentation pages (2 page(s) of the service's own guide and 655 pages of the IAM User Guide, Markdown twins retrieved 2026-12-01) contains a JSON policy example whose `Action` or `NotAction` names `tax:`.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
