---
source: https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-managing-saml-idp.html
---

# Adding and managing SAML identity providers in a user pool

## Signature / Usage

After you configure your identity provider to work with Amazon Cognito, you can add it to your user pools and app clients. The following procedures demonstrate how to create, modify, and delete SAML providers in an Amazon Cognito user pool.

### AWS Management Console

You can use the AWS Management Console to create and delete SAML identity providers (IdPs).

Before you create a SAML IdP, you must have the SAML metadata document that you get from the third-party IdP. For instructions on how to get or generate the required SAML metadata document, see [Configuring your third-party SAML identity provider](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-integrating-3rd-party-saml-providers.html).

**To configure a SAML 2.0 IdP in your user pool**

1. Go to the [Amazon Cognito console](https://console.aws.amazon.com/cognito/home). If prompted, enter your AWS credentials.

1. Choose **User Pools**.

1. Choose an existing user pool from the list, or [create a user pool](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pool-as-user-directory.html).

1. Choose the **Social and external providers** menu and then select **Add an identity provider**.

1. Choose a **SAML** IdP.

1. Enter a **Provider name**. You can pass this friendly name in an `identity_provider` request parameter to the [Authorize endpoint](https://docs.aws.amazon.com/cognito/latest/developerguide/authorization-endpoint.html).

1. Enter **Identifiers** separated by commas. An identifier tells Amazon Cognito it should check the email address a user enters when they sign in, and then direct them to the provider that corresponds to their domain.

1. Choose **Add sign-out flow** if you want Amazon Cognito to send signed sign-out requests to your provider when a user logs out. You must configure your SAML 2.0 IdP to send sign-out responses to the `https://{{mydomain.auth.us-east-1.amazoncognito.com}}/saml2/logout` endpoint that is created when you configure managed login. The `saml2/logout` endpoint uses POST binding.

> [!NOTE]
> If this option is selected and your SAML IdP expects a signed logout request, you must also provide your SAML IdP with the signing certificate from your user pool.  
> The SAML IdP processes the signed logout request and signs out your user from the Amazon Cognito session.

1. Choose your **IdP-initiated SAML sign-in** configuration. As a security best practice, choose **Accept SP-initiated SAML assertions only**. If you have prepared your environment to securely accept unsolicited SAML sign-in sessions, choose **Accept SP-initiated and IdP-initiated SAML assertions**. For more information, see [SAML session initiation in Amazon Cognito user pools](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-SAML-session-initiation.html).

1. Choose a **Metadata document source**. If your IdP offers SAML metadata at a public URL, you can choose **Metadata document URL** and enter that public URL. Otherwise, choose **Upload metadata document** and select a metadata file you downloaded from your provider earlier.

> [!NOTE]
> We recommend that you enter a metadata document URL if your provider has a public endpoint instead of uploading a file. Amazon Cognito automatically refreshes metadata from the metadata URL. Typically, metadata refresh happens every 6 hours or before the metadata expires, whichever is earlier.

1. **Map attributes between your SAML provider and your user pool** to map SAML provider attributes to the user profile in your user pool. Include your user pool required attributes in your attribute map. 

   For example, when you choose **User pool attribute** `email`, enter the SAML attribute name as it appears in the SAML assertion from your IdP. If your IdP offers sample SAML assertions, you can use these sample assertions to help you to find the name. Some IdPs use simple names, such as `email`, while others use names like the following.

   ```
   http://schemas.xmlsoap.org/ws/2005/05/identity/claims/emailaddress
   ```

1. Choose **Create**.

### API/CLI

Use the following commands to create and manage a SAML identity provider (IdP).

**To create an IdP and upload a metadata document**
- AWS CLI: `aws cognito-idp create-identity-provider`

  Example with metadata file: `aws cognito-idp create-identity-provider --user-pool-id {{us-east-1_EXAMPLE}} --provider-name={{SAML_provider_1}} --provider-type SAML --provider-details file:///details.json --attribute-mapping {{email}}={{http://schemas.xmlsoap.org/ws/2005/05/identity/claims/emailaddress}}`

  Where `details.json` contains:

  Adapted (not in the official docs): the `"ProviderDetails":` key is removed so that the file is a JSON object.

  ```
  { 
        "MetadataFile": "{{<SAML metadata XML>}}",
        "IDPSignout" : "{{true}}",
        "RequestSigningAlgorithm" : "rsa-sha256",
        "EncryptedResponses" : "{{true}}",
        "IDPInit" : "{{true}}"
  }
  ```

> [!NOTE]
> If the {{<SAML metadata XML>}} contains any instances of the character `"`, you must add `\` as an escape character: `\"`.

  Example with metadata URL: `aws cognito-idp create-identity-provider --user-pool-id {{us-east-1_EXAMPLE}} --provider-name={{SAML_provider_1}} --provider-type SAML --provider-details MetadataURL={{https://myidp.example.com/sso/saml/metadata}} --attribute-mapping {{email}}={{http://schemas.xmlsoap.org/ws/2005/05/identity/claims/emailaddress}}`
- AWS API: [CreateIdentityProvider](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_CreateIdentityProvider.html)

**To upload a new metadata document for an IdP**
- AWS CLI: `aws cognito-idp update-identity-provider`

  Example with metadata file: `aws cognito-idp update-identity-provider --user-pool-id {{us-east-1_EXAMPLE}} --provider-name={{SAML_provider_1}} --provider-details file:///details.json --attribute-mapping {{email}}={{http://schemas.xmlsoap.org/ws/2005/05/identity/claims/emailaddress}}`

  Where `details.json` contains:

  Adapted (not in the official docs): the `"ProviderDetails":` key is removed so that the file is a JSON object.

  ```
  { 
        "MetadataFile": "{{<SAML metadata XML>}}",
        "IDPSignout" : "{{true}}",
        "RequestSigningAlgorithm" : "rsa-sha256",
        "EncryptedResponses" : "{{true}}",
        "IDPInit" : "{{true}}"
  }
  ```

> [!NOTE]
> If the {{<SAML metadata XML>}} contains any instances of the character `"`, you must add `\` as an escape character: `\"`.

  Example with metadata URL: `aws cognito-idp update-identity-provider --user-pool-id {{us-east-1_EXAMPLE}} --provider-name={{SAML_provider_1}} --provider-details MetadataURL={{https://myidp.example.com/sso/saml/metadata}} --attribute-mapping {{email}}={{http://schemas.xmlsoap.org/ws/2005/05/identity/claims/emailaddress}}`
- AWS API: [UpdateIdentityProvider](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_UpdateIdentityProvider.html)

**To get information about a specific IdP**
- AWS CLI: `aws cognito-idp describe-identity-provider`

  `aws cognito-idp describe-identity-provider --user-pool-id {{us-east-1_EXAMPLE}} --provider-name={{SAML_provider_1}}`
- AWS API: [DescribeIdentityProvider](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_DescribeIdentityProvider.html)

**To list information about all IdPs**
- AWS CLI: `aws cognito-idp list-identity-providers`

  Example: `aws cognito-idp list-identity-providers --user-pool-id {{us-east-1_EXAMPLE}} --max-results 3`
- AWS API: [ListIdentityProviders](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_ListIdentityProviders.html)

**To set up the SAML IdP to add a user pool as a relying party**
- The user pools service provider URN is: `urn:amazon:cognito:sp:{{us-east-1_EXAMPLE}}`. Amazon Cognito requires an audience restriction value that matches this URN in the SAML response. Configure your IdP to use the following POST binding endpoint for the IdP-to-SP response message.

  ```
  https://{{mydomain.auth.us-east-1.amazoncognito.com}}/saml2/idpresponse
  ```
- Your SAML IdP must populate `NameID` and any required attributes for your user pool in the SAML assertion. `NameID` is used for uniquely identifying your SAML federated user in the user pool. Your IdP must pass each user’s SAML name ID in a consistent, case-sensitive format. Any variation in the value of a user's name ID creates a new user profile.

**To provide a signing certificate to your SAML 2.0 IDP**
- To download a copy of the the public key from Amazon Cognito that your IdP can use to validate SAML logout requests, choose the **Social and external providers** menu of your user pool, select your IdP, and under **View signing certificate**, select **Download as .crt**.

## Notes

- Source: https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-managing-saml-idp.html (Markdown twin https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-managing-saml-idp.md; retrieved 2026-12-11; guide Document history latest entry 2026-11-10)
- The source marks user input placeholders with `{{...}}`; they are kept verbatim.
- Mechanical change: heading levels are shifted under the template sections; tabs are written as sub-headings; callouts are written as GitHub alerts; list markers `+` are written as `-`; the wording is unchanged.
- Adapted (not in the official docs): in both `details.json` examples, the source writes the property fragment `"ProviderDetails": { ... }`; the `"ProviderDetails":` key is removed so that the file is a JSON object. Basis: `--provider-details` is the `ProviderDetails` member of the `CreateIdentityProvider` / `UpdateIdentityProvider` request, whose shape `ProviderDetailsType` is a map of string to string in the pinned API model (`aws/api-models-aws` commit `5f67801665323ce243c208079783ed895324e99a`, `cognito-identity-provider-2016-04-18.json`), so the file must hold the map itself (keys such as `MetadataFile` at the top level).
- Omitted: the "To delete an IdP" block (the `aws cognito-idp delete-identity-provider` example and the `DeleteIdentityProvider` operation) and the console procedure "To delete a SAML provider" with its introduction, because they are examples that delete an identity provider.
- Distinction: this page describes Amazon Cognito user pools as an AWS service. For a TypeScript authentication library see the `better-auth` skill, for Supabase Auth the `supabase` skill, and for Google Cloud Identity Platform the `gcp-security` skill.

## Related

- [README](./README.md)
- [Using SAML identity providers with a user pool](./cognito-user-pools-saml-idp.md)
- [User pool sign-in with third party identity providers](./cognito-user-pools-identity-federation.md)
