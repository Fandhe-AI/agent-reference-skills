---
source: https://docs.aws.amazon.com/cli/latest/reference/cloudfront/sign-cookies.html
---

# sign-cookies

## Signature / Usage

### Description

Generate CloudFront signed cookies for a given resource. Supports RSA and ECDSA private keys. The key type is auto-detected from the PEM header. The output maps each cookie name to its value; add the cookie attributes (Domain, Path, Secure, HttpOnly, etc.) that your application needs when setting them. A custom policy is used when –date-greater-than or –ip-address is provided, or when the resource contains a `*` wildcard; otherwise a canned policy is used. The set of cookies depends on the policy type and hash algorithm, so use –query to read individual cookies in scripts.

### Synopsis

```
  sign-cookies
--resource <value>
--key-pair-id <value>
--private-key <value>
--date-less-than <value>
[--date-greater-than <value>]
[--ip-address <value>]
[--hash-algorithm <value>]
[--debug]
[--endpoint-url <value>]
[--no-verify-ssl]
[--no-paginate]
[--output <value>]
[--query <value>]
[--profile <value>]
[--region <value>]
[--version <value>]
[--color <value>]
[--no-sign-request]
[--ca-bundle <value>]
[--cli-read-timeout <value>]
[--cli-connect-timeout <value>]
[--cli-binary-format <value>]
[--no-cli-pager]
[--cli-auto-prompt]
[--no-cli-auto-prompt]
[--cli-error-format <value>]
[--help]
```

### Examples

**Example 1: To generate CloudFront signed cookies**

The following `sign-cookies` example generates signed cookies that grant access to every
object in a CloudFront distribution. To generate signed cookies, you need the
key pair ID (called the **Access Key ID** in the AWS Management Console) and
the private key of the trusted signer’s CloudFront key pair. Because the
resource contains a wildcard, a custom policy is used.

```bash
aws cloudfront sign-cookies \
    --resource "https://d111111abcdef8.cloudfront.net/*" \
    --key-pair-id APKAEIBAERJR2EXAMPLE \
    --private-key file://cf-signer-priv-key.pem \
    --date-less-than 2020-01-01 \
    --hash-algorithm SHA256
```

Contents of `cf-signer-priv-key.pem`:

```
-----BEGIN RSA PRIVATE KEY-----
EXAMPLEPRIVATEKEYMIIEowIBAAKCAQEAxPMbCA2Ks0lnd7IR+3pwwd3H/7jPGwj8
bLUmore7bX+oeGpZ6QmLAe/1UOWcmZX2u70dYcSIzB1ofZtcn4cJEXAMPLEKEY...
-----END RSA PRIVATE KEY-----
```

Output:

```json
{
    "CloudFront-Policy": "eyJTdGF0ZW1lbnQiOlt7IlJlc291cmNlIjoiaHR0cHM6Ly9kMTExMTExYWJjZGVmOC5jbG91ZGZyb250Lm5ldC8qIiwiQ29uZGl0aW9uIjp7IkRhdGVMZXNzVGhhbiI6eyJBV1M6RXBvY2hUaW1lIjoxNTc3ODM2ODAwfX19XX0_",
    "CloudFront-Signature": "Uu8FSzfyZ1pUJfnPTfpZpXoR3cHtu6Vk41gOodDpfCGmY4j~TBvOMBUsXzrcBjAqRuVV9b0Aa1HBpHeY-TR3G3Jbb2Yn2cxNSlAfC4tIYwWOkwypCZl4csuHdFC8XaN0yA0G8GRHDsxNPHKY6lq3ypbnJcXDSzzCixTAgJpOO7M_",
    "CloudFront-Key-Pair-Id": "APKAEIBAERJR2EXAMPLE",
    "CloudFront-Hash-Algorithm": "SHA256"
}
```

Set each cookie in the response to the viewer, adding the cookie attributes
(such as `Domain`, `Path`, `Secure` and `HttpOnly`) that your
application needs.

