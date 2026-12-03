---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_create_saml_assertions.html
---

# Configure SAML assertions for the authentication response

## Signature / Usage

After you have verified a user's identity in your organization, the external identity provider (IdP) sends an authentication response to the AWS sign-in endpoint URL. This response is a POST request that includes a SAML token that adheres to the [HTTP POST Binding for SAML 2.0](http://docs.oasis-open.org/security/saml/v2.0/saml-bindings-2.0-os.pdf) standard and that contains the following elements, or *claims*. You configure these claims in your SAML-compatible IdP. Refer to the documentation for your IdP for instructions on how to enter these claims.

When the IdP sends the response containing the claims to AWS, many of the incoming claims map to AWS context keys. These context keys can be checked in IAM policies using the `Condition` element. A listing of the available mappings follows in the section [Mapping SAML attributes to AWS trust policy context keys](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_create_saml_assertions.html#saml-attribute-mapping).

### `Subject` and `NameID`

The response must include exactly one `SubjectConfirmation` element with a `SubjectConfirmationData` element that includes both the `NotOnOrAfter` attribute and a `Recipient` attribute. The Recipient attribute must include a value that matches the AWS sign-in endpoint URL. Your IdP may use the term `ACS`, `Recipient`, or `Target` to refer to this attribute.

If SAML encryption is required, the sign-in URL must include the unique identifier AWS assigns to your SAML provider, which you can find on the Identity provider detail page. The following example shows the sign-in URL format with the optional `region-code`.

 `https://{{region-code}}.signin.aws.amazon.com/saml` 

In the following example, the sign-in URL includes a unique identifier, which requires /acs/ be appended to the sign-in path.

 `https://{{region-code}}.signin.aws.amazon.com/saml/acs/{{IdP-ID}}` 

For a list of possible {{region-code}} values, see the **Region** column in [AWS Sign-In endpoints](https://docs.aws.amazon.com/general/latest/gr/signin-service.html). For the AWS value, you can also use the global sign-in endpoint `https://signin.aws.amazon.com/saml`.

`NameID` elements can have the value persistent, transient, or consist of the full Format URI as provided by the IdP solution. A value of persistent indicates that the value in `NameID` is the same for a user between sessions. If the value is transient, the user has a different `NameID` value for each session. Single sign-on interactions support the following types of identifiers:
- `urn:oasis:names:tc:SAML:2.0:nameid-format:persistent`
- `urn:oasis:names:tc:SAML:2.0:nameid-format:transient`
- `urn:oasis:names:tc:SAML:1.1:nameid-format:emailAddress`
- `urn:oasis:names:tc:SAML:1.1:nameid-format:unspecified`
- `urn:oasis:names:tc:SAML:1.1:nameid-format:X509SubjectName`
- `urn:oasis:names:tc:SAML:1.1:nameid-format:WindowsDomainQualifiedName`
- `urn:oasis:names:tc:SAML:2.0:nameid-format:kerberos`
- `urn:oasis:names:tc:SAML:2.0:nameid-format:entity`

The following excerpt shows an example. Substitute your own values for the marked ones.

Adapted (not in the official docs): `/acs/` was added to the `Recipient` URL that includes the unique identifier.

```xml
<Subject>
  <NameID Format="urn:oasis:names:tc:SAML:2.0:nameid-format:persistent">{{_cbb88bf52c2510eabe00c1642d4643f41430fe25e3}}</NameID>
  <SubjectConfirmation Method="urn:oasis:names:tc:SAML:2.0:cm:bearer">
    <SubjectConfirmationData NotOnOrAfter="{{2013-11-05T02:06:42.876Z}}" Recipient="https://{{region-code}}.signin.aws.amazon.com/saml/acs/{{SAMLSP4SHN3UIS2D558H46}}"/>
  </SubjectConfirmation>
</Subject>
```

> [!IMPORTANT]
> The `saml:aud` context key comes from the SAML *recipient* attribute because it is the SAML equivalent to the OIDC audience field, for example, `accounts.google.com:aud`.

### `PrincipalTag` SAML attribute

(Optional) You can use an `Attribute` element with the `Name` attribute set to `https://aws.amazon.com/SAML/Attributes/PrincipalTag:{{{TagKey}}}`. This element allows you to pass attributes as session tags in the SAML assertion. For more information about session tags, see [Pass session tags in AWS STS](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_session-tags.html).

To pass attributes as session tags, include the `AttributeValue` element that specifies the value of the tag. For example, to pass the tag key-value pairs `Project` = `Marketing` and `CostCenter` = `12345`, use the following attribute. Include a separate `Attribute` element for each tag.

```xml
<Attribute Name="https://aws.amazon.com/SAML/Attributes/PrincipalTag:Project">
  <AttributeValue>Marketing</AttributeValue>
</Attribute>
<Attribute Name="https://aws.amazon.com/SAML/Attributes/PrincipalTag:CostCenter">
  <AttributeValue>12345</AttributeValue>
</Attribute>
```

To set the tags above as transitive, include another `Attribute` element with the `Name` attribute set to `https://aws.amazon.com/SAML/Attributes/TransitiveTagKeys`. This is an optional multivalued attribute that sets your session tags as transitive. Transitive tags persist when you use the SAML session to assume another role in AWS. This is known as [role chaining](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles.html#iam-term-role-chaining). For example, to set both the `Principal` and `CostCenter` tags as transitive, use the following attribute to specify the keys.

```xml
<Attribute Name="https://aws.amazon.com/SAML/Attributes/TransitiveTagKeys">
  <AttributeValue>Project</AttributeValue>
  <AttributeValue>CostCenter</AttributeValue>
</Attribute>
```

### `Role` SAML attribute

You can use an `Attribute` element with the `Name` attribute set to `https://aws.amazon.com/SAML/Attributes/Role`. This element contains one or more `AttributeValue` elements that list the IAM identity provider and role to which the user is mapped by your IdP. The IAM role and IAM identity provider are specified as a comma-delimited pair of ARNs in the same format as the `RoleArn` and `PrincipalArn` parameters that are passed to [AssumeRoleWithSAML](https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRoleWithSAML.html). This element must contain at least one role-provider pair (`AttributeValue` element), and can contain multiple pairs. If the element contains multiple pairs, then the user is asked to choose which role to assume when they use WebSSO to sign in to the AWS Management Console.

> [!IMPORTANT]
> The value of the `Name` attribute in the `Attribute` tag is case-sensitive. It must be set to `https://aws.amazon.com/SAML/Attributes/Role` exactly.

```xml
<Attribute Name="https://aws.amazon.com/SAML/Attributes/Role">
  <AttributeValue>arn:aws:iam::{{account-number}}:role/{{role-name1}},arn:aws:iam::{{account-number}}:saml-provider/{{provider-name}}</AttributeValue>
  <AttributeValue>arn:aws:iam::{{account-number}}:role/{{role-name2}},arn:aws:iam::{{account-number}}:saml-provider/{{provider-name}}</AttributeValue>
  <AttributeValue>arn:aws:iam::{{account-number}}:role/{{role-name3}},arn:aws:iam::{{account-number}}:saml-provider/{{provider-name}}</AttributeValue>
</Attribute>
```

### `RoleSessionName` SAML attribute

You can use an `Attribute` element with the `Name` attribute set to `https://aws.amazon.com/SAML/Attributes/RoleSessionName`. This element contains one `AttributeValue` element that provides an identifier for the temporary credentials that are issued when the role is assumed. You can use this to associate the temporary credentials with the user who is using your application. This element is used to display user information in the AWS Management Console. The value in the `AttributeValue` element must be between 2 and 64 characters long, can contain only alphanumeric characters, underscores, and the following characters: **. , \+ = @ -** (hyphen). It cannot contain spaces. The value is typically a user ID (`john`) or an email address (`johndoe@example.com`). It should not be a value that includes a space, like a user's display name (`John Doe`).

> [!IMPORTANT]
> The value of the `Name` attribute in the `Attribute` tag is case-sensitive. It must be set to `https://aws.amazon.com/SAML/Attributes/RoleSessionName` exactly.

```xml
<Attribute Name="https://aws.amazon.com/SAML/Attributes/RoleSessionName">
  <AttributeValue>{{user-id-name}}</AttributeValue>
</Attribute>
```

### `SessionDuration` SAML attribute

(Optional) You can use an `Attribute` element with the `Name` attribute set to `https://aws.amazon.com/SAML/Attributes/SessionDuration`. This element contains one `AttributeValue` element that specifies how long the user can access the AWS Management Console before having to request new temporary credentials. The value is an integer representing the number of seconds for the session. The value can range from 900 seconds (15 minutes) to 43200 seconds (12 hours). If this attribute is not present, then the credential last for one hour (the default value of the `DurationSeconds` parameter of the `AssumeRoleWithSAML` API).

To use this attribute, you must configure the SAML provider to provide single sign-on access to the AWS Management Console through the console sign-in web endpoint at `https://{{region-code}}.signin.aws.amazon.com/saml`. For a list of possible {{region-code}} values, see the **Region** column in [AWS Sign-In endpoints](https://docs.aws.amazon.com/general/latest/gr/signin-service.html). You can optionally use the following URL: `https://signin.aws.amazon.com/saml`. Note that this attribute extends sessions only to the AWS Management Console. It cannot extend the lifetime of other credentials. However, if it is present in an `AssumeRoleWithSAML` API call, it can be used to *shorten* the duration of the session. The default lifetime of the credentials returned by the call is 60 minutes. 

Note, too, that if a `SessionNotOnOrAfter` attribute is also defined, then the ***lesser*** value of the two attributes, `SessionDuration` or `SessionNotOnOrAfter`, establishes the maximum duration of the console session.

When you enable console sessions with an extended duration the risk of compromise of the credentials rises. To help you mitigate this risk, you can immediately disable the active console sessions for any role by choosing **Revoke Sessions** on the **Role Summary** page in the IAM console. For more information, see [Revoke IAM role temporary security credentials](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_revoke-sessions.html). 

> [!IMPORTANT]
> The value of the `Name` attribute in the `Attribute` tag is case-sensitive. It must be set to `https://aws.amazon.com/SAML/Attributes/SessionDuration` exactly.

```xml
<Attribute Name="https://aws.amazon.com/SAML/Attributes/SessionDuration">
  <AttributeValue>1800</AttributeValue>
</Attribute>
```

### `SourceIdentity` SAML attribute

(Optional) You can use an `Attribute` element with the `Name` attribute set to `https://aws.amazon.com/SAML/Attributes/SourceIdentity`. This element contains one `AttributeValue` element that provides an identifier for the person or application that is using an IAM role. The value for source identity persists when you use the SAML session to assume another role in AWS known as [role chaining](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles.html#iam-term-role-chaining). The value for source identity is present in the request for every action taken during the role session. The value that is set cannot be changed during the role session. Administrators can then use AWS CloudTrail logs to monitor and audit the source identity information to determine who performed actions with shared roles.

The value in the `AttributeValue` element must be between 2 and 256 characters long, can contain only alphanumeric characters, underscores, and the following characters: **. , \+ = @ -** (hyphen). It cannot contain spaces. The value is typically an attribute that is associated with the user such as a user id (`john`) or an email address (`johndoe@example.com`). It should not be a value that includes a space, like a user's display name (`John Doe`). For more information about using source identity, see [Monitor and control actions taken with assumed roles](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_control-access_monitor.html).

> [!IMPORTANT]
> If your SAML assertion is configured to use the [`SourceIdentity`](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_create_saml_assertions.html#saml_sourceidentity) attribute, then your role trust policy must also include the `sts:SetSourceIdentity` action, otherwise the assume role operation will fail. For more information about using source identity, see [Monitor and control actions taken with assumed roles](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_control-access_monitor.html).

To pass a source identity attribute, include the `AttributeValue` element that specifies the value of the source identity. For example, to pass the source identity `Diego` use the following attribute.

Adapted (not in the official docs): the closing `</Attribute>` tag was added.

```xml
<Attribute Name="https://aws.amazon.com/SAML/Attributes/SourceIdentity">
  <AttributeValue>Diego</AttributeValue>
</Attribute>
```

### Mapping SAML attributes to AWS trust policy context keys

The tables in this section list commonly used SAML attributes and how they map to trust policy condition context keys in AWS. You can use these keys to control access to a role. To do that, compare the keys to the values that are included in the assertions that accompany a SAML access request.

> [!IMPORTANT]
> These keys are available only in IAM trust policies (policies that determine who can assume a role) and are not applicable to permissions policies.

In the eduPerson and eduOrg attributes table, values are typed either as strings or as lists of strings. For string values, you can test these values in IAM trust policies using `StringEquals` or `StringLike` conditions. For values that contain a list of strings, you can use the `ForAnyValue` and `ForAllValues` [policy set operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-single-vs-multi-valued-context-keys.html#reference_policies_condition-multi-valued-context-keys) to test the values in trust policies.

> [!NOTE]
> You should include only one claim per AWS context key. If you include more than one, only one claim will be mapped.

The following table shows eduPerson and eduOrg attributes.

The following table shows Active Directory attributes.

The following table shows X.500 attributes.

## Options / Props

### eduPerson and eduOrg attributes

| eduPerson or eduOrg attribute (`Name` key) | Maps to this AWS context key (`FriendlyName` key) | Type | 
| --- | --- | --- | 
|  `urn:oid:1.3.6.1.4.1.5923.1.1.1.1`  |  `eduPersonAffiliation`  | List of strings | 
|  `urn:oid:1.3.6.1.4.1.5923.1.1.1.2`  |  `eduPersonNickname`  | List of strings | 
|  `urn:oid:1.3.6.1.4.1.5923.1.1.1.3`  |  `eduPersonOrgDN`  | String | 
|  `urn:oid:1.3.6.1.4.1.5923.1.1.1.4`  |  `eduPersonOrgUnitDN`  | List of strings | 
|  `urn:oid:1.3.6.1.4.1.5923.1.1.1.5`  |  `eduPersonPrimaryAffiliation`  | String | 
|  `urn:oid:1.3.6.1.4.1.5923.1.1.1.6`  |  `eduPersonPrincipalName`  | String | 
|  `urn:oid:1.3.6.1.4.1.5923.1.1.1.7`  |  `eduPersonEntitlement`  | List of strings | 
|  `urn:oid:1.3.6.1.4.1.5923.1.1.1.8`  |  `eduPersonPrimaryOrgUnitDN`  | String | 
|  `urn:oid:1.3.6.1.4.1.5923.1.1.1.9`  |  `eduPersonScopedAffiliation`  | List of strings | 
|  `urn:oid:1.3.6.1.4.1.5923.1.1.1.10`  |  `eduPersonTargetedID`  | List of strings | 
|  `urn:oid:1.3.6.1.4.1.5923.1.1.1.11`  |  `eduPersonAssurance`  | List of strings | 
|  `urn:oid:1.3.6.1.4.1.5923.1.2.1.2`  |  `eduOrgHomePageURI`  | List of strings | 
|  `urn:oid:1.3.6.1.4.1.5923.1.2.1.3`  |  `eduOrgIdentityAuthNPolicyURI`  | List of strings | 
|  `urn:oid:1.3.6.1.4.1.5923.1.2.1.4`  |  `eduOrgLegalName`  | List of strings | 
|  `urn:oid:1.3.6.1.4.1.5923.1.2.1.5`  |  `eduOrgSuperiorURI`  | List of strings | 
|  `urn:oid:1.3.6.1.4.1.5923.1.2.1.6`  |  `eduOrgWhitePagesURI`  | List of strings | 
|  `urn:oid:2.5.4.3`  |  `cn`  | List of strings | 

### Active Directory attributes

| AD attribute | Maps to this AWS context key | Type | 
| --- | --- | --- | 
| `http://schemas.xmlsoap.org/ws/2005/05/identity/claims/name` | `name` | String | 
| `http://schemas.xmlsoap.org/claims/CommonName` | `commonName` | String | 
| `http://schemas.xmlsoap.org/ws/2005/05/identity/claims/givenname` | `givenName` | String | 
| `http://schemas.xmlsoap.org/ws/2005/05/identity/claims/surname` | `surname` | String | 
| `http://schemas.xmlsoap.org/ws/2005/05/identity/claims/emailaddress` | `mail` | String | 
| `http://schemas.microsoft.com/ws/2008/06/identity/claims/primarygroupsid` | `uid` | String | 

### X.500 attributes

| X.500 attribute | Maps to this AWS context key | Type | 
| --- | --- | --- | 
| `2.5.4.3` | `commonName` | String | 
| `2.5.4.4` | `surname` | String | 
| `2.5.4.42` | `givenName` | String | 
| `2.5.4.45` | `x500UniqueIdentifier` | String | 
| `0.9.2342.19200300.100.1.1` | `uid` | String | 
| `0.9.2342.19200300.100.1.3` | `mail` | String | 
| `0.9.2342.19200300.100.1.45` | `organizationStatus` | String | 

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_create_saml_assertions.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_create_saml_assertions.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Corrected from the official docs: the source says "/saml/{{SAMLSP4SHN3UIS2D558H46}}"; in the `Recipient` of the `Subject` example, the same page (https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_create_saml_assertions.html, retrieved 2026-12-02) states that a sign-in URL with a unique identifier "requires /acs/ be appended to the sign-in path", so the fence uses `/saml/acs/{{SAMLSP4SHN3UIS2D558H46}}`.
- Corrected from the official docs: the source says "https://signin.aws.amazon.com/static/saml"; the same page (https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_create_saml_assertions.html, retrieved 2026-12-02) gives the global sign-in endpoint as `https://signin.aws.amazon.com/saml`.
- Adapted (not in the official docs): the `SourceIdentity` XML example in the source ends after the `AttributeValue` line without a closing `</Attribute>` tag; the tag was added so that the element is well-formed, as in the other `Attribute` examples on this page.
- Corrected from the official docs: the source says "2.4.5.42"; RFC 4519 (https://www.rfc-editor.org/rfc/rfc4519.txt, retrieved 2026-12-03) defines `givenName` as `2.5.4.42`.
- Corrected from the official docs: the source says "0.9.2342.19200300100.1.1"; RFC 4519 (https://www.rfc-editor.org/rfc/rfc4519.txt, retrieved 2026-12-03) defines `uid` as `0.9.2342.19200300.100.1.1`.
- Corrected from the official docs: the source says "0.9.2342.19200300100.1.3"; RFC 4524 (https://www.rfc-editor.org/rfc/rfc4524.txt, retrieved 2026-12-03) defines `mail` as `0.9.2342.19200300.100.1.3`.
- The `NameID` and `NotOnOrAfter` values and the `{{...}}` placeholders in the examples are sample values from the source.

## Related

- [identities](./README.md)
- [SAML 2.0 federation](./id-roles-providers-saml.md)
- [Create a SAML identity provider in IAM](./id-roles-providers-create-saml.md)
- [Configure your SAML 2.0 IdP with relying party trust and adding claims](./id-roles-providers-create-saml-relying-party.md)
- [Enabling SAML 2.0 federated principals to access the AWS Management Console](./id-roles-providers-enable-console-saml.md)
