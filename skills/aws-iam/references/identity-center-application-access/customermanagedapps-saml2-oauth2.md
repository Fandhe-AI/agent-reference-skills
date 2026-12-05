---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/customermanagedapps-saml2-oauth2.html
---

# Single sign-on access to SAML 2.0 and OAuth 2.0 applications

## Signature / Usage

IAM Identity Center enables you to provide your users with single sign-on access to SAML 2.0 or OAuth 2.0 applications. The following topics provide a high-level overview of SAML 2.0 and OAuth 2.0.

### SAML 2.0

SAML 2.0 is an industry standard used for securely exchanging SAML assertions that pass information about a user between a SAML authority (called an identity provider or IdP), and a SAML 2.0 consumer (called a service provider or SP). IAM Identity Center uses this information to provide federated single sign-on access for those users who are authorized to use applications within the AWS access portal.

> [!NOTE]
> IAM Identity Center does not support validating signatures of incoming SAML authentication requests from SAML applications.

### OAuth 2.0

OAuth 2.0 is a protocol that allows applications to access and share user data securely without sharing passwords. This capability provides a secure and standardized way for users to allow applications access to their resources. Access is facilitated by different OAuth 2.0 grant flows.

IAM Identity Center enables applications that run on public clients to retrieve temporary credentials to access AWS accounts and services programmatically on behalf of their users. Public clients are typically desktops, laptops, or other mobile devices that are used to run applications locally. Examples of AWS applications that run on public clients include the AWS Command Line Interface (AWS CLI), AWS Toolkit, and AWS Software Development Kits (SDKs). To enable these applications to obtain credentials, IAM Identity Center supports portions of the following OAuth 2.0 flows:
- Authorization Code Grant with Proof Key for Code Exchange (PKCE) ([RFC 6749](https://www.rfc-editor.org/rfc/rfc6749#section-4.1) and [RFC 7636](https://www.rfc-editor.org/rfc/rfc7636))
- Device Authorization Grant ([RFC 8628](https://datatracker.ietf.org/doc/html/rfc8628))

> [!NOTE]
> These grant types can be used only with AWS services that support this capability. These services may not support this grant type in all AWS Regions. Refer to the documentation of relevant AWS services for regional differences.

OpenID Connect (OIDC) is an authentication protocol that is based on the OAuth 2.0 Framework. OIDC specifies how to use OAuth 2.0 for authentication. Through the [IAM Identity Center OIDC service APIs](https://docs.aws.amazon.com/singlesignon/latest/OIDCAPIReference/API_Operations.html), an application registers an OAuth 2.0 client and uses one of these flows to obtain an access token that provides permissions to IAM Identity Center protected APIs. An application specifies [access scopes](#access-scopes) to declare its intended API user. After you, as the IAM Identity Center administrator, configure your identity source, your application end users must complete a sign-in process, if they have not already done so. Your end users must then provide their consent to allow the application to make API calls. These API calls are made using the users' permissions. In response, IAM Identity Center returns an access token to the application that contains the access scopes to which the users consented.

#### Using an OAuth 2.0 grant flow

OAuth 2.0 grant flows are only available through AWS managed applications that support the flows. To use an OAuth 2.0 flow, your instance of IAM Identity Center and any supported AWS managed applications that you use must be deployed in a single AWS Region. Refer to the documentation for each AWS service to determine the regional availability of AWS managed applications and the instance of IAM Identity Center that you want to use.

To use an application that uses an OAuth 2.0 flow, the end user must enter the URL where the application will connect and register with your instance of IAM Identity Center. Depending on the application, as the administrator, you must provide your users with the **AWS access portal URL** or the **Issuer URL** of your instance of IAM Identity Center. You can find these two settings on the [IAM Identity Center console](https://console.aws.amazon.com/singlesignon/) **Settings** page. For additional information about configuring a client application, refer to that application’s documentation.

The end user experience for signing into an application and providing consent depends on whether the application uses the [Authorization Code Grant with PKCE](https://docs.aws.amazon.com/singlesignon/latest/userguide/customermanagedapps-saml2-oauth2.html#auth-code-grant-pkce) or [Device Authorization Grant](https://docs.aws.amazon.com/singlesignon/latest/userguide/customermanagedapps-saml2-oauth2.html#device-auth-grant).

##### Authorization Code Grant with PKCE

This flow is used by applications that run on a device that has a browser.

1. A browser window opens.

1. If the user has not authenticated, the browser redirects them to complete user authentication.

1. After authentication, the user is presented with a consent screen that displays the following information:
   - The name of the application
   - The access scopes that the application is requesting consent to use

1. The user can cancel the consent process or they can give their consent and the application proceeds with access based on the user’s permissions.

##### Device Authorization Grant

This flow can be used by applications that run on a device with or without a browser. When the application initiates the flow, the application presents a URL and a user code that the user must verify later in the flow. The user code is necessary because the application that initiates the flow might be running on a different device than the device on which the user provides consent. The code ensures that the user is consenting to the flow they initiated on the other device.

> [!NOTE]
> If you have clients using `device.sso.{{region}}.amazonaws.com`, you must update your authorization flow to use Proof Key for Code Exchange (PKCE). For more information, see [Configuring IAM Identity Center authentication with the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-sso.html) in the *AWS Command Line Interface User Guide*.

1. When the flow initiates from a device with a browser, a browser window opens. When the flow initiates from a device without a browser, the user must open a browser on a different device and go to the URL that the application presented.

1. In either case, if the user has not authenticated, the browser redirects them to complete user authentication.

1. After authentication, the user is presented with a consent screen that displays the following information:
   - The name of the application
   - The access scopes that the application is requesting consent to use
   - The user code that the application presented to the user

1. The user can cancel the consent process or they can give their consent and the application proceeds with access based on the user’s permissions.

#### Access scopes

A *scope* defines the access for a service that can be accessed through an OAuth 2.0 flow. Scopes are a way for the service, also called a resource server, to group permissions related to actions and the service resources, and they specify the coarse-grained operations that OAuth 2.0 clients can request. When an OAuth 2.0 client registers with the [IAM Identity Center OIDC service](https://docs.aws.amazon.com/singlesignon/latest/OIDCAPIReference/Welcome.html), the client specifies the scopes to declare its intended actions, for which the user must provide consent.

OAuth 2.0 clients use `scope` values as defined in [section 3.3 of OAuth 2.0 (RFC 6749)](https://www.rfc-editor.org/rfc/rfc6749.html#section-3.3) to specify what permissions are being requested for an access token. Clients can specify a maximum of 25 scopes when requesting an access token. When a user provides consent during an Authorization Code Grant with PKCE or Device Authorization Grant flow, IAM Identity Center encodes the scopes into the access token it returns.

AWS adds scopes to IAM Identity Center for supported AWS services. The following table lists the scopes that the IAM Identity Center OIDC service supports when you register a public client.

##### Access scopes supported by the IAM Identity Center OIDC service when registering a public client

| Scope | Description | Services supported by |
| --- | --- | --- |
| sso:account:access | Access IAM Identity Center managed accounts and permission sets. | IAM Identity Center |
| codewhisperer:analysis | Enable access to Kiro code analysis. | AWS Builder ID and IAM Identity Center |
| codewhisperer:completions | Enable access to Kiro inline code suggestions. | AWS Builder ID and IAM Identity Center |
| codewhisperer:conversations | Enable access to Kiro chat. | AWS Builder ID and IAM Identity Center |
| codewhisperer:taskassist | Enable access to Kiro Agent for software development. | AWS Builder ID and IAM Identity Center |
| codewhisperer:transformations | Enable access to Kiro Agent for code transformation. | AWS Builder ID and IAM Identity Center |
| codecatalyst:read\_write | Read and write to your Amazon CodeCatalyst resources, allowing access to all your existing resources. | AWS Builder ID and IAM Identity Center |
| verified\_access:application:connect | Enable AWS Verified Access | AWS Verified Access |
| redshift:connect | Connect to Amazon Redshift | Amazon Redshift |
| datazone:domain:access | Access your DataZone Domain Execution Role | Amazon DataZone |
| nosqlworkbench:datamodeladviser | Create and read data models | NoSQL Workbench |
| transform:read\_write | Enable access to AWS Transform Agent for code transformation | AWS Transform |

### Customer managed applications

IAM Identity Center acts as a central identity service to your workforce users and groups. If you already use an identity provider (IdP), IAM Identity Center can integrate with your IdP so that you can provision your users and groups into IAM Identity Center and use your IdP for authentication. With a single connection, IAM Identity Center represents your IdP in front of multiple AWS services and enables your OAuth 2.0 applications to request access to data in these services on behalf of your users. You can also use IAM Identity Center to assign your users access to [SAML 2.0](https://wiki.oasis-open.org/security) applications. This includes AWS services such as Connect Customer and AWS Client VPN, which integrate with IAM Identity Center exclusively using SAML and are therefore categorized as customer managed applications.
- If your application supports **JSON Web Tokens (JWTs)**, you can use the trusted identity propagation feature of IAM Identity Center to enable your application to request access to data in AWS services on behalf of your users. Trusted identity propagation is built on the OAuth 2.0 Authorization Framework and includes an option for applications to exchange identity tokens that come from an external OAuth 2.0 authorization server for tokens issued by IAM Identity Center and recognized by AWS services. For more information, see [Trusted identity propagation use cases (legacy experience)](https://docs.aws.amazon.com/singlesignon/latest/userguide/trustedidentitypropagation-integrations.html).
- If your application supports **SAML 2.0**, you can connect it to an [organization instance of IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/identity-center-instances.html). You can use IAM Identity Center to assign access to your SAML 2.0 application.

> [!NOTE]
> When integrating customer managed applications with an IAM Identity Center instance that uses a [customer managed KMS key](https://docs.aws.amazon.com/singlesignon/latest/userguide/encryption-at-rest.html), verify whether the application invokes IAM Identity Center service APIs. If it does, see the [baseline KMS key policy](https://docs.aws.amazon.com/singlesignon/latest/userguide/baseline-KMS-key-policy.html) for the required permissions.

### Set up an application from the IAM Identity Center application catalog

You can use the application catalog in the IAM Identity Center console to add many commonly used SAML 2.0 applications that work with IAM Identity Center. Examples include Salesforce, Box, and Microsoft 365.

Most applications provide detailed information about how to set up the trust between IAM Identity Center and the application's service provider. This information is available in the configuration page for the application, after you select the application in the catalog. After you configure the application, you can assign access to users or groups in IAM Identity Center as needed.

Use this procedure to set up a SAML 2.0 trust relationship between IAM Identity Center and your application's service provider.

Before you begin this procedure, it is helpful to have the service provider's metadata exchange file so that you can more efficiently set up the trust. If you do not have this file, you can still use this procedure to configure the trust it manually.

**To add and configure an application from the application catalog**

1. Open the [IAM Identity Center console](https://console.aws.amazon.com/singlesignon).

1. Choose **Applications**.

1. Choose the **Customer managed** tab.

1. Choose **Add application**.

1. On the **Select application type** page, under **Setup preference**, choose **I want to select an application from the catalog**.

1. Under **Application catalog**, start typing the name of the application that you want to add in the search box.

1. Choose the name of the application from the list when it appears in the search results, and then choose **Next**.

1. On the **Configure application** page, the **Display name** and **Description** fields are prepopulated with relevant details for the application. You can edit this information.

1. Under **IAM Identity Center metadata**, do the following:

   1. Under **IAM Identity Center SAML metadata file**, choose **Download** to download the identity provider metadata.

   1. Under **IAM Identity Center certificate**, choose **Download certificate** to download the identity provider certificate.
> [!NOTE]
> You will need these files later when you set up the application from the service provider's website. Follow the instructions from that provider.

1. (Optional) Under **Application properties**, you can specify the **Application start URL**, **Relay state**, and **Session duration**. For more information, see [Understand application properties in the IAM Identity Center console](https://docs.aws.amazon.com/singlesignon/latest/userguide/appproperties.html).

1. Under **Application metadata**, do one of the following:

   1. If you have a metadata file, choose **Upload application SAML metadata file**. Then, select **Choose file** to find and select the metadata file.

   1. If you do not have a metadata file, choose **Manually type your metadata values**, and then provide the **Application ACS URL** and **Application SAML audience** values.

1. Choose **Submit**. You're taken to the details page of the application that you just added.

### Setting up customer managed SAML 2.0 applications

If you use customer managed applications that support [SAML 2.0](https://wiki.oasis-open.org/security), you can federate your IdP to IAM Identity Center through SAML 2.0 and use IAM Identity Center to manage user access to those applications. You can select a SAML 2.0 application from a catalog of commonly used applications in the IAM Identity Center console, or you can set up your own SAML 2.0 application.

> [!NOTE]
> If you have customer managed applications that support OAuth 2.0 and your users need access from these applications to AWS services, you can use trusted identity propagation. With trusted identity propagation, a user can sign in to an application, and that application can pass the users’ identity in requests to access data in AWS services.

### Set up your own SAML 2.0 application

You can set up your own applications that allow identity federation using SAML 2.0 and add them to IAM Identity Center. Most of the steps for setting up your own SAML 2.0 applications are the same as setting up a SAML 2.0 application from the application catalog in the IAM Identity Center console. However, you must also provide additional SAML attribute mappings for your own SAML 2.0 applications. These mappings enable IAM Identity Center to populate the SAML 2.0 assertion correctly for your application. You can provide this additional SAML attribute mapping when you set up the application for the first time. You can also provide SAML 2.0 attribute mappings on the application details page in the IAM Identity Center console.

Use the following procedure to set up a SAML 2.0 trust relationship between IAM Identity Center and your SAML 2.0 application's service provider. Before you begin this procedure, make sure that you have the service provider's certificate and metadata exchange files so that you can finish setting up the trust.

**To set up your own SAML 2.0 application**

1. Open the [IAM Identity Center console](https://console.aws.amazon.com/singlesignon).

1. Choose **Applications**.

1. Choose the **Customer managed** tab.

1. Choose **Add application**.

1. On the **Select application type** page, under **Setup preference**, choose **I have an application I want to set up**.

1. Under **Application type**, choose **SAML 2.0**.

1. Choose **Next**.

1. On the **Configure application** page, under **Configure application**, enter a **Display name** for the application, such as **MyApp**. Then, enter a **Description**.

1. Under **IAM Identity Center metadata**, do the following:

   1. Under **IAM Identity Center SAML metadata file**, choose **Download** to download the identity provider metadata.

   1. Under **IAM Identity Center certificate**, choose **Download** to download the identity provider certificate.
> [!NOTE]
> You will need these files later when you set up the custom application from the service provider's website.

1. (Optional) Under **Application properties**, you can also specify the **Application start URL**, **Relay state**, and **Session duration**. For more information, see [Understand application properties in the IAM Identity Center console](https://docs.aws.amazon.com/singlesignon/latest/userguide/appproperties.html).

1. Under **Application metadata**, choose **Manually type your metadata values**. Then, provide the **Application ACS URL** and **Application SAML audience** values.

1. Choose **Submit**. You're taken to the details page of the application that you just added.

### Understand application properties in the IAM Identity Center console

In IAM Identity Center you can customize the user experience by configuring the application start URL, relay state, and session duration.

#### Application start URL

You use an application start URL to start the federation process with your application. The typical use is for an application that supports only service provider (SP)-initiated binding.

The following steps and diagram illustrate the application start URL authentication workflow when a user chooses an application in the AWS access portal:

1. The user’s browser redirects the authentication request using the value for the application start URL (in this case https://example.com).

1. The application sends an `HTML` `POST` with a `SAMLRequest` to IAM Identity Center.

1. IAM Identity Center then sends an `HTML` `POST` with a `SAMLResponse` back to the application.

#### Relay state

During the federation authentication process, the relay state redirects users within the application. For SAML 2.0, this value is passed, unmodified, to the application. After the application properties are configured, IAM Identity Center sends the relay state value along with a SAML response to the application.

#### Session duration

Session duration is the length of time for which an application user session is valid. For SAML 2.0, this is used to set the `SessionNotOnOrAfter` date of the SAML assertion's element `saml2:AuthNStatement`.

Session duration can be interpreted by applications in either of the following ways:
- Applications can use it to determine the maximum time that is allowed for the user's session. Applications might generate a user session with a shorter duration. This can happen when the application only supports user sessions with a duration that is shorter than the configured session length.
- Applications can use it as the exact duration and might not allow administrators to configure the value. This can happen when the application only supports a specific session length.

For more information about how session duration is used, see your specific application’s documentation.

### Assign user access to applications in the IAM Identity Center console

You can assign users single sign-on access to SAML 2.0 applications in the application catalog or to custom SAML 2.0 applications.

 Considerations for group assignments:
- **Assign access directly to groups.** To help simplify administration of access permissions, we recommend that you assign access directly to groups rather than to individual users. With groups you can grant or deny permissions to groups of users, instead of applying those permissions to each individual. If a user moves to a different organization, you simply move that user to a different group. The user then automatically receives the permissions that are needed for the new organization.
- **Nested groups aren't supported.** When assigning user access to applications, IAM Identity Center doesn't support users being added to nested groups. If a user is added to a nested group, they might receive a “You do not have any applications” message during sign-in. Assignments must be made against the immediate group for which the user is a member.

**To assign user or group access to applications**
> [!IMPORTANT]
> For AWS managed applications, you must add users directly from within the relevant application consoles or through the APIs.

1. Open the [IAM Identity Center console](https://console.aws.amazon.com/singlesignon).
> [!NOTE]
> If you manage users in AWS Managed Microsoft AD, make sure that the IAM Identity Center console is using the AWS Region where your AWS Managed Microsoft AD directory is located before taking the next step.

1. Choose **Applications**.

1. In the list of applications, choose the application name to which you want to assign access.

1. On the application details page, in the **Assigned users** section, choose **Assign users**.

1. In the **Assign users** dialog box, enter a user display name or group name. You can specify multiple users or groups by selecting the applicable accounts as they appear in search results.

1. Choose **Assign users**.

#### Remove user access to SAML 2.0 applications

Use this procedure to remove user access to SAML 2.0 applications in the application catalog or custom SAML 2.0 applications. For more information on authentication sessions and durations, see [Understanding authentication sessions in IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/authconcept.html).

**To remove user access to an application**

1. Open the [IAM Identity Center console](https://console.aws.amazon.com/singlesignon).

1. Choose **Applications**.

1. In the list of applications, choose the application from which you want to remove user access.

1. On the application details page, in the **Assigned users** section, select the user or group that you want to remove and then choose the **Remove access** button.

1. In the **Remove access** dialog box, verify the user or group name. Then choose **Remove access**.

### Map attributes in your application to IAM Identity Center attributes

Some service providers require custom SAML assertions to pass additional data about your user sign-ins. In that case, use the following procedure to specify how your applications user attributes should map to corresponding attributes in IAM Identity Center.

**To map application attributes to attributes in IAM Identity Center**

1. Open the [IAM Identity Center console](https://console.aws.amazon.com/singlesignon).

1. Choose **Applications**.

1. In the list of applications, choose the application where you want to map attributes.

1. On the application details page, choose the **Actions** and then choose **Edit attribute mapping**.

1. Choose **Add new attribute mapping**.

1. In the first text box, enter the application attribute.

1. In the second text box, enter the attribute in IAM Identity Center that you want to map to the application attribute. For example, you might want to map the application attribute **Username** to the IAM Identity Center user attribute **email**. To see the list of allowed user attributes in IAM Identity Center, see the table in [Attribute mappings between IAM Identity Center and External Identity Providers directory](https://docs.aws.amazon.com/singlesignon/latest/userguide/attributemappingsconcept.html).

1. In the third column of the table, choose the appropriate format for the attribute from the menu.

1. Choose **Save changes**.

### Rotate an IAM Identity Center certificate

Rotating an IAM Identity Center certificate is a multistep process that involves the following:
- Generating a new certificate
- Adding the new certificate to the service provider’s website
- Setting the new certificate to active
- Deleting the inactive certificate

Use all of the following procedures in the following order to complete the certificate rotation process for a given application.

#### Step 1: Generate a new certificate

New IAM Identity Center certificates that you generate can be configured to use the following properties:
- **Validity period** – Specifies the time allotted (in months) before a new IAM Identity Center certificate expires.
- **Key size** – Determines the number of bits that a key must use with its cryptographic algorithm. You can set this value to either 1024-bit RSA or 2048-bit RSA. For general information about how key sizes work in cryptography, see [Key size](https://en.wikipedia.org/wiki/Key_size).
- **Algorithm** – Specifies the algorithm that IAM Identity Center uses when signing the SAML assertion/response. You can set this value to either SHA-1 or SHA-256. AWS recommends using SHA-256 when possible, unless your service provider requires SHA-1. For general information about how cryptography algorithms work, see [Public-key cryptography](https://en.wikipedia.org/wiki/Public-key_cryptography).

1. Open the [IAM Identity Center console](https://console.aws.amazon.com/singlesignon).

1. Choose **Applications**.

1. In the list of applications, choose the application that you want to generate a new certificate for.

1. On the application details page, choose the **Configuration** tab. Under **IAM Identity Center metadata**, choose **Manage certificate**. If you do not have a **Configuration** tab or the configuration setting is not available, you do not need to rotate the certificate for this application.

1. On the **IAM Identity Center certificate** page, choose **Generate new certificate**.

1. In the **Generate new IAM Identity Center certificate** dialog box, specify the appropriate values for **Validity period**, **Algorithm**, and **Key size**. Then choose **Generate**.

#### Step 2: Update the service provider's website

Use the following procedure to reestablish the trust with the application's service provider.

> [!IMPORTANT]
> When you upload the new certificate to the service provider, your users might not be able to get authenticated. To correct this situation, set the new certificate as active as described in the next step.

1. In the [IAM Identity Center console](https://console.aws.amazon.com/singlesignon), choose the application that you just generated a new certificate for.

1. On the application details page, choose **Edit configuration**.

1. Choose **View instructions**, and then follow the instructions for your specific application service provider’s website to add the newly generated certificate.

#### Step 3: Set the new certificate to active

An application can have up to two certificates assigned to it. IAM Identity Center will use the certification that is set as active to sign all SAML assertions.

1. Open the [IAM Identity Center console](https://console.aws.amazon.com/singlesignon).

1. Choose **Applications**.

1. In the list of applications, choose your application.

1. On the application details page, choose the **Configuration** tab. Under **IAM Identity Center metadata**, choose **Manage certificate**.

1. On the **IAM Identity Center certificate** page, select the certificate you want to set to active, choose **Actions**, and then choose **Set as active**.

1. In the **Set the selected certificate as active** dialog, confirm that you understand that setting a certificate to active may require you to re-establish the trust, and then choose **Make active**.

#### Step 4: Delete the old certificate

Use the following procedure to complete the certificate rotation process for your application. You can only delete a certificate that is in an **Inactive** state.

1. Open the [IAM Identity Center console](https://console.aws.amazon.com/singlesignon).

1. Choose **Applications**.

1. In the list of applications, choose your application.

1. On the application details page, select the **Configuration** tab. Under **IAM Identity Center metadata**, choose **Manage certificate**.

1. On the **IAM Identity Center certificate** page, select the certificate you want to delete. Choose **Actions** and then choose **Delete**.

1. In the **Delete certificate** dialog box, choose **Delete**.

#### Rotate IAM Identity Center certificates

IAM Identity Center uses certificates to set up a SAML trust relationship between IAM Identity Center and your application's service provider. When you add an application in IAM Identity Center, an IAM Identity Center certificate is automatically created for use with that application during the setup process. By default, this autogenerated IAM Identity Center certificate is valid for a period of five years.

As an IAM Identity Center administrator, you'll occasionally need to replace older certificates with newer ones for a given application. For example, you might need to replace a certificate when the expiration date on the certificate approaches. The process of replacing an older certificate with a newer one is referred to as *certificate rotation*.

##### Considerations before rotating a certificate

Before you start the process of rotating a certificate in IAM Identity Center, consider the following:
- The certification rotation process requires that you reestablish the trust between IAM Identity Center and the service provider. To reestablish the trust, use the procedures provided in [Rotate an IAM Identity Center certificate](https://docs.aws.amazon.com/singlesignon/latest/userguide/rotatecert.html).
- Updating the certificate with the service provider may cause a temporary service disruption for your users until the trust has been successfully reestablished. Plan this operation carefully during off peak hours if possible.

#### Certificate expiration status indicators

In the IAM Identity Center console, the **Applications** page displays status indicator icons in the properties of each application. These icons display in the **Expires on** column next to each certificate in the list. The following describes the criteria that IAM Identity Center uses to determine which icon displays for each certificate.
- **Red** – Indicates that a certificate is currently expired.
- **Yellow** – Indicates that a certificate will expire in 90 days or less.
- **Green** – Indicates that a certificate is currently valid and will remain valid for at least 90 more days.

**To check the status of a certificate**

1. Open the [IAM Identity Center console](https://console.aws.amazon.com/singlesignon).

1. Choose **Applications**.

1. In the list of applications, review the status of the certificates in the list as indicated in the **Expires on** column.

Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/enable-account-access-customer-managed-apps.html

```bash
aws sso-admin put-application-access-scope \
  --application-arn arn:aws:sso::{{123456789012}}:application/{{ssoins-1234567890abcdef}}/{{apl-1234567890abcdef}} \
  --scope "sso:account:access"
```

### Configure access to applications

With AWS IAM Identity Center, you can control who can have single sign-on access to your applications. Users get seamless access to these applications after they use their directory credentials to sign in.

IAM Identity Center securely communicates with these applications through a trusted relationship between IAM Identity Center and the application's service provider. This trust can be created in different ways, depending on the application type.

IAM Identity Center supports two application types: [AWS managed applications](https://docs.aws.amazon.com/singlesignon/latest/userguide/awsapps.html) and [customer managed applications](https://docs.aws.amazon.com/singlesignon/latest/userguide/customermanagedapps.html). AWS managed applications are configured directly from within the relevant application consoles or through the application APIs. Customer managed applications must be added to the IAM Identity Center console and configured with the appropriate metadata for both IAM Identity Center and the service provider.

After you configure applications to work with IAM Identity Center, you can manage which users or groups access the applications. By default, no users are assigned to applications.

You can also grant your employees access to the AWS Management Console for a specific AWS account in your organization. For more information, see [Configure access to AWS accounts](https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-your-accounts.html).

## Notes

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/customermanagedapps-saml2-oauth2.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/customermanagedapps-saml2-oauth2.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/customermanagedapps.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/customermanagedapps.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13): merged as "Customer managed applications" (decision 2026-12-02).
- Omitted: the Topics link list (page navigation).
- Adapted (not in the official docs): the source says "](https://docs.aws.amazon.com/singlesignon/latest/userguide/customermanagedapps-saml2-oauth2.html#scopes-oidc)"; the link to a section of the same page is written as the in-page anchor `#access-scopes` of the "Access scopes" heading, because the headings of this page do not carry the `scopes-oidc` id.
- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/saasapps.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/saasapps.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13): merged as "Set up an application from the IAM Identity Center application catalog", because the page has no code of its own and the only related snippet of this skill (the OAuth scope command) fits this page, not the SAML procedure.
- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/customermanagedapps-set-up-your-own-app-saml2.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/customermanagedapps-set-up-your-own-app-saml2.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13): merged as "Set up your own SAML 2.0 application" for the same reason.
- Omitted: the Topics link lists (page navigation).
- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/appproperties.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/appproperties.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13): merged as "Understand application properties in the IAM Identity Center console" (decision 2026-12-02), because the page has no code of its own and the only related snippet of this skill (the OAuth scope command) fits the OAuth 2.0 applications, not the SAML 2.0 console procedures.
- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/assignuserstoapp.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/assignuserstoapp.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13): merged as "Assign user access to applications in the IAM Identity Center console" (decision 2026-12-02), because the page has no code of its own and the only related snippet of this skill (the OAuth scope command) fits the OAuth 2.0 applications, not the SAML 2.0 console procedures.
- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/removeaccessfromapp.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/removeaccessfromapp.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13): merged as "Remove user access to SAML 2.0 applications" (decision 2026-12-02).
- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/mapawsssoattributestoapp.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/mapawsssoattributestoapp.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13): merged as "Map attributes in your application to IAM Identity Center attributes" (decision 2026-12-02), because the page has no code of its own and the only related snippet of this skill (the OAuth scope command) fits the OAuth 2.0 applications, not the SAML 2.0 console procedures.
- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/rotatecert.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/rotatecert.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13): merged as "Rotate an IAM Identity Center certificate" (decision 2026-12-02), because the page has no code of its own and the only related snippet of this skill (the OAuth scope command) fits the OAuth 2.0 applications, not the SAML 2.0 console procedures.
- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/managecerts.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/managecerts.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13): merged as "Rotate IAM Identity Center certificates" (decision 2026-12-02).
- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/certexpirationindicators.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/certexpirationindicators.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13): merged as "Certificate expiration status indicators" (decision 2026-12-02).
- Omitted: the images (screenshots and diagrams) of the source page; sentences that point to an image (for example "the following diagram" or "the following image") refer to a figure that is not reproduced here.
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/enable-account-access-customer-managed-apps.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; the borrowed command applies to the OAuth 2.0 (trusted identity propagation) customer managed applications described on this page, not to the SAML 2.0 procedures.
- Caution: the command enables the `sso:account:access` scope, which lets the application reach all accounts and roles available to an authenticated user; replace the `{{...}}` placeholders and run it only as the source page describes.
- Distance: this page covers how IAM Identity Center works with SAML 2.0 / OAuth 2.0 applications; GitHub Actions OIDC federation is covered by the `github-docs` skill, and other vendors' organization administration by the `anthropic-admin-platform` / `openai-platform-ops` skills.
- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-your-applications.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-your-applications.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13): merged as "Configure access to applications" (decision 2026-12-05).

## Related

- [identity-center-application-access](./README.md)
