---
source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/javascript-object-model
---

# JavaScript crypto Object: Hashes and Date Formatting

The `crypto` object adds basic, high-performance hashing and date/time formatting to the Apigee JavaScript object model. It has global scope in the API proxy flow. This page applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately).

## Signature / Usage

### SHA-1 object (the same pattern applies to SHA-256, SHA-512 and MD5)

Create a new SHA-1 object:

```javascript
var _sha1 = crypto.getSHA1();
```

Update it (the `value` parameter is any string):

```javascript
_sha1.update(value);
```

```javascript
_sha1.update("salt_value");

_sha1.update("some text");
```

Return the object as a hex string:

```javascript
var _hashed_token = _sha1.digest();
```

Return the object as a base64 string:

```javascript
var _hashed_token = _sha1.digest64();
```

### getHash()

```javascript
var _hash1 = crypto.getHash('MD5');

var _hash2 = crypto.getHash('SHA-1');

var _hash3 = crypto.getHash('SHA-256');

var _hash4 = crypto.getHash('SHA-512');
```

### crypto.dateFormat()

Returns a date in string format.

```javascript
crypto.dateFormat(format, [timezone], [time])
```

The format is a `java.text.SimpleDateFormat` pattern, so the year is `yyyy` and the day of month is `dd`; `YYYY` is the week year and `DD` the day of the year. Get the current time, down to milliseconds:

Adapted (not in the official docs): the pattern `YYYY-MM-DD` changed to `yyyy-MM-dd`.

```javascript
var _now = crypto.dateFormat('yyyy-MM-dd HH:mm:ss.SSS');
```

Get the current time for the Pacific Time Zone:

Adapted (not in the official docs): the pattern `YYYY-MM-DD` changed to `yyyy-MM-dd`.

```javascript
var _pst = crypto.dateFormat('yyyy-MM-dd HH:mm:ss.SSS','PST');
```

Get the value of ten seconds from now:

Adapted (not in the official docs): the pattern `YYYY-MM-DD` changed to `yyyy-MM-dd`.

```javascript
var _timeNow = Number(context.getVariable('system.timestamp'));
var tenSeconds = crypto.dateFormat('yyyy-MM-dd HH:mm:ss.SSS','PST', _timeNow + 10 * 1000);
```

Additional patterns from the source:

```javascript
var _pst = crypto.dateFormat('M');
```

```javascript
var _pst = crypto.dateFormat('EEE, d MMM yyyy HH:mm:ss Z');
```

```javascript
var _pst = crypto.dateFormat("yyyy-MM-dd'T'HH:mm:ss.SSSZ");
```

### Sample with crypto

Adapted (not in the official docs): the source assigns the timestamp string to `unhashed_token` but then hashes `unhashedToken` (declared as an empty string); the assignment now uses `unhashedToken` so the hashed value contains the timestamp and host. The pattern `YYYY-MM-DD` changed to `yyyy-MM-dd`, and the salt is read from the private variable `private.salt` (for example loaded from an environment-scoped KVM) instead of falling back to a hard-coded value; the script throws when it is missing.

```javascript
try {
    // get values to use with hash functions
    var salt = context.getVariable("private.salt");
    if (!salt) {
        throw 'Missing salt';
    }
    var host = context.getVariable("request.header.Host");
    var unhashedToken = "";

    var _timeNow = Number(context.getVariable('system.timestamp'));
    var now = crypto.dateFormat('yyyy-MM-dd HH:mm:ss.SSS','PST', _timeNow);
    unhashedToken = "|" + now + "|" + host

    // generate a hash with the unhashedToken:
    var sha512 = crypto.getSHA512();
    sha512.update(salt);
    sha512.update(unhashedToken);

    // convert to base64
    var base64Token = sha512.digest64();

    // set headers
    context.setVariable("request.header.now", now);
    context.setVariable("request.header.token", base64Token);

} catch(e) {
    throw 'Error in Javascript';
}
```

## Options / Props

### Hash objects

| Algorithm | Create | Update | Hex string | Base64 string |
|-----------|--------|--------|------------|---------------|
| SHA-1 | `crypto.getSHA1()` | `_sha1.update(value)` | `_sha1.digest()` | `_sha1.digest64()` |
| SHA-256 | `crypto.getSHA256()` | `_sha256.update(value)` | `_sha256.digest()` | `_sha256.digest64()` |
| SHA-512 | `crypto.getSHA512()` | `_sha512.update(value)` | `_sha512.digest()` | `_sha512.digest64()` |
| MD5 | `crypto.getMD5()` | `_md5.update(value)` | `_md5.digest()` | `_md5.digest64()` |

### crypto.dateFormat() parameters

| Name | Type | Description |
|------|------|-------------|
| `format` | String | The underlying implementation is `java.text.SimpleDateFormat`. For example `'yyyy-MM-dd HH:mm:ss.SSS'` (the source writes `'YYYY-MM-DD HH:mm:ss.SSS'`, which is week year and day of year). |
| `timezone` | String, optional | The underlying implementation is `java.util.TimeZone`. Default: UTC. |
| `time` | Number, optional | A Unix timestamp value to format. Default: current time. |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/javascript-object-model (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the sample wrote `unhashed_token = "|" + now + "|" + host` while the declared variable and the `sha512.update(unhashedToken)` call use `unhashedToken`; the original assignment therefore left the hashed token empty.
- The source says the crypto functions support hashing only, with no support for 2-way encryption; the same source also documents `crypto.dateFormat()` and WS-Security signing and validation (`crypto.wsSecRsaSign()`, `crypto.wsSecRsaValidate()`, see javascript-crypto-wssec.md). There is no two-way encryption. Apigee recommends using the `crypto` object for basic cryptographic functions in JavaScript running on Apigee.
- `update()` takes a String; the SHA-256, SHA-512 and MD5 sections of the source repeat the SHA-1 pattern with their own variable names (shown in the table).
- Corrected from the official docs: the sample reads `var salt = context.getVariable("salt") || 'SomeHardCodedSalt';`, so it hashes with a hard-coded salt when the variable is missing. It reads `private.salt` and throws when it is missing; keep the salt in an environment-scoped KVM like other secrets (using-jwt-oauth.md). SHA-1 and MD5 are available here; for HMAC-based signing see the message template HMAC functions.
- The source also points to the `java.text.SimpleDateFormat` documentation for the full list of date/time pattern characters.
- Corrected from the official docs: every `crypto.dateFormat()` example and the parameter table use `YYYY-MM-DD HH:mm:ss.SSS`. In `java.text.SimpleDateFormat`, `Y` is the week year and `D` the day in year, so the result is wrong around the new year and after the first month; the examples use `yyyy-MM-dd`, as the other examples on the page (`"yyyy-MM-dd'T'HH:mm:ss.SSSZ"`) do.

## Related

- [javascript-crypto-wssec.md](./javascript-crypto-wssec.md)
- [javascript-object-model.md](./javascript-object-model.md)
- [message-template-functions-time-hmac.md](./message-template-functions-time-hmac.md)
