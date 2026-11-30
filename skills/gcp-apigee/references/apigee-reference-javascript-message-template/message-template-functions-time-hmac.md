---
source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/message-template-intro
---

# Message Template Functions: Time Format and HMAC

The time format functions return a string representation of a time. The HMAC calculation functions are an alternative to the HMAC policy for computing an HMAC, and are handy for cascaded HMAC calculations where the output of one HMAC is the key of the next. This page applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately).

## Signature / Usage

### Compute an HMAC-256 and assign it to a flow variable

```xml
<AssignMessage name='AM-HMAC-1'>
  <AssignVariable>
    <Name>valueToSign</Name>
    <Template>{request.header.apikey}.{request.header.date}</Template>
  </AssignVariable>
  <AssignVariable>
    <Name>hmac_value</Name>
    <Template>{hmacSha256(private.secretkey,valueToSign)}</Template>
  </AssignVariable>
</AssignMessage>
```

### Cascaded HMAC for AWS Signature v4

The five levels of cascaded HMAC used to calculate an AWS Signature v4 signature. The intermediate keys are derived from the AWS secret access key, so they are stored in `private.` variables, which do not appear in Debug sessions. The flow variables `aws_region`, `aws_service` and `stringToSign` are not set by this policy; an earlier policy in the flow must set them (the region and service names, and the string to sign built from the request as AWS Signature v4 requires).

Adapted (not in the official docs): the variables `FirstKey`, `DateKey`, `DateRegionKey`, `DateRegionServiceKey` and `SigningKey` renamed to `private.FirstKey`, `private.DateKey`, `private.DateRegionKey`, `private.DateRegionServiceKey` and `private.SigningKey`.

```xml
<AssignMessage name='AM-HMAC-AWS-1'>
  <!-- 1 -->
  <AssignVariable>
    <Name>DateValue</Name>
    <Template>{timeFormatUTCMs('yyyyMMdd',system.timestamp)}</Template>
  </AssignVariable>
  <!-- 2 -->
  <AssignVariable>
    <Name>private.FirstKey</Name>
    <Template>AWS4{private.secret_aws_access_key}</Template>
  </AssignVariable>
  <!-- 3 -->
  <AssignVariable>
    <Name>private.DateKey</Name>
    <Template>{hmacSha256(private.FirstKey,DateValue,'utf-8','base16')}</Template>
  </AssignVariable>
  <!-- 4 -->
  <AssignVariable>
    <Name>private.DateRegionKey</Name>
    <Template>{hmacSha256(private.DateKey,aws_region,'base16','base16')}</Template>
  </AssignVariable>
  <!-- 5 -->
  <AssignVariable>
    <Name>private.DateRegionServiceKey</Name>
    <Template>{hmacSha256(private.DateRegionKey,aws_service,'base16','base16')}</Template>
  </AssignVariable>
  <!-- 6 -->
  <AssignVariable>
    <Name>private.SigningKey</Name>
    <Template>{hmacSha256(private.DateRegionServiceKey,'aws4_request','base16','base16')}</Template>
  </AssignVariable>
  <!-- 7 -->
  <AssignVariable>
    <Name>aws4_hmac_value</Name>
    <Template>{hmacSha256(private.SigningKey,stringToSign,'base16','base16')}</Template>
  </AssignVariable>
</AssignMessage>
```

## Options / Props

### Time format functions

`timeFormatUTC` and `timeFormatUTCMs` return the time formatted in UTC. For `timeFormat` and `timeFormatMs` the source gives both "Returns the date formatted in UTC" and the deprecated behaviour "Returns the date formatted in the local time zone", and its example outputs below for these two functions are in local time (Pacific); use the `UTC` functions when the result must be UTC.

| Function | Description |
|----------|-------------|
| `timeFormat(format,str)` | Returns the date formatted in UTC. DEPRECATED: Returns the date formatted in the local time zone. |
| `timeFormatMs(format,str)` | Returns the date formatted in UTC. DEPRECATED: Returns the date formatted in the local time zone. |
| `timeFormatUTC(format,str)` | Returns the date formatted in UTC. |
| `timeFormatUTCMs(format,str)` | Returns the date formatted in UTC. |

| Argument | Description |
|----------|-------------|
| `format` | A date/time format string: a literal in single quotes or a string variable. Use a variable instead of a literal when the format includes a colon. |
| `str` | A string or string flow variable with a time value, in seconds since epoch, or milliseconds since epoch for the `Ms` functions. |

