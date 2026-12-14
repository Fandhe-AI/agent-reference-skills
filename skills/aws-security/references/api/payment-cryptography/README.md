# Payment Cryptography Control Plane API (payment-cryptography)

| Name | Description | Path |
|---|---|---|
| `AddKeyReplicationRegions` | Adds replication Amazon Web Services Regions to an existing Amazon Web Services Payment Cryptography key, enabling the ... | [operations-1.md](operations-1.md#addkeyreplicationregions) |
| `AssociateMpaTeam` | Associates a Multi-Party Approval (MPA) team with a protected operation. | [operations-1.md](operations-1.md#associatempateam) |
| `CreateAlias` | Creates an alias, or a friendly name, for an Amazon Web Services Payment Cryptography key. | [operations-1.md](operations-1.md#createalias) |
| `CreateKey` | Creates an Amazon Web Services Payment Cryptography key, a logical representation of a cryptographic key, that is ... | [operations-1.md](operations-1.md#createkey) |
| `DeleteAlias` | Deletes the alias, but doesn't affect the underlying key. | [operations-1.md](operations-1.md#deletealias) |
| `DeleteKey` | Deletes the key material and metadata associated with Amazon Web Services Payment Cryptography key. | [operations-1.md](operations-1.md#deletekey) |
| `DeleteResourcePolicy` | Removes the resource-based policy attached to an Amazon Web Services Payment Cryptography key. | [operations-1.md](operations-1.md#deleteresourcepolicy) |
| `DisableDefaultKeyReplicationRegions` | Disables Multi-Region key replication settings for the specified Amazon Web Services Regions in your Amazon Web ... | [operations-1.md](operations-1.md#disabledefaultkeyreplicationregions) |
| `DisassociateMpaTeam` | Removes the association between a Multi-Party Approval (MPA) team and a protected operation. | [operations-1.md](operations-1.md#disassociatempateam) |
| `EnableDefaultKeyReplicationRegions` | Enables Multi-Region key replication settings for your Amazon Web Services account, causing new keys to be ... | [operations-1.md](operations-1.md#enabledefaultkeyreplicationregions) |
| `ExportKey` | Exports a key from Amazon Web Services Payment Cryptography. | [operations-1.md](operations-1.md#exportkey) |
| `GetAlias` | Gets the Amazon Web Services Payment Cryptography key associated with the alias. | [operations-1.md](operations-1.md#getalias) |
| `GetCertificateSigningRequest` | Creates a certificate signing request (CSR) from a key pair. | [operations-1.md](operations-1.md#getcertificatesigningrequest) |
| `GetDefaultKeyReplicationRegions` | Retrieves the list of Amazon Web Services Regions where Multi-Region key replication is currently enabled for your ... | [operations-1.md](operations-1.md#getdefaultkeyreplicationregions) |
| `GetKey` | Gets the key metadata for an Amazon Web Services Payment Cryptography key, including the immutable and mutable ... | [operations-1.md](operations-1.md#getkey) |
| `GetMpaTeamAssociation` | Returns the Multi-Party Approval (MPA) team association for a protected operation. | [operations-1.md](operations-1.md#getmpateamassociation) |
| `GetParametersForExport` | Gets the export token and the signing key certificate to initiate a TR-34 key export from Amazon Web Services Payment ... | [operations-1.md](operations-1.md#getparametersforexport) |
| `GetParametersForImport` | Gets the import token and the wrapping key certificate in PEM format (base64 encoded) to initiate a TR-34 ... | [operations-1.md](operations-1.md#getparametersforimport) |
| `GetPublicKeyCertificate` | Gets the public key certificate of the asymmetric key pair that exists within Amazon Web Services Payment Cryptography. | [operations-1.md](operations-1.md#getpublickeycertificate) |
| `GetResourcePolicy` | Returns the resource-based policy attached to an Amazon Web Services Payment Cryptography key. | [operations-1.md](operations-1.md#getresourcepolicy) |
| `ImportKey` | Imports symmetric keys and public key certificates in PEM format (base64 encoded) into Amazon Web Services Payment ... | [operations-1.md](operations-1.md#importkey) |
| `ListAliases` | Lists the aliases for all keys in the caller's Amazon Web Services account and Amazon Web Services Region. | [operations-1.md](operations-1.md#listaliases) |
| `ListKeys` | Lists the keys in the caller's Amazon Web Services account and Amazon Web Services Region. | [operations-1.md](operations-1.md#listkeys) |
| `ListTagsForResource` | Lists the tags for an Amazon Web Services resource. | [operations-1.md](operations-1.md#listtagsforresource) |
| `PutResourcePolicy` | Attaches or replaces a resource-based policy on an Amazon Web Services Payment Cryptography key. | [operations-1.md](operations-1.md#putresourcepolicy) |
| `RemoveKeyReplicationRegions` | Removes Replication Regions from an existing Amazon Web Services Payment Cryptography key, disabling the key's ... | [operations-1.md](operations-1.md#removekeyreplicationregions) |
| `RestoreKey` | Cancels a scheduled key deletion during the waiting period. | [operations-1.md](operations-1.md#restorekey) |
| `StartKeyUsage` | Enables an Amazon Web Services Payment Cryptography key, which makes it active for cryptographic operations within ... | [operations-1.md](operations-1.md#startkeyusage) |
| `StopKeyUsage` | Disables an Amazon Web Services Payment Cryptography key, which makes it inactive within Amazon Web Services Payment ... | [operations-1.md](operations-1.md#stopkeyusage) |
| `TagResource` | Adds or edits tags on an Amazon Web Services Payment Cryptography key. | [operations-1.md](operations-1.md#tagresource) |
| `UntagResource` | Deletes a tag from an Amazon Web Services Payment Cryptography key. | [operations-1.md](operations-1.md#untagresource) |
| `UpdateAlias` | Associates an existing Amazon Web Services Payment Cryptography alias with a different key. | [operations-1.md](operations-1.md#updatealias) |
| Data types | Structures, unions, enums and errors referenced by the operations of `payment-cryptography`. | [shapes-1.md](shapes-1.md) |
