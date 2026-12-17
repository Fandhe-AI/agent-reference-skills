---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_invoicing.html
---

# AWS Invoicing Service IAM actions, resources and condition keys (`invoicing`)

## Signature / Usage

Use `invoicing:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `invoicing` from the Service Authorization Reference.

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `invoicing:BatchGetInvoiceProfile` | Grants permission to get invoice profile details for an account in your organization | Read | not listed | not listed |
| `invoicing:CreateInvoiceUnit` | Grants permission to create an invoice unit for your organization | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `invoicing:CreateProcurementPortalPreference` | Grants permission to create a procurement portal preference | Write | not listed | `aws:ResourceTag/${TagKey}` |
| `invoicing:DeleteInvoiceUnit` | Grants permission to update an invoice unit for your organization | Write | invoice-unit\* | `aws:ResourceTag/${TagKey}` |
| `invoicing:DeleteProcurementPortalPreference` | Grants permission to delete a procurement portal preference | Write | not listed | `aws:ResourceTag/${TagKey}` |
| `invoicing:GetInvoicePDF` | Grants permission to get downloadable Invoice document pre-signed URL with supplemental documents | Read | not listed | not listed |
| `invoicing:GetInvoiceUnit` | Grants permission to get invoice units for your organization | Read | invoice-unit\* | `aws:ResourceTag/${TagKey}` |
| `invoicing:GetProcurementPortalPreference` | Grants permission to get a procurement portal preference | Read | not listed | not listed |
| `invoicing:ListInvoiceSummaries` | Grants permission to get Invoice summary information for your account or linked account | Read | not listed | not listed |
| `invoicing:ListInvoiceUnits` | Grants permission to list invoice units for your organization | List | not listed | not listed |
| `invoicing:ListProcurementPortalPreferences` | Grants permission to list procurement portal preferences for an account | List | not listed | not listed |
| `invoicing:ListProcurementPortalSuppliers` | Grants permission to list suppliers for a procurement portal | List | not listed | not listed |
| `invoicing:ListProcurementPortals` | Grants permission to list procurement portals for an account | List | not listed | not listed |
| `invoicing:ListTagsForResource` | Grants permission to list tags for a resource | Read | invoice-unit\*, procurement-portal-preference\* | `aws:ResourceTag/${TagKey}` |
| `invoicing:PutProcurementPortalPreference` | Grants permission to update a procurement portal preference | Write | not listed | `aws:ResourceTag/${TagKey}` |
| `invoicing:SendProcurementPortalValidation` | Grants permission to send a one-time passcode (OTP) to validate a procurement portal preference | Write | not listed | `aws:ResourceTag/${TagKey}` |
| `invoicing:TagResource` | Grants permission to tag a resource | Tagging, Write | invoice-unit\*, procurement-portal-preference\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `invoicing:UntagResource` | Grants permission to untag a resource | Tagging, Write | invoice-unit\*, procurement-portal-preference\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `invoicing:UpdateInvoiceUnit` | Grants permission to update an invoice unit for your organization | Write | invoice-unit\* | `aws:ResourceTag/${TagKey}` |
| `invoicing:UpdateProcurementPortalPreferenceStatus` | Grants permission to update the status for a procurement portal preference | Write | not listed | `aws:ResourceTag/${TagKey}` |
| `invoicing:VerifyProcurementPortalValidation` | Grants permission to verify the one-time passcode (OTP) to validate a procurement portal preference | Write | not listed | `aws:ResourceTag/${TagKey}` |
| `invoicing:GetInvoiceCorrection` | Grants permission to get Invoice Correction | Read | not listed | not listed |
| `invoicing:GetInvoiceEmailDeliveryPreferences` | Grants permission to get Invoice Email Delivery Preferences | Read | not listed | not listed |
| `invoicing:ListInvoiceCorrections` | Grants permission to list Invoice Corrections | List | not listed | not listed |
| `invoicing:PutInvoiceEmailDeliveryPreferences` | Grants permission to put Invoice Email Delivery Preferences | Write | not listed | not listed |
| `invoicing:StartInvoiceCorrection` | Grants permission to start Invoice Correction | Write | not listed | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `invoice-unit` | `arn:${Partition}:invoicing::${Account}:invoice-unit/${Identifier}` | `aws:ResourceTag/${TagKey}` |
| `procurement-portal-preference` | `arn:${Partition}:invoicing::${Account}:procurement-portal-preference/${Identifier}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by allowed set of values for each of the tags | String |
| `aws:ResourceTag/${TagKey}` | Filters access by tag-value associated with the resource | String |
| `aws:TagKeys` | Filters access by presence of mandatory tags in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `BatchGetInvoiceProfile` | not listed | `invoicing:BatchGetInvoiceProfile` |
| `CreateInvoiceUnit` | not listed | `invoicing:CreateInvoiceUnit`, `invoicing:TagResource` |
| `CreateProcurementPortalPreference` | not listed | `invoicing:CreateProcurementPortalPreference`, `invoicing:TagResource` |
| `DeleteInvoiceUnit` | not listed | `invoicing:DeleteInvoiceUnit` |
| `DeleteProcurementPortalPreference` | not listed | `invoicing:DeleteProcurementPortalPreference` |
| `GetInvoicePDF` | not listed | `invoicing:GetInvoicePDF`, `aws-portal:ViewBilling` |
| `GetInvoiceUnit` | not listed | `invoicing:GetInvoiceUnit` |
| `GetProcurementPortalPreference` | not listed | `invoicing:GetProcurementPortalPreference` |
| `ListInvoiceSummaries` | not listed | `invoicing:ListInvoiceSummaries`, `aws-portal:ViewBilling` |
| `ListInvoiceUnits` | not listed | `invoicing:ListInvoiceUnits` |
| `ListProcurementPortalPreferences` | not listed | `invoicing:ListProcurementPortalPreferences` |
| `ListProcurementPortalSuppliers` | not listed | `invoicing:ListProcurementPortalSuppliers` |
| `ListProcurementPortals` | not listed | `invoicing:ListProcurementPortals` |
| `ListTagsForResource` | not listed | `invoicing:ListTagsForResource` |
| `PutProcurementPortalPreference` | not listed | `invoicing:PutProcurementPortalPreference` |
| `SendProcurementPortalValidation` | not listed | `invoicing:SendProcurementPortalValidation` |
| `TagResource` | not listed | `invoicing:TagResource` |
| `UntagResource` | not listed | `invoicing:UntagResource` |
| `UpdateInvoiceUnit` | not listed | `invoicing:UpdateInvoiceUnit` |
| `UpdateProcurementPortalPreferenceStatus` | not listed | `invoicing:UpdateProcurementPortalPreferenceStatus` |
| `VerifyProcurementPortalValidation` | not listed | `invoicing:VerifyProcurementPortalValidation` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_invoicing.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- No policy example: none of the searched AWS documentation pages (2 page(s) of the service's own guide and 655 pages of the IAM User Guide, Markdown twins retrieved 2026-12-01) contains a JSON policy example whose `Action` or `NotAction` names `invoicing:`.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
