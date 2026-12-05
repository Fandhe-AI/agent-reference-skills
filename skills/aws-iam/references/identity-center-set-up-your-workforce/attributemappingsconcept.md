---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/attributemappingsconcept.html
---

# Attribute mappings between IAM Identity Center and External Identity Providers directory

## Signature / Usage

Attribute mappings are used to map attribute types that exist in IAM Identity Center with like attributes in your external identity source such as Google Workspace, Microsoft Active Directory (AD), and Okta. IAM Identity Center retrieves user attributes from your identity source and maps them to IAM Identity Center user attributes.

If your IAM Identity Center is synchronized to use an **external identity provider** (IdP), like Google Workspace, Okta, or Ping as the identity source, you'll need to map your attributes in your IdP.

IAM Identity Center prefills a set of attributes for you under the **Attribute mappings** tab found on its configuration page. IAM Identity Center uses these user attributes to populate SAML assertions (as SAML attributes) that are sent to the application. These user attributes are in turn retrieved from your identity source. Each application determines the list of SAML 2.0 attributes it needs for successful single sign-on. For more information, see [Map attributes in your application to IAM Identity Center attributes](https://docs.aws.amazon.com/singlesignon/latest/userguide/mapawsssoattributestoapp.html).

IAM Identity Center also manages a set of attributes for you under the **Attribute mappings** section of your **Active Directory configuration page** if you're using Active Directory as an identity source. For more information, see [Mapping user attributes between IAM Identity Center and Microsoft AD directory](https://docs.aws.amazon.com/singlesignon/latest/userguide/mapssoattributestocdattributes.html).

### Mapping user attributes between IAM Identity Center and Microsoft AD directory

You can use the following procedure to specify how your user attributes in IAM Identity Center should map to corresponding attributes in your Microsoft AD directory.

**To map attributes in IAM Identity Center to attributes in your directory**

1. Open the [IAM Identity Center console](https://console.aws.amazon.com/singlesignon).

1. Choose **Settings**.

1. On the **Settings** page, choose the **Attributes for access control** tab, and then choose **Manage Attributes**.

1. On the **Manage attribute for access control** page, find the attribute in IAM Identity Center that you want to map and then type a value in the text box. For example, you might want to map the IAM Identity Center user attribute **`email`** to the Microsoft AD directory attribute **`${mail}`**.

1. Choose **Save changes**.

Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/gs-okta.html

```
<saml:AttributeStatement>
<saml:Attribute Name="https://aws.amazon.com/SAML/Attributes/AccessControl:CostCenter">
<saml:AttributeValue>blue
</saml:AttributeValue>
</saml:Attribute>
</saml:AttributeStatement>
```

## Options / Props

### Supported external identity provider attributes

The following table lists all external identity provider (IdP) attributes supported and can be mapped to attributes you can use when configuring [Attributes for access control](https://docs.aws.amazon.com/singlesignon/latest/userguide/attributesforaccesscontrol.html) in IAM Identity Center. When using SAML assertions, you can use whichever attributes your IdP supports.

| Supported attributes in your IdP |
| --- |
| ${path:userName} |
| ${path:name.familyName} |
| ${path:name.givenName} |
| ${path:displayName} |
| ${path:nickName} |
| ${path:emails[primary eq true].value} |
| ${path:addresses[type eq "work"].streetAddress} |
| ${path:addresses[type eq "work"].locality} |
| ${path:addresses[type eq "work"].region} |
| ${path:addresses[type eq "work"].postalCode} |
| ${path:addresses[type eq "work"].country} |
| ${path:addresses[type eq "work"].formatted} |
| ${path:phoneNumbers[type eq "work"].value} |
| ${path:userType} |
| ${path:title} |
| ${path:locale} |
| ${path:timezone} |
| ${path:enterprise.employeeNumber} |
| ${path:enterprise.costCenter} |
| ${path:enterprise.organization} |
| ${path:enterprise.division} |
| ${path:enterprise.department} |
| ${path:enterprise.manager.value} |

### Default mappings between IAM Identity Center and Microsoft AD

The following table lists the default mappings for user attributes in IAM Identity Center to the user attributes in your Microsoft AD directory. IAM Identity Center only supports the list of attributes in the **User attribute in IAM Identity Center** column.

| User attribute in IAM Identity Center  | Maps to this attribute in your Active Directory |
| --- | --- |
| displayname | ${displayname} |
| emails[?primary].value \* | ${mail} |
| externalid | ${objectguid} |
| name.givenname | ${givenname} |
| name.familyname | ${sn} |
| name.middlename | ${initials} |
| sid | ${objectsid} |
| username | ${userprincipalname} |

\* The email attribute in IAM Identity Center must be unique within the directory.

| Group attribute in IAM Identity Center  | Maps to this attribute in your Active Directory |
| --- | --- |
| externalid | ${objectguid} |
| description | ${description} |
| displayname | ${samaccountname}@{associateddomain} |

**Considerations**
- If you do not have any assignments for your users and groups in IAM Identity Center when you enable configurable AD sync, the default mappings in the previous tables are used. For information about how to customize these mappings, see [Configure attribute mappings for your sync](https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-sync-configure-attribute-mapping-configurable-ADsync.html).
- Certain IAM Identity Center attributes cannot be modified because they are immutable and mapped by default to specific Microsoft AD directory attributes.

  For example, "username" is a mandatory attribute in IAM Identity Center. If you map "username" to an AD directory attribute with an empty value, IAM Identity Center will consider the `windowsUpn` value as the default value for "username". If you want to change the attribute mapping for "username" from your current mapping, confirm IAM Identity Center flows with dependency on "username" will continue to work as expected, before making the change.

### Supported Microsoft AD attributes for IAM Identity Center

The following table lists all Microsoft AD directory attributes that are supported and that can be mapped to user attributes in IAM Identity Center.

| Supported attributes in your Microsoft AD directory |
| --- |
| ${samaccountname} |
| ${description} |
| ${objectguid} |
| ${givenname} |
| ${sn} |
| ${initials} |
| ${mail} |
| ${userprincipalname} |
| ${displayname} |
| ${distinguishedname} |
| ${proxyaddresses[?type == "SMTP"].value} |
| ${proxyaddresses[?type == "smtp"].value} |
| ${useraccountcontrol} |

**Considerations**
- You can specify any combination of supported Microsoft AD directory attributes to map to a single mutable attribute in IAM Identity Center.

### Supported IAM Identity Center attributes for Microsoft AD

The following table lists all IAM Identity Center attributes that are supported and that can be mapped to user attributes in your Microsoft AD directory. After you set up your application attribute mappings, you can use these same IAM Identity Center attributes to map to actual attributes used by that application.

| Supported attributes in IAM Identity Center for Active Directory |
| --- |
| ${user:AD\_GUID} |
| ${user:AD\_SID} |
| ${user:email} |
| ${user:familyName} |
| ${user:givenName} |
| ${user:middleName} |
| ${user:name} |
| ${user:preferredUsername} |
| ${user:subject} |

## Notes

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/attributemappingsconcept.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/attributemappingsconcept.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/mapssoattributestocdattributes.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/mapssoattributestocdattributes.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13): merged as "Mapping user attributes between IAM Identity Center and Microsoft AD directory" (decision 2026-12-02).
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/gs-okta.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; the page lists the identity provider attributes that can be mapped for attributes for access control, and the borrowed snippet shows a SAML attribute statement that passes an access control attribute as a session tag.

## Related

- [identity-center-set-up-your-workforce](./README.md)
- [Connect a directory in AWS Managed Microsoft AD to IAM Identity Center](./connectawsad.md)
- [IAM Identity Center configurable AD sync](./provision-users-from-ad-configurable-adsync.md)