### Time format examples

Adapted (not in the official docs): the two `fmt2` outputs use hyphens between hours, minutes and seconds, as the `HH-mm-ss` pattern produces.

Values: `epoch_time_ms = 1494390266000`, `epoch_time = 1494390266`, `fmt1 = yyyy-MM-dd`, `fmt2 = yyyy-MM-dd HH-mm-ss`, `fmt3 = yyyyMMddHHmmss`; the local timezone is assumed to be Pacific.

| Function | Output |
|----------|--------|
| `timeFormatMs(fmt1,epoch_time_ms)` | `2017-05-09` |
| `timeFormat(fmt1,epoch_time)` | `2017-05-09` |
| `timeFormat(fmt2,epoch_time)` | `2017-05-09 21-24-26` |
| `timeFormat(fmt3,epoch_time)` | `20170509212426` |
| `timeFormatUTC(fmt1,epoch_time)` | `2017-05-10` |
| `timeFormatUTC(fmt2,epoch_time)` | `2017-05-10 04-24-26` |
| `timeFormatUTC(fmt3,epoch_time)` | `20170510042426` |

### HMAC functions

Syntax of each: `<function>(key,valueToSign[,keyencoding[,outputencoding]])`.

| Function | Description |
|----------|-------------|
| `hmacSha224` | Computes an HMAC with the SHA-224 hash function. |
| `hmacSha256` | Encodes an HMAC with the SHA-256 hash function. |
| `hmacSha384` | Encodes an HMAC with the SHA-384 hash function. |
| `hmacSha512` | Encodes an HMAC with the SHA-512 hash function. |
| `hmacMd5` | Encodes an HMAC with the MD5 hash function. |
| `hmacSha1` | Encodes an HMAC with the SHA-1 encryption algorithm. |

| Argument | Required? | Description |
|----------|-----------|-------------|
| `key` | Required | The secret key, encoded as a string, used to compute the HMAC. |
| `valueToSign` | Required | The message to sign; should be a string. |
| `keyencoding` | Optional | Decoding applied to the secret key string. Valid values: `hex`, `base16`, `base64`, `utf-8`. Default: `utf-8`. |
| `outputencoding` | Optional | Encoding of the output. Valid values: `hex`, `base16`, `base64` (case insensitive; `hex` and `base16` are synonyms). Default: `base64`. |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/message-template-intro (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Deprecated: for `timeFormat()` and `timeFormatMs()` the source states "DEPRECATED: Returns the date formatted in the local time zone."
- Colons inside time format string literals (such as "HH:mm:ss") interfere with default values in message templates; use variables instead of literals for formats that involve colons. Spaces are not allowed anywhere within function expressions.
- Security note from the source: SHA-1 and MD-5 are included for completeness, but Google recommends that people do not use these hashes.
- In both HMAC examples the key comes from private variables (`private.secretkey`, `private.secret_aws_access_key`); the source does not say how those variables are populated or protected.
- The source numbers the AWS example as five levels, while the sample has seven numbered `AssignVariable` steps; the code is copied as written.
- The HMAC policy is documented at https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/hmac-policy.
- Corrected from the official docs: the AWS example stores `FirstKey` (`AWS4` plus the secret access key) and the derived keys `DateKey`, `DateRegionKey`, `DateRegionServiceKey` and `SigningKey` in ordinary flow variables, which appear in Debug sessions. They are renamed with the `private.` prefix, as the BasicAuthentication policy does for decrypted credentials (see basic-authentication-policy.md).
- Corrected from the official docs: the time format examples give `timeFormat(fmt2,epoch_time)` as `2017-05-09 21:24:26` and `timeFormatUTC(fmt2,epoch_time)` as `2017-05-10 04:24:26`, while `fmt2` is `yyyy-MM-dd HH-mm-ss` (https://docs.cloud.google.com/apigee/docs/api-platform/reference/message-template-intro); the outputs are written with hyphens to match the pattern.
- Source inconsistency: the source introduces the time format functions with "Return the time formatted in UTC.", lists `timeFormat` / `timeFormatMs` as "Returns the date formatted in UTC. DEPRECATED: Returns the date formatted in the local time zone.", and computes their example outputs with "the local timezone is assumed to be Pacific". The section text states both.

## Related

- [message-template-functions-hash-string.md](./message-template-functions-hash-string.md)
- [message-template-functions-other.md](./message-template-functions-other.md)
- [javascript-crypto-hash-date.md](./javascript-crypto-hash-date.md)
