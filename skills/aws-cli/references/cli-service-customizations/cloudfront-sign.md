---
source: https://docs.aws.amazon.com/cli/latest/reference/cloudfront/sign.html
---

# sign

## Signature / Usage

### Description

Sign a given url. Supports RSA and ECDSA private keys. The key type is auto-detected from the PEM header. A custom policy is used when –date-greater-than or –ip-address is provided, when the signed resource contains a `*` wildcard, or when –policy-resource differs from –url; otherwise a canned policy is used. To apply a wildcard signature to a specific URL, provide the wildcard resource with –policy-resource.

### Synopsis

```
  sign
--url <value>
[--policy-resource <value>]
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

**Example 1: To sign a CloudFront URL**

The following `sign` example signs a CloudFront URL. To sign a URL, you need the key
pair ID (called the **Access Key ID** in the AWS Management Console) and the
private key of the trusted signer’s CloudFront key pair.

```bash
aws cloudfront sign \
    --url https://d111111abcdef8.cloudfront.net/private-content/private-file.html \
    --key-pair-id APKAEIBAERJR2EXAMPLE \
    --private-key file://cf-signer-priv-key.pem \
    --date-less-than 2020-01-01
```

Contents of `cf-signer-priv-key.pem`:

```
-----BEGIN RSA PRIVATE KEY-----
EXAMPLEPRIVATEKEYMIIEowIBAAKCAQEAxPMbCA2Ks0lnd7IR+3pwwd3H/7jPGwj8
bLUmore7bX+oeGpZ6QmLAe/1UOWcmZX2u70dYcSIzB1ofZtcn4cJEXAMPLEKEY...
-----END RSA PRIVATE KEY-----
```

Output:

```
https://d111111abcdef8.cloudfront.net/private-content/private-file.html?Expires=1577836800&Signature=v7tTOShSbp6U853uAIy3IWkegvCyg5kfulm2m7qLAc8NX-wtRFXbLSAmRep3uqYsckuij8c0KE97OQE1QadcusZa3uU~ez6QVoQ9-FSsaiB3hgB-DNxZyCu4~zrx-RfZkI7ZZQXDOEOVjurup2dXIb~obJEymOUMiADckQI-FwnC0utB7ax8Y2sjU7GeP9fcU9sT~I50MUgaxqqZo6-CUOAlER55-pnuuJRc3pCWZKtEI~3YMZ5Gbfv1sF~egkphOYzbGm7iO9~L0YK4S2naC57EmoByvCdiphA6XjXdZmoLzKXEjtniryC0k-mVm99RVz2QQQDJX9hGmhjz3uj7rw__&Key-Pair-Id=APKAEIBAERJR2EXAMPLE
```

For more information, see [Use signed URLs](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/private-content-signed-urls.html) in the *Amazon CloudFront Developer Guide*.

**Example 2: To sign a CloudFront URL using SHA-256**

The following `sign` example signs a CloudFront URL using the SHA-256 hash
algorithm, which is recommended for its stronger security posture. The signed
URL includes the `Hash-Algorithm` query parameter so that CloudFront verifies
the signature with SHA-256.

```bash
aws cloudfront sign \
    --url https://d111111abcdef8.cloudfront.net/private-content/private-file.html \
    --key-pair-id APKAEIBAERJR2EXAMPLE \
    --private-key file://cf-signer-priv-key.pem \
    --date-less-than 2020-01-01 \
    --hash-algorithm SHA256