For more information, see [Use signed cookies](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/private-content-signed-cookies.html) in the *Amazon CloudFront Developer Guide*.

**Example 2: To extract a single cookie value**

The following `sign-cookies` example generates signed cookies and returns
only the value of the `CloudFront-Signature` cookie.
The set of cookies depends on the policy type and hash algorithm, so the
columns of `--output text` vary between invocations. Use `--query` to
select a cookie by name.

```bash
aws cloudfront sign-cookies \
    --resource "https://d111111abcdef8.cloudfront.net/*" \
    --key-pair-id APKAEIBAERJR2EXAMPLE \
    --private-key file://cf-signer-priv-key.pem \
    --date-less-than 2020-01-01 \
    --hash-algorithm SHA256 \
    --query '"CloudFront-Signature"' \
    --output text
```

Output:

```
Uu8FSzfyZ1pUJfnPTfpZpXoR3cHtu6Vk41gOodDpfCGmY4j~TBvOMBUsXzrcBjAqRuVV9b0Aa1HBpHeY-TR3G3Jbb2Yn2cxNSlAfC4tIYwWOkwypCZl4csuHdFC8XaN0yA0G8GRHDsxNPHKY6lq3ypbnJcXDSzzCixTAgJpOO7M_
```

For more information, see [Use signed cookies](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/private-content-signed-cookies.html) in the *Amazon CloudFront Developer Guide*.

## Options / Props

### Options

| Option | Type | Required | Description |
| --- | --- | --- | --- |
| `--resource` | string | yes | The URL of the protected content. It may contain `*` and `?` wildcards (for example `https://d111111abcdef8.cloudfront.net/videos/*`) to grant access to every matching URL. Wildcards require a custom policy, which is only selected when the resource contains `*` or when –date-greater-than or –ip-address is given. |
| `--key-pair-id` | string | yes | The active CloudFront key pair Id for the key pair that you’re using to generate the signature. |
| `--private-key` | blob | yes | [file://path/to/your/private-key.pem]( file://path/to/your/private-key.pem) or fileb://path/to/your/private-key.pem. Both RSA and ECDSA (P-256) keys are supported in PEM format (PKCS#1, PKCS#8, or SEC1); the key type is detected automatically. |
| `--date-less-than` | string | yes | The expiration date and time. Supported formats include: YYYY-MM-DD (which means 0AM UTC of that day), YYYY-MM-DDThh:mm:ss (with default timezone as UTC), YYYY-MM-DDThh:mm:ss+hh:mm or YYYY-MM-DDThh:mm:ss-hh:mm (with offset), or EpochTime (which always means UTC). Do NOT use YYYYMMDD, because it will be treated as EpochTime. |
| `--date-greater-than` | string | no | An optional start date and time. It must be before –date-less-than. Supported formats include: YYYY-MM-DD (which means 0AM UTC of that day), YYYY-MM-DDThh:mm:ss (with default timezone as UTC), YYYY-MM-DDThh:mm:ss+hh:mm or YYYY-MM-DDThh:mm:ss-hh:mm (with offset), or EpochTime (which always means UTC). Do NOT use YYYYMMDD, because it will be treated as EpochTime. |
| `--ip-address` | string | no | An optional IPv4 address or IPv4 address range to allow client making the GET request from. Format: x.x.x.x/x or x.x.x.x |
| `--hash-algorithm` | string | no | The hash algorithm used to sign, either `SHA1` or `SHA256`. `SHA256` is recommended for its stronger security posture. RSA keys default to `SHA1`. ECDSA keys always use `SHA256` and cannot be used with `SHA1`. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/cloudfront/sign-cookies.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/cloudfront/sign-cookies.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options are listed in `## Options / Props` as a table; the source lists them as prose, so the text is kept verbatim in the Description column (extra lines joined with `<br>`) and the syntax blocks follow the table.
- The `--private-key` description links `file://path/to/your/private-key.pem` to itself; that is a placeholder path, not a navigable URL.

## Related

- [cli-service-customizations](./README.md)
- [cloudfront-sign](./cloudfront-sign.md)
