---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_payment-cryptography.html
---

# AWS Payment Cryptography IAM actions, resources and condition keys (`payment-cryptography`)

## Signature / Usage

Use `payment-cryptography:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `payment-cryptography` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/payment-cryptography/latest/userguide/security_iam_id-based-policy-examples.html (lines 123-137 of its Markdown twin https://docs.aws.amazon.com/payment-cryptography/latest/userguide/security_iam_id-based-policy-examples.md, retrieved 2026-12-01, verbatim except for the placeholder braces removed as noted below: a policy example from the service's own documentation):

Adapted (not in the official docs): the Markdown twin wraps 1 placeholder value in this policy in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```json
   {
      "Version":"2012-10-17",
      "Statement": [
            {
               "Effect": "Allow",
               "Action": [
                  "payment-cryptography:VerifyCardValidationData",
                  "payment-cryptography:GenerateCardValidationData"
               ],
               "Resource": [
                  "arn:aws:payment-cryptography:us-east-2:111122223333:key/kwapwa6qaifllw2h"
               ]
            }   
      ]
   }
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `payment-cryptography:AddKeyReplicationRegions` | Grants permission to add replication regions to an existing AWS Payment Cryptography key | Write | alias\*, key\* | `payment-cryptography:RequestAlias`, `payment-cryptography:ResourceAliases`, `aws:ResourceTag/${TagKey}` |
| `payment-cryptography:AssociateMpaTeam` | Grants permission to associate an MPA approval team with a payment cryptography action | Write | approval-team\* | `aws:ResourceTag/${TagKey}` |
| `payment-cryptography:CreateAlias` | Grants permission to create a user-friendly name for a Key | Write | alias\*, key\* | `payment-cryptography:ResourceAliases`, `aws:ResourceTag/${TagKey}` |
| `payment-cryptography:CreateKey` | Grants permission to create a unique customer managed key in the caller's AWS account and region | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys`, `payment-cryptography:DeriveKeyUsage`, `payment-cryptography:KeyAlgorithm`, `payment-cryptography:KeyClass`, `payment-cryptography:KeyUsage` |
| `payment-cryptography:DecryptData` | Grants permission to decrypt ciphertext data to plaintext using symmetric, asymmetric or DUKPT data encryption key | Write | alias\*, key\* | `payment-cryptography:RequestAlias`, `payment-cryptography:ResourceAliases`, `aws:ResourceTag/${TagKey}` |
| `payment-cryptography:DeleteAlias` | Grants permission to delete the specified alias | Write | alias\* | `aws:RequestTag/${TagKey}`, `aws:TagKeys`, `payment-cryptography:ResourceAliases` |
| `payment-cryptography:DeleteKey` | Grants permission to schedule the deletion of a Key | Write | key\* | `aws:ResourceTag/${TagKey}`, `payment-cryptography:RequestAlias`, `payment-cryptography:ResourceAliases` |
| `payment-cryptography:DeleteResourcePolicy` | Grants permission to delete the resource-based policy attached to a key | Permissions management, Write | key\* | `aws:ResourceTag/${TagKey}`, `payment-cryptography:ResourceAliases` |
| `payment-cryptography:DisableDefaultKeyReplicationRegions` | Grants permission to disable default key replication regions for account-level replication | Write | not listed | not listed |
| `payment-cryptography:DisassociateMpaTeam` | Grants permission to disassociate an MPA approval team from a payment cryptography action | Write | approval-team\* | `aws:ResourceTag/${TagKey}` |
| `payment-cryptography:EnableDefaultKeyReplicationRegions` | Grants permission to enable default key replication regions for account-level replication | Write | not listed | not listed |
| `payment-cryptography:EncryptData` | Grants permission to encrypt plaintext data to ciphertext using symmetric, asymmetric or DUKPT data encryption key | Write | alias\*, key\* | `payment-cryptography:RequestAlias`, `payment-cryptography:ResourceAliases`, `aws:ResourceTag/${TagKey}` |
| `payment-cryptography:ExportKey` | Grants permission to export a key from the service | Write | key\* | `aws:ResourceTag/${TagKey}`, `payment-cryptography:CertificateAuthorityPublicKeyIdentifier`, `payment-cryptography:ExportDukptInitialKey`, `payment-cryptography:ExportKeyMaterial`, `payment-cryptography:PrivateKeyIdentifier`, `payment-cryptography:RequestAlias`, `payment-cryptography:ResourceAliases`, `payment-cryptography:SigningKeyIdentifier`, `payment-cryptography:WrappingKeyIdentifier` |
| `payment-cryptography:GenerateAs2805KekValidation` | Grants permission to generate a KekValidationRequest or a KekValidationResponse for node-to-node initialization between payment processing nodes using Australian Standard 2805 (AS2805) | Write | alias\*, key\* | `payment-cryptography:RequestAlias`, `payment-cryptography:ResourceAliases`, `aws:ResourceTag/${TagKey}` |
| `payment-cryptography:GenerateAuthRequestCryptogram` | Grants permission to generate an Authorization Request Cryptogram (ARQC) for an EMV chip payment card authorization | Write | alias\*, key\* | `payment-cryptography:RequestAlias`, `payment-cryptography:ResourceAliases`, `aws:ResourceTag/${TagKey}` |
| `payment-cryptography:GenerateCardValidationData` | Grants permission to generate card-related data using algorithms such as Card Verification Values (CVV/CVV2), Dynamic Card Verification Values (dCVV/dCVV2) or Card Security Codes (CSC) that check the validity of a magnetic stripe card | Write | alias\*, key\* | `payment-cryptography:RequestAlias`, `payment-cryptography:ResourceAliases`, `aws:ResourceTag/${TagKey}` |
| `payment-cryptography:GenerateMac` | Grants permission to generate a MAC (Message Authentication Code) cryptogram | Write | alias\*, key\* | `payment-cryptography:RequestAlias`, `payment-cryptography:ResourceAliases`, `aws:ResourceTag/${TagKey}` |
| `payment-cryptography:GenerateMacEmvPinChange` | Grants permission to generate a MAC (Message Authentication Code) cryptogram | Write | alias\*, key\* | `payment-cryptography:RequestAlias`, `payment-cryptography:ResourceAliases`, `aws:ResourceTag/${TagKey}` |
| `payment-cryptography:GeneratePinData` | Grants permission to generate pin-related data such as PIN, PIN Verification Value (PVV), PIN Block and PIN Offset during new card issuance or card re-issuance | Write | alias\*, key\* | `payment-cryptography:RequestAlias`, `payment-cryptography:ResourceAliases`, `aws:ResourceTag/${TagKey}` |
| `payment-cryptography:GetAlias` | Grants permission to return the keyArn associated with an aliasName | Read | alias\*, key\* | `aws:RequestTag/${TagKey}`, `aws:TagKeys`, `payment-cryptography:ResourceAliases`, `aws:ResourceTag/${TagKey}` |
| `payment-cryptography:GetCertificateSigningRequest` | Grants permission to return the Certificate Signing Request for a public key from a key of class PUBLIC\_KEY | Read | alias\*, key\* | `payment-cryptography:RequestAlias`, `payment-cryptography:ResourceAliases`, `aws:ResourceTag/${TagKey}` |
| `payment-cryptography:GetDefaultKeyReplicationRegions` | Grants permission to retrieve the default key replication regions configured at the account level | Read | not listed | not listed |
| `payment-cryptography:GetKey` | Grants permission to return the detailed information about the specified key | Read | key\* | `aws:ResourceTag/${TagKey}`, `payment-cryptography:RequestAlias`, `payment-cryptography:ResourceAliases` |
| `payment-cryptography:GetMpaTeamAssociation` | Grants permission to retrieve information about an MPA approval team association for a payment cryptography action | Read | approval-team\* | `aws:ResourceTag/${TagKey}` |
| `payment-cryptography:GetParametersForExport` | Grants permission to get the export token and the signing key certificate to initiate a TR-34 key export | Read | not listed | not listed |
| `payment-cryptography:GetParametersForImport` | Grants permission to get the import token and the wrapping key certificate to initiate a TR-34 key import | Read | not listed | not listed |
| `payment-cryptography:GetPublicKeyCertificate` | Grants permission to return the public key from a key of class PUBLIC\_KEY | Read | key\* | `aws:ResourceTag/${TagKey}`, `payment-cryptography:RequestAlias`, `payment-cryptography:ResourceAliases` |
| `payment-cryptography:GetResourcePolicy` | Grants permission to retrieve the resource-based policy attached to a key | Read | key\* | `aws:ResourceTag/${TagKey}`, `payment-cryptography:ResourceAliases` |
| `payment-cryptography:ImportKey` | Grants permission to imports keys and public key certificates | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys`, `payment-cryptography:CertificateAuthorityPublicKeyIdentifier`, `payment-cryptography:ImportKeyMaterial`, `payment-cryptography:PrivateKeyIdentifier`, `payment-cryptography:WrappingKeyIdentifier` |
| `payment-cryptography:ListAliases` | Grants permission to return a list of aliases created for all keys in the caller's AWS account and Region | List | not listed | not listed |
| `payment-cryptography:ListKeys` | Grants permission to return a list of keys created in the caller's AWS account and Region | List | not listed | not listed |
| `payment-cryptography:ListTagsForResource` | Grants permission to return a list of tags created in the caller's AWS account and Region | Read | key | `aws:ResourceTag/${TagKey}`, `payment-cryptography:ResourceAliases` |
| `payment-cryptography:PutResourcePolicy` | Grants permission to attach or replace a resource-based policy on a key | Permissions management, Write | key\* | `aws:ResourceTag/${TagKey}`, `payment-cryptography:ResourceAliases` |
| `payment-cryptography:ReEncryptData` | Grants permission to re-encrypt ciphertext using DUKPT, Symmetric and Asymmetric Data Encryption Keys | Write | alias\*, key\* | `payment-cryptography:RequestAlias`, `payment-cryptography:ResourceAliases`, `aws:ResourceTag/${TagKey}` |
| `payment-cryptography:RemoveKeyReplicationRegions` | Grants permission to remove replication regions from an existing AWS Payment Cryptography key | Write | alias\*, key\* | `payment-cryptography:RequestAlias`, `payment-cryptography:ResourceAliases`, `aws:ResourceTag/${TagKey}` |
| `payment-cryptography:RestoreKey` | Grants permission to cancel a scheduled key deletion if at any point during the waiting period a Key needs to be revived | Write | key\* | `aws:ResourceTag/${TagKey}`, `payment-cryptography:RequestAlias`, `payment-cryptography:ResourceAliases` |
| `payment-cryptography:StartKeyUsage` | Grants permission to enable a disabled Key | Write | key\* | `aws:ResourceTag/${TagKey}`, `payment-cryptography:RequestAlias`, `payment-cryptography:ResourceAliases` |
| `payment-cryptography:StopKeyUsage` | Grants permission to disable an enabled Key | Write | key\* | `aws:ResourceTag/${TagKey}`, `payment-cryptography:RequestAlias`, `payment-cryptography:ResourceAliases` |
| `payment-cryptography:TagResource` | Grants permission to add or overwrites one or more tags for the specified resource | Tagging, Write | key\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `payment-cryptography:ResourceAliases` |
| `payment-cryptography:TranslateKeyMaterial` | Grants permission to translate wrapping key type for a wrapped key | Write | alias\*, key\* | `payment-cryptography:RequestAlias`, `payment-cryptography:ResourceAliases`, `aws:ResourceTag/${TagKey}` |
| `payment-cryptography:TranslatePinData` | Grants permission to translate encrypted PIN block from and to ISO 9564 formats 0,1,3,4 | Write | alias\*, key\* | `payment-cryptography:RequestAlias`, `payment-cryptography:ResourceAliases`, `aws:ResourceTag/${TagKey}` |
| `payment-cryptography:UntagResource` | Grants permission to remove the specified tag or tags from the specified resource | Tagging, Write | key\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `payment-cryptography:ResourceAliases` |
| `payment-cryptography:UpdateAlias` | Grants permission to change the key to which an alias is assigned, or unassign it from its current key | Write | alias\*, key\* | `aws:RequestTag/${TagKey}`, `aws:TagKeys`, `payment-cryptography:ResourceAliases`, `aws:ResourceTag/${TagKey}` |
| `payment-cryptography:VerifyAuthRequestCryptogram` | Grants permission to verify Authorization Request Cryptogram (ARQC) for a EMV chip payment card authorization | Write | alias\*, key\* | `payment-cryptography:RequestAlias`, `payment-cryptography:ResourceAliases`, `aws:ResourceTag/${TagKey}` |
| `payment-cryptography:VerifyCardValidationData` | Grants permission to verify card-related validation data using algorithms such as Card Verification Values (CVV/CVV2), Dynamic Card Verification Values (dCVV/dCVV2) and Card Security Codes (CSC) | Write | alias\*, key\* | `payment-cryptography:RequestAlias`, `payment-cryptography:ResourceAliases`, `aws:ResourceTag/${TagKey}` |
| `payment-cryptography:VerifyMac` | Grants permission to verify MAC (Message Authentication Code) of input data against a provided MAC | Write | alias\*, key\* | `payment-cryptography:RequestAlias`, `payment-cryptography:ResourceAliases`, `aws:ResourceTag/${TagKey}` |
| `payment-cryptography:VerifyPinData` | Grants permission to verify pin-related data such as PIN and PIN Offset using algorithms including VISA PVV and IBM3624 | Write | alias\*, key\* | `payment-cryptography:RequestAlias`, `payment-cryptography:ResourceAliases`, `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `alias` | `arn:${Partition}:payment-cryptography:${Region}:${Account}:alias/${Alias}` | `payment-cryptography:ResourceAliases` |
| `approval-team` | `arn:${Partition}:mpa:${Region}:${Account}:approval-team/${ApprovalTeamId}` | `aws:ResourceTag/${TagKey}` |
| `key` | `arn:${Partition}:payment-cryptography:${Region}:${Account}:key/${KeyId}` | `aws:ResourceTag/${TagKey}`, `payment-cryptography:ResourceAliases` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by both the key and value of the tag in the request for the specified operation | String |
| `aws:ResourceTag/${TagKey}` | Filters access by tags assigned to a key for the specified operation | String |
| `aws:TagKeys` | Filters access by the tag keys in the request for the specified operation | ArrayOfString |
| `payment-cryptography:CertificateAuthorityPublicKeyIdentifier` | Filters access by the CertificateAuthorityPublicKeyIdentifier specified in the request or the ImportKey, and ExportKey operations | String |
| `payment-cryptography:DeriveKeyUsage` | Filters access by the DeriveKeyUsage specified in the request for the CreateKey operation | String |
| `payment-cryptography:ExportDukptInitialKey` | Filters access by whether the request is to export a DUKPT initial key for the ExportKey operation | Bool |
| `payment-cryptography:ExportKeyMaterial` | Filters access by the type of key material being exported [Tr34KeyBlock, Tr31KeyBlock, DiffieHellmanTr31KeyBlock, As2805KeyCryptogram, KeyCryptogram] for the ExportKey operation | String |
| `payment-cryptography:ImportKeyMaterial` | Filters access by the type of key material being imported [RootCertificatePublicKey, TrustedCertificatePublicKey, Tr34KeyBlock, Tr31KeyBlock, DiffieHellmanTr31KeyBlock, As2805KeyCryptogram, KeyCryptogram] for the ImportKey operation | String |
| `payment-cryptography:KeyAlgorithm` | Filters access by KeyAlgorithm specified in the request for the CreateKey operation | String |
| `payment-cryptography:KeyClass` | Filters access by KeyClass specified in the request for the CreateKey operation | String |
| `payment-cryptography:KeyUsage` | Filters access by KeyUsage specified in the request or associated with a key for the CreateKey operation | String |
| `payment-cryptography:PrivateKeyIdentifier` | Filters access by the PrivateKeyIdentifier specified in the request for the ImportKey and ExportKey operations | String |
| `payment-cryptography:RequestAlias` | Filters access by aliases in the request for the specified operation | String |
| `payment-cryptography:ResourceAliases` | Filters access by aliases associated with a key for the specified operation | ArrayOfString |
| `payment-cryptography:SigningKeyIdentifier` | Filters access by the SigningKeyIdentifier specified in the request for the ExportKey operation | String |
| `payment-cryptography:WrappingKeyIdentifier` | Filters access by the WrappingKeyIdentifier specified in the request for the ImportKey, and ExportKey operations | String |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AddKeyReplicationRegions` | `payment-cryptography` | `payment-cryptography:AddKeyReplicationRegions` |
| `AssociateMpaTeam` | `payment-cryptography` | `payment-cryptography:AssociateMpaTeam` |
| `CreateAlias` | `payment-cryptography` | `payment-cryptography:CreateAlias` |
| `CreateKey` | `payment-cryptography` | `payment-cryptography:CreateKey`, `payment-cryptography:TagResource` |
| `DeleteAlias` | `payment-cryptography` | `payment-cryptography:DeleteAlias` |
| `DeleteKey` | `payment-cryptography` | `payment-cryptography:DeleteKey` |
| `DeleteResourcePolicy` | `payment-cryptography` | `payment-cryptography:DeleteResourcePolicy` |
| `DisableDefaultKeyReplicationRegions` | `payment-cryptography` | `payment-cryptography:DisableDefaultKeyReplicationRegions` |
| `DisassociateMpaTeam` | `payment-cryptography` | `payment-cryptography:DisassociateMpaTeam` |
| `EnableDefaultKeyReplicationRegions` | `payment-cryptography` | `payment-cryptography:EnableDefaultKeyReplicationRegions` |
| `ExportKey` | `payment-cryptography` | `payment-cryptography:ExportKey` |
| `GetAlias` | `payment-cryptography` | `payment-cryptography:GetAlias` |
| `GetCertificateSigningRequest` | `payment-cryptography` | `payment-cryptography:GetCertificateSigningRequest` |
| `GetDefaultKeyReplicationRegions` | `payment-cryptography` | `payment-cryptography:GetDefaultKeyReplicationRegions` |
| `GetKey` | `payment-cryptography` | `payment-cryptography:GetKey` |
| `GetMpaTeamAssociation` | `payment-cryptography` | `payment-cryptography:GetMpaTeamAssociation` |
| `GetParametersForExport` | `payment-cryptography` | `payment-cryptography:GetParametersForExport` |
| `GetParametersForImport` | `payment-cryptography` | `payment-cryptography:GetParametersForImport` |
| `GetPublicKeyCertificate` | `payment-cryptography` | `payment-cryptography:GetPublicKeyCertificate` |
| `GetResourcePolicy` | `payment-cryptography` | `payment-cryptography:GetResourcePolicy` |
| `ImportKey` | `payment-cryptography` | `payment-cryptography:ImportKey`, `payment-cryptography:TagResource` |
| `ListAliases` | `payment-cryptography` | `payment-cryptography:ListAliases` |
| `ListKeys` | `payment-cryptography` | `payment-cryptography:ListKeys` |
| `ListTagsForResource` | `payment-cryptography` | `payment-cryptography:ListTagsForResource` |
| `PutResourcePolicy` | `payment-cryptography` | `payment-cryptography:PutResourcePolicy` |
| `RemoveKeyReplicationRegions` | `payment-cryptography` | `payment-cryptography:RemoveKeyReplicationRegions` |
| `RestoreKey` | `payment-cryptography` | `payment-cryptography:RestoreKey` |
| `StartKeyUsage` | `payment-cryptography` | `payment-cryptography:StartKeyUsage` |
| `StopKeyUsage` | `payment-cryptography` | `payment-cryptography:StopKeyUsage` |
| `TagResource` | `payment-cryptography` | `payment-cryptography:TagResource` |
| `UntagResource` | `payment-cryptography` | `payment-cryptography:UntagResource` |
| `UpdateAlias` | `payment-cryptography` | `payment-cryptography:UpdateAlias` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_payment-cryptography.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/payment-cryptography/latest/userguide/security_iam_id-based-policy-examples.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/payment-cryptography/latest/userguide/security_iam_id-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 123-137 the Markdown twin wraps 1 placeholder value of the policy example in double curly braces (for example `{{111122223333}}`); only the braces were removed, leaving the values unchanged.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.
- API operations without an entry: the "API operations defined by" section of the reference has 32 entries for this prefix (the rows of "API operations and the actions they authorize"). For 15 further operations of the service API, the actions table links a same-named action to the operation's API Reference page; the section has no entry for them, so they have no row here. The API reference pages generated from the service models show those actions on the operation's `IAM actions` line.

## Related

- [README](README.md)
