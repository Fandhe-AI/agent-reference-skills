---
source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/naming-guidelines
---

# Naming guidelines

Maximum length and allowed characters for names of common Apigee components. Applies to Apigee and Apigee hybrid (Apigee Edge is documented separately).

## Signature / Usage

An API proxy name is set in the base configuration and may use `A-Za-z0-9_-`:

```xml
<APIProxy name="weatherapi">
</APIProxy>
```

## Options / Props

| Named Item | Maximum characters | Allowed characters |
| --- | --- | --- |
| API key | 255 | Alphanumeric and the following: `_ -` |
| API product | 100 (1) | Alphanumeric, space, and the following: `_ - . # $ %` |
| App: developer and company | — | Alphanumeric, space, and the following: `_ - . # $ %`. Must begin with an alpha character or digit |
| Developer (username, first name, last name) | 64 | Alphanumeric, space, and special characters (any character except line breaks) |
| Email ID | — | Valid email address syntax. (Hybrid only) lower case only |
| Environment name | 32 | Alphanumeric, space, and the following: `_ - .` |
| Instance name | 32 | Lowercase alphanumeric, hyphens, and numbers. Must begin with an alpha character; cannot end with a hyphen. Follows the pattern `/^[a-z0-9\-]+$/` |
| Key value map (KVM) name | — | Alphanumeric, space, and the following: `_ - . # $ %` |
| Key value map (KVM) key name | — | Alphanumeric, space, and the following: `_ - . $` |
| Organization name | 32 | Lowercase letters only; it shouldn't contain spaces, underscores, or periods |
| Password for Apigee administrators | >=8, <= 100 | Alphanumeric, special characters. Must have at least one lowercase character, one uppercase character, one number, and one special character |
| Policy name (or step definition) | 237 | Alphanumeric, space, and the following: `_ - .` |
| Proxy name | 2048 (2) | Alphanumeric, space, and special characters (the 2048 limit includes `http://` or `https://`). Long names with many special characters might cause rendering or other issues and should be avoided. The `name` attribute of `<APIProxy>` in the proxy bundle allows only `A-Za-z0-9_-` (api-proxy-configuration-reference.md) |
| Resource file names | 255 | Alphanumeric, space, and the following: `: / \ ! @ # $ % ^ & { } [ ] ( ) _ + - = , . ~ '` |
| Resource file types | 255 | Alphanumeric and the following: `_ - .` |

## Notes

- (1) Total length including organization name and product display name, in the form `<org_name>@@@<display_name>`. For example, "MyOrg1@@@API Product Name".
- (2) Including `http://` or `https://`.
- The base configuration reference restricts the `APIProxy` `name` attribute to `A-Za-z0-9_-`; the table above lists the general proxy name rules as written in the source.
- Snippet taken from https://docs.cloud.google.com/apigee/docs/api-platform/reference/api-proxy-configuration-reference
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/naming-guidelines (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [api-proxy-configuration-reference.md](./api-proxy-configuration-reference.md)
- [limits.md](./limits.md)
