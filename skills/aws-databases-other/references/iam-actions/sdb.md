---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_simpledb.html
---

# Amazon SimpleDB IAM actions, resources and condition keys (`sdb`)

## Signature / Usage

Use `sdb:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `sdb` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/AmazonSimpleDB/latest/DeveloperGuide/UsingIAMWithSDB.html (lines 76-84 of its Markdown twin https://docs.aws.amazon.com/AmazonSimpleDB/latest/DeveloperGuide/UsingIAMWithSDB.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
   "Version":"2012-10-17",
   "Statement":[{
      "Effect":"Allow",
      "Action":"sdb:*",
      "Resource":"arn:aws:sdb:*:111122223333:domain/test*"
      }
   ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `sdb:BatchDeleteAttributes` | Grants permission to perform multiple DeleteAttributes operations in a single call, which reduces round trips and latencies | Write | domain\* | not listed |
| `sdb:BatchPutAttributes` | Grants permission to perform multiple PutAttribute operations in a single call, which reduces round trips and latencies | Write | domain\* | not listed |
| `sdb:CreateDomain` | Grants permission to create a new domain | Write | domain\* | not listed |
| `sdb:DeleteAttributes` | Grants permission to delete one or more attributes associated with the item | Write | domain\* | not listed |
| `sdb:DeleteDomain` | Grants permission to delete a domain | Write | domain\* | not listed |
| `sdb:DomainMetadata` | Grants permission to return information about the domain, including when the domain was created, the number of items and attributes, and the size of attribute names and values | Read | domain\* | not listed |
| `sdb:GetAttributes` | Grants permission to return all of the attributes associated with the item | Read | domain\* | not listed |
| `sdb:GetExport` | Grants permission to return information for an existing domain export arn | Read | export\* | not listed |
| `sdb:ListDomains` | Grants permission to list all domains | List | not listed | not listed |
| `sdb:ListExports` | Grants permission to list all exports that were created. The results are paginated and can be filtered by domain name | List | domain | not listed |
| `sdb:PutAttributes` | Grants permission to create or replace attributes in an item | Write | domain\* | not listed |
| `sdb:Select` | Grants permission to execute a query against the items in a domain | Read | domain\* | not listed |
| `sdb:StartDomainExport` | Grants permission to initiates the export of a SimpleDB domain to an S3 bucket | Write | domain\* | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `domain` | `arn:${Partition}:sdb:${Region}:${Account}:domain/${DomainName}` | not listed |
| `export` | `arn:${Partition}:sdb:${Region}:${Account}:domain/${DomainName}/export/${ExportUUID}` | not listed |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `GetExport` | `simpledbv2` | `sdb:GetExport` |
| `ListExports` | `simpledbv2` | `sdb:ListExports` |
| `StartDomainExport` | `simpledbv2` | `sdb:StartDomainExport` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_simpledb.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/AmazonSimpleDB/latest/DeveloperGuide/UsingIAMWithSDB.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/AmazonSimpleDB/latest/DeveloperGuide/UsingIAMWithSDB.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