```

Output:

```
https://d111111abcdef8.cloudfront.net/private-content/private-file.html?Expires=1577836800&Signature=YS1t-C1br-5iHCU1ggKKk3pio61TpuQtgQaOekhfA-JzdAG35qwU8Fjz78BwJmZUGHAFnxJTq2msCigm9cm1~m6~M-ue8wsoAxDXpTlCmJGWWt2bJLFaBpLSHaHAjj8C9J6Qn07IyVP7jTv4m0HTzO-O2VhCYCYQK018twXjGmf44~FynVJK~GFgpl8OBp4Nv673twzXbzwuEU~0kq-zvXOZCiqZqMQ6~uVtOxa6JzKd6Y453fGyLXtzJj6D9mw6vLIup1zaKA2vVekFWsljwyYfMhVfJRshoHlU8wq0mhYJlFM7jNQGJyI14guHXLh-3Cailhe7dkIeMebzJ26klA__&Key-Pair-Id=APKAEIBAERJR2EXAMPLE&Hash-Algorithm=SHA256
```

For more information, see [Use signed URLs](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/private-content-signed-urls.html) in the *Amazon CloudFront Developer Guide*.

**Example 3: To sign a CloudFront URL using an ECDSA key**

The following `sign` example signs a CloudFront URL with an ECDSA (P-256) private
key. ECDSA keys always sign with SHA-256, so the signed URL includes the
`Hash-Algorithm=SHA256` query parameter without specifying
`--hash-algorithm`. The key pair ID is the ID of the public key in the
CloudFront key group.

```bash
aws cloudfront sign \
    --url https://d111111abcdef8.cloudfront.net/private-content/private-file.html \
    --key-pair-id K2JCJMDEHXQW5F \
    --private-key file://cf-signer-ecdsa-priv-key.pem \
    --date-less-than 2020-01-01
```

Contents of `cf-signer-ecdsa-priv-key.pem`:

```
-----BEGIN EC PRIVATE KEY-----
EXAMPLEPRIVATEKEYMHcCAQEEIOdA2Ks0lnd7IR+3pwwd3H/7jPGwj8bLUmore7bX
+oeGoAoGCCqGSM49AwEHoUQDQgAEEXAMPLEKEY...
-----END EC PRIVATE KEY-----
```

Output:

```
https://d111111abcdef8.cloudfront.net/private-content/private-file.html?Expires=1577836800&Signature=MEUCIQC9y65NPHY3Y0ADS3pIIBjYoVbB~N1rnGwYcTudKTj9ZAIgV3pHaL-WuumMpAApEaTN3svwatuNGDt2n0sKDrEGSfM_&Key-Pair-Id=K2JCJMDEHXQW5F&Hash-Algorithm=SHA256
```

For more information, see [Use signed URLs](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/private-content-signed-urls.html) in the *Amazon CloudFront Developer Guide*.

**Example 4: To sign a CloudFront URL with a wildcard policy resource**

The following `sign` example signs a policy for every object under `/videos/` and
applies the signature to a specific URL. Because the policy resource contains a
wildcard, a custom policy is used and included in the signed URL. The same
`Policy`, `Signature` and `Key-Pair-Id` query parameters can be reused
for any URL matching the policy resource.

```bash
aws cloudfront sign \
    --url https://d111111abcdef8.cloudfront.net/videos/intro.mp4 \
    --policy-resource "https://d111111abcdef8.cloudfront.net/videos/*" \
    --key-pair-id APKAEIBAERJR2EXAMPLE \
    --private-key file://cf-signer-priv-key.pem \
    --date-less-than 2020-01-01
