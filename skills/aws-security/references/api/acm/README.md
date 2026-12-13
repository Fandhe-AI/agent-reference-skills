# AWS Certificate Manager API (acm)

| Name | Description | Path |
|---|---|---|
| `AddTagsToCertificate` | Adds one or more tags to an ACM certificate. | [operations-1.md](operations-1.md#addtagstocertificate) |
| `CreateAcmeDomainValidation` | Creates a domain validation for an ACME endpoint. | [operations-1.md](operations-1.md#createacmedomainvalidation) |
| `CreateAcmeEndpoint` | Creates an ACME endpoint, which is a managed ACME server with a unique endpoint URL. | [operations-1.md](operations-1.md#createacmeendpoint) |
| `CreateAcmeExternalAccountBinding` | Creates an external account binding (EAB) for an ACME endpoint. | [operations-1.md](operations-1.md#createacmeexternalaccountbinding) |
| `DeleteAcmeDomainValidation` | Deletes a domain validation. | [operations-1.md](operations-1.md#deleteacmedomainvalidation) |
| `DeleteAcmeEndpoint` | Deletes an ACME endpoint. | [operations-1.md](operations-1.md#deleteacmeendpoint) |
| `DeleteAcmeExternalAccountBinding` | Deletes an external account binding. | [operations-1.md](operations-1.md#deleteacmeexternalaccountbinding) |
| `DeleteCertificate` | Deletes a certificate and its associated private key. | [operations-1.md](operations-1.md#deletecertificate) |
| `DeleteMemberCertificate` | Deletes an AWS Certificate Manager (ACM) certificate in a member account of the caller's organization. | [operations-1.md](operations-1.md#deletemembercertificate) |
| `DeleteMemberCertificateAuthority` | Deletes a private certificate authority (CA) in a member account of the caller's organization. | [operations-1.md](operations-1.md#deletemembercertificateauthority) |
| `DescribeAcmeAccount` | Returns detailed metadata about the specified ACME account, including its status, public key thumbprint, and associated ... | [operations-1.md](operations-1.md#describeacmeaccount) |
| `DescribeAcmeDomainValidation` | Returns detailed metadata about the specified domain validation, including its status, domain scope, and DNS resource ... | [operations-1.md](operations-1.md#describeacmedomainvalidation) |
| `DescribeAcmeEndpoint` | Returns detailed metadata about the specified ACME endpoint, including its status, URL, authorization behavior, and ... | [operations-1.md](operations-1.md#describeacmeendpoint) |
| `DescribeAcmeExternalAccountBinding` | Returns detailed metadata about the specified external account binding, including the associated IAM role, expiration ... | [operations-1.md](operations-1.md#describeacmeexternalaccountbinding) |
| `DescribeCertificate` | Returns detailed metadata about the specified ACM certificate. | [operations-1.md](operations-1.md#describecertificate) |
| `ExportCertificate` | Exports a private certificate issued by a private certificate authority (CA) or a public certificate for use anywhere. | [operations-1.md](operations-1.md#exportcertificate) |
| `GetAccountConfiguration` | Returns the account configuration options associated with an Amazon Web Services account. | [operations-1.md](operations-1.md#getaccountconfiguration) |
| `GetAcmeExternalAccountBindingCredentials` | Retrieves the key ID and MAC key credentials for an external account binding. | [operations-1.md](operations-1.md#getacmeexternalaccountbindingcredentials) |
| `GetCertificate` | Retrieves a certificate and its certificate chain. | [operations-1.md](operations-1.md#getcertificate) |
| `GetInventoryConfiguration` | Returns the organization's configuration for Certificate inventory for organizations. | [operations-1.md](operations-1.md#getinventoryconfiguration) |
| `GetInventoryInsights` | Returns certificate counts from Certificate inventory for organizations, broken down by the requested aggregates. | [operations-1.md](operations-1.md#getinventoryinsights) |
| `ImportCertificate` | Imports a certificate into Certificate Manager (ACM) to use with services that are integrated with ACM. | [operations-1.md](operations-1.md#importcertificate) |
| `ListAcmeAccounts` | Retrieves a list of ACME accounts registered with the specified ACME endpoint. | [operations-1.md](operations-1.md#listacmeaccounts) |
| `ListAcmeDomainValidations` | Retrieves a list of domain validations for the specified ACME endpoint. | [operations-1.md](operations-1.md#listacmedomainvalidations) |
| `ListAcmeEndpoints` | Retrieves a list of ACME endpoints in your account. | [operations-1.md](operations-1.md#listacmeendpoints) |
| `ListAcmeExternalAccountBindings` | Retrieves a list of external account bindings for the specified ACME endpoint. | [operations-1.md](operations-1.md#listacmeexternalaccountbindings) |
| `ListCertificateDomainValidations` | Returns per-domain validation summaries for an ACM certificate. | [operations-1.md](operations-1.md#listcertificatedomainvalidations) |
| `ListCertificates` | Retrieves a list of certificate ARNs and domain names. | [operations-1.md](operations-1.md#listcertificates) |
| `ListInventoryFindings` | Lists the open findings for one certificate. | [operations-1.md](operations-1.md#listinventoryfindings) |
| `ListInventoryRelatedResources` | Lists the resources that one certificate maps to: AWS Certificate Manager certificates, AWS Private Certificate ... | [operations-1.md](operations-1.md#listinventoryrelatedresources) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `acm`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `acm`. | [shapes-2.md](shapes-2.md) |
