# AWS Security Token Service API (sts)

| Name | Description | Path |
|---|---|---|
| `AssumeRole` | Returns a set of temporary security credentials that you can use to access Amazon Web Services resources. | [operations-1.md](operations-1.md#assumerole) |
| `AssumeRoleWithSAML` | Returns a set of temporary security credentials for users who have been authenticated via a SAML authentication ... | [operations-1.md](operations-1.md#assumerolewithsaml) |
| `AssumeRoleWithWebIdentity` | Returns a set of temporary security credentials for users who have been authenticated in a mobile or web application ... | [operations-1.md](operations-1.md#assumerolewithwebidentity) |
| `AssumeRoot` | Returns a set of short term credentials you can use to perform privileged tasks on a member account in your ... | [operations-1.md](operations-1.md#assumeroot) |
| `DecodeAuthorizationMessage` | Decodes additional information about the authorization status of a request from an encoded message returned in response ... | [operations-1.md](operations-1.md#decodeauthorizationmessage) |
| `GetAccessKeyInfo` | Returns the account identifier for the specified access key ID. | [operations-1.md](operations-1.md#getaccesskeyinfo) |
| `GetCallerIdentity` | Returns details about the IAM user or role whose credentials are used to call the operation. | [operations-1.md](operations-1.md#getcalleridentity) |
| `GetCertificate` | Returns an X.509 SPIFFE Verifiable Identity Document (X509-SVID) for the workload identity of the calling session. | [operations-1.md](operations-1.md#getcertificate) |
| `GetDelegatedAccessToken` | Exchanges a trade-in token for temporary Amazon Web Services credentials with the permissions associated with the ... | [operations-1.md](operations-1.md#getdelegatedaccesstoken) |
| `GetFederationToken` | Returns a set of temporary security credentials (consisting of an access key ID, a secret access key, and a security ... | [operations-1.md](operations-1.md#getfederationtoken) |
| `GetScopedCredentials` | Returns a set of temporary security credentials that are scoped down from the caller's existing temporary security ... | [operations-1.md](operations-1.md#getscopedcredentials) |
| `GetSessionToken` | Returns a set of temporary credentials for an Amazon Web Services account or IAM user. | [operations-1.md](operations-1.md#getsessiontoken) |
| `GetTrustBundles` | Returns the trust bundles for a workload identity provider. | [operations-1.md](operations-1.md#gettrustbundles) |
| `GetWebIdentityToken` | Returns a signed JSON Web Token (JWT) that represents the calling Amazon Web Services identity or, if you set ... | [operations-1.md](operations-1.md#getwebidentitytoken) |
| `IssueWorkloadIdentityContext` | Issues a workload identity context for a workload that an Amazon Web Services service runs for you. | [operations-1.md](operations-1.md#issueworkloadidentitycontext) |
| Data types | Structures, unions, enums and errors referenced by the operations of `sts`. | [shapes-1.md](shapes-1.md) |