```

Output:

```
https://d111111abcdef8.cloudfront.net/videos/intro.mp4?Policy=eyJTdGF0ZW1lbnQiOlt7IlJlc291cmNlIjoiaHR0cHM6Ly9kMTExMTExYWJjZGVmOC5jbG91ZGZyb250Lm5ldC92aWRlb3MvKiIsIkNvbmRpdGlvbiI6eyJEYXRlTGVzc1RoYW4iOnsiQVdTOkVwb2NoVGltZSI6MTU3NzgzNjgwMH19fV19&Signature=G0xpyeYh8qA0p5rQbCdlOihuPXaX15w~KrUlEXgnws9ALZipi1EC5O~5QC~bVhpi2HjMQZDuazj8IJN5YAgDsGfUft1uwZmjmr-loumKhInIqAurYzg0UE3QqZOmwB~kSn-XcLLb5aeMaUT~cT1Lm89cSkL2QkOPoOVaarEcF4Y5dt~BF4XFKVXz3pDLWkwxynRXtsfXv1t9wq1mSNSQNjt~TrI4-sOW3z4t1ObLmFsmG-JuJOAjfbZeJHnko1DRtZ3MpJamaj6aKY5NDK7eXE4w5TrE8U~yS5FV1dVURu3WVZ7ae3gBp5fC0smyMNb~dQ7Pak3-PAU~sdbXsg-V7Q__&Key-Pair-Id=APKAEIBAERJR2EXAMPLE
```

For more information, see [Use signed URLs](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/private-content-signed-urls.html) in the *Amazon CloudFront Developer Guide*.

## Options / Props

### Options

| Option | Type | Required | Description |
| --- | --- | --- | --- |
| `--url` | string | yes | The URL to be signed. It must be an absolute [http://](http://) or [https://](https://) URL without a fragment, with non-ASCII characters and spaces percent-encoded, and without the CloudFront signing parameters (Expires, Policy, Signature, Key-Pair-Id, Hash-Algorithm). |
| `--policy-resource` | string | no | An optional resource for the signed policy, which may contain `*` and `?` wildcards (for example `https://d111111abcdef8.cloudfront.net/videos/*`). The signature is then valid for every URL matching the resource, and –url is the URL it is applied to. Defaults to –url. |
| `--key-pair-id` | string | yes | The active CloudFront key pair Id for the key pair that you’re using to generate the signature. |
| `--private-key` | blob | yes | [file://path/to/your/private-key.pem]( file://path/to/your/private-key.pem) or fileb://path/to/your/private-key.pem. Both RSA and ECDSA (P-256) keys are supported in PEM format (PKCS#1, PKCS#8, or SEC1); the key type is detected automatically. |
| `--date-less-than` | string | yes | The expiration date and time. Supported formats include: YYYY-MM-DD (which means 0AM UTC of that day), YYYY-MM-DDThh:mm:ss (with default timezone as UTC), YYYY-MM-DDThh:mm:ss+hh:mm or YYYY-MM-DDThh:mm:ss-hh:mm (with offset), or EpochTime (which always means UTC). Do NOT use YYYYMMDD, because it will be treated as EpochTime. |
| `--date-greater-than` | string | no | An optional start date and time. It must be before –date-less-than. Supported formats include: YYYY-MM-DD (which means 0AM UTC of that day), YYYY-MM-DDThh:mm:ss (with default timezone as UTC), YYYY-MM-DDThh:mm:ss+hh:mm or YYYY-MM-DDThh:mm:ss-hh:mm (with offset), or EpochTime (which always means UTC). Do NOT use YYYYMMDD, because it will be treated as EpochTime. |
| `--ip-address` | string | no | An optional IPv4 address or IPv4 address range to allow client making the GET request from. Format: x.x.x.x/x or x.x.x.x |
| `--hash-algorithm` | string | no | The hash algorithm used to sign, either `SHA1` or `SHA256`. `SHA256` is recommended for its stronger security posture. RSA keys default to `SHA1`. ECDSA keys always use `SHA256` and cannot be used with `SHA1`. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/cloudfront/sign.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/cloudfront/sign.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options are listed in `## Options / Props` as a table; the source lists them as prose, so the text is kept verbatim in the Description column (extra lines joined with `<br>`) and the syntax blocks follow the table.
- The private key shown in the example is the documentation's truncated placeholder, not a usable key.
- The `--private-key` description links `file://path/to/your/private-key.pem` to itself; that is a placeholder path, not a navigable URL.

## Related

- [cli-service-customizations](./README.md)
- [cloudfront-sign-cookies](./cloudfront-sign-cookies.md)
