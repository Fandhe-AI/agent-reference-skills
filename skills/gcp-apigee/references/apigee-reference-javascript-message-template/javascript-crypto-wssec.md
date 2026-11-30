---
source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/javascript-object-model
---

# JavaScript crypto Object: WS-Security Signing and Validation

`crypto.wsSecRsaSign()` signs a SOAP document with WS-Security using RSA keys and X.509 certificates and returns the signed payload. `crypto.wsSecRsaValidate()` validates the digital signature of such a document; Apigee validates that the arguments passed are valid. This page applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately).

## Signature / Usage

### Sign a SOAP document

```javascript
crypto.wsSecRsaSign(payload, options)
```

`payload` (String) is the SOAP document to sign; `options` (Object) holds the configuration. All option values can be literal strings or message templates (template characters `{` and `}`). The example assumes the private key and certificate are loaded into flow variables.

```javascript
var reqPayload = context.getVariable("request.content");
var signed = crypto.wsSecRsaSign(reqPayload,{
   private_key: '{private.key.pem}',
   certificate: '{public.cert.pem}',
   // elements_to_sign: 'wsa:Timestamp, soap:Body',
   signing_method: 'rsa-sha256',
   digest_method: 'sha256',
   key_identifier_type: 'X509_CERT_DIRECT',
   expiry: '120s'
});
var resPayload_signed = context.setVariable("request.content", signed);
```

The other key identifier types (`BST_DIRECT_REFERENCE`, `ISSUER_SERIAL`, `THUMBPRINT`) use the same code with a different `key_identifier_type`. The `KeyInfo` element of the signed document looks like this for each type.

`X509_CERT_DIRECT`:

```text
<KeyInfo> <!-- xmlns="http://www.w3.org/2000/09/xmldsig#" -->
  <X509Data>
    <X509Certificate>MIIEKjCCAxKgAwIBAgI....</X509Certificate>
  </X509Data>
</KeyInfo>
```

`BST_DIRECT_REFERENCE`:

```text
<KeyInfo> <!-- xmlns="http://www.w3.org/2000/09/xmldsig#" -->
  <wssec:SecurityTokenReference>
    <wssec:Reference
      URI="#ST-101"
      ValueType="http://docs.oasis-open.org/wss/2004/01/oasis-200401-wss-x509-token-profile-1.0#X509v3"/>
  </wssec:SecurityTokenReference>
</KeyInfo>
```

With `BST_DIRECT_REFERENCE` another element is placed into the WS-Security header, using the `wsu:Id` from the `KeyInfo` element, which provides the certificate as a `BinarySecurityToken`:

```text
<wssec:BinarySecurityToken
    EncodingType="http://docs.oasis-open.org/wss/2004/01/oasis-200401-wss-soap-message-security-1.0#Base64Binary"
    ValueType="http://docs.oasis-open.org/wss/2004/01/oasis-200401-wss-x509-token-profile-1.0#X509v3"
    wsu:Id="ST-101">MIIEKjCCAxKgAwIB...
</wssec:BinarySecurityToken>
```

`ISSUER_SERIAL`:

```text
<KeyInfo> <!-- xmlns="http://www.w3.org/2000/09/xmldsig#" -->
  <wssec:SecurityTokenReference wsu:Id="STR-102">
    <X509Data>
      <X509IssuerSerial>
        <X509IssuerName>CN=Test,O=Test,L=Test,ST=Test,C=US</X509IssuerName>
        <X509SerialNumber>1234567890</X509SerialNumber>
      </X509IssuerSerial>
    </X509Data>
  </wssec:SecurityTokenReference>
</KeyInfo>
```

`THUMBPRINT`:

```text
<KeyInfo> <!-- xmlns="http://www.w3.org/2000/09/xmldsig#" -->
  <wssec:SecurityTokenReference wsu:Id="STR-102">
    <wssec:KeyIdentifier 
      ValueType="http://docs.oasis-open.org/wss/oasis-wss-soap-message-security1.1#ThumbprintSHA1">XP+3...</wssec:KeyIdentifier>
  </wssec:SecurityTokenReference>
</KeyInfo>
```

### Validate a signed SOAP document

```javascript
crypto.wsSecRsaValidate(payload, options)
```

Embedded certificate: the signature block carries the certificate in `KeyInfo` (signed with `key_identifier_type` `X509_CERT_DIRECT` or `BST_DIRECT_REFERENCE`, or produced by other systems). You must provide the thumbprints of one or more trusted certificates; without them Apigee would validate the signature but not ensure the signer was trusted.

```javascript
var reqPayload = context.getVariable("request.content");
var isValid = crypto.wsSecRsaValidate(reqPayload, {
   accept_thumbprints_sha256: '2578afd28d1d16e6b8f1d3ddfd5be4ff683dd147afae8d7096c183309794bbd9',
   signing_method: 'rsa-sha256',
   digest_method: 'sha256'
   });
if (!isValid) {
  throw "invalid"
}
```

Externally provided certificate: the signature block only references the certificate (signed with `ISSUER_SERIAL` or `THUMBPRINT`, or produced by other systems), so the validation logic provides it. When you provide the certificate explicitly it is assumed that you trust it, so no list of trusted thumbprints is needed.

```javascript
var reqPayload = context.getVariable("request.content");
var isValid = crypto.wsSecRsaValidate(reqPayload, {
   certificate: '{public.cert.pem}',
   signing_method: 'rsa-sha256',
   digest_method: 'sha256'
   });
if (!isValid) {
  throw "invalid"
}
```

## Options / Props

### wsSecRsaSign() options

| Name | Required? | Description |
|------|-----------|-------------|
| `certificate` | Required | Certificate matching the private key in PEM format. |
| `private_key` | Required | Flow variable containing the private key in PEM format. |
| `c14_inclusive_elements` | Optional | Comma-separated list of namespace URIs (not prefixes) used to add an `InclusiveElements` element to the `CanonicalizationMethod` element. |
| `confirmation` | Optional | One of: a list of signature values in `SignatureConfirmation` elements to be signed (an element with the specified value is injected if not present); the string `\*all\*`, meaning any existing `SignatureConfirmation` elements in the source document are signed; an empty string, meaning an empty `SignatureConfirmation` element is injected. These confirmation signatures are in addition to the elements specified in `elements-to-sign`. |
| `digest_method` | Optional | Digest algorithm. Valid values are `sha1` or `sha256`. Defaults to `sha256`. |
| `ds_prefix` | Optional | Simple string used as the prefix for the namespace. |
| `elements_to_sign` | Optional | Array of XPath expressions for elements to sign (such as `["soapenv:Body"]`). |
| `expiry` | Optional | Values to inject in the `Expires` element of the `Timestamp`. Values like 120s, 10m and 4d mean 120 seconds, 10 minutes and 4 days. Defaults to no expiration. |
| `ignore_security_header_placement` | Optional | Boolean that specifies whether to check the placement of any existing `Security` header in the unsigned payload. Provided for compatibility with some legacy systems. Setting to `true` is not recommended because it can expose your API to signature wrapping attacks. Defaults to `false`. |
| `issuer_name_style` | Optional | Format of the issuer name. Valid values are `CN` or `DN`. |
| `key_identifier_type` | Optional | How the signed document encodes information about the signing key. Valid values are `BST_DIRECT_REFERENCE`, `ISSUER_SERIAL`, `RSA_KEY_VALUE`, `THUMBPRINT` and `X509_CERT_DIRECT`. Defaults to `BST_DIRECT_REFERENCE`. |
| `private_key_password` | Optional | Password key, if the private key is encrypted. |
| `signing_method` | Optional | Method used for signing. Valid values are `rsa-sha1` or `rsa-sha256`. Defaults to `rsa-sha1`; setting `rsa-sha256` is highly recommended. |
| `soap_version` | Optional | SOAP version. Valid versions are 1.1 and 1.2. Defaults to 1.1. |
| `transform_inclusive_elements` | Optional | Comma-separated list of namespace URIs (not prefixes) used to add an `InclusiveElements` element to the `Transform` element. |

### wsSecRsaValidate() options

| Name | Required? | Description |
|------|-----------|-------------|
| `accept_subject_cns` | Optional | Comma-separated list of common names (CNs) for the subject that are acceptable signers. If any signature is from a CN that does not match one of them, verification fails. |
| `accept_thumbprints` | Optional | Comma-separated list of SHA-1 thumbprints of the certs that are acceptable signers. If any signature is from a cert with a thumbprint that does not match, verification fails. Specify only one of `accept-thumbprints` or `accept-thumbprints-sha256`. At least one of these options is required if the `certificate` option is not provided. |
| `accept_thumbprints_sha256` | Optional | Comma-separated list of SHA-256 thumbprints of the certs that are acceptable signers. Same failure rule and same "only one of" and "at least one" rules as `accept_thumbprints`. |
| `certificate` | Optional | Certificate that provides the public key to verify the signature. Required and used only if `KeyInfo` in the signed document does not explicitly provide the certificate. |
| `digest_method` | Optional | Supported digest method. Valid values are `sha1` or `sha256`. If omitted, the digest method is not checked. |
| `ignore_certificate_expiry` | Optional | Boolean that specifies whether to ignore the validity dates on the provided certificate. Useful for testing. Defaults to `false`. |
| `ignore_expiry` | Optional | Boolean that specifies whether to ignore the `Timestamp/Expires` field when evaluating validity. Defaults to `false`. |
| `ignore_security_header_placement` | Optional | Boolean that specifies whether to check the placement of the security header in the signed payload. Provided for compatibility with some legacy systems. Setting to `true` is not recommended because it can expose APIs to signature wrapping attacks. Defaults to `false`. |
| `issuer_name_dn_comparison` | Optional | Method used to determine whether two issuer names refer to the same entity. Applies only if the signed document includes `KeyInfo` that wraps `X509IssuerSerial` and `issuer-name-style` is `DN` (the default). One of `string`, `normal`, `reverse`, `unordered`. Defaults to `string`. |
| `issuer_name_dn_comparison_exclue_numeric_oids` | Optional | Method used to determine whether the two issuer names refer to the same entity. Applies only if the signed document includes `KeyInfo` that wraps `X509IssuerSerial`, `issuer-name-style` is `DN` (the default) and `issuer-name-dn-comparison` is `normal`, `reverse` or `unordered`. |
| `issuer_name_style` | Optional | Format of the issuer name. Used only if the signed document includes a `KeyInfo` that wraps `X509IssuerSerial`. Valid values include `CN` or `DN`. |
| `max_lifetime` | Optional | Maximum lifetime of the signed document, for example 120s, 10m or 4d. Requires the `Timestamp` to include a `Created` and an `Expires` element. Defaults to no maximum lifetime. |
| `require_expiry` | Optional | Boolean that specifies whether an expiry is required in the timestamp. The source recommends leaving it `true`. Defaults to `true`. |
| `required_sign_elements` | Optional | Comma-separated or space-separated list of `prefix:Tag` forms for elements that must be signed. Defaults to `soap:Body, wsu:Timestamp`. Set to `wsu:Timestamp` to require only the timestamp signature, or `soap:Body` for only the body. Prefix and tag are case sensitive. Leave the default unless you have a specific reason. |
| `signing_method` | Optional | Signing method that must match the one in the signed document. Valid values are `rsa-sha1` or `rsa-sha256`. If omitted, the signing method is not checked. |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/javascript-object-model (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Permissive options: `ignore_security_header_placement: true` (sign and validate), `ignore_certificate_expiry: true` and `ignore_expiry: true` (validate) turn off checks; the source says the placement option can expose APIs to signature wrapping attacks and that the expiry ignores are useful for testing. The sign default `signing_method` is `rsa-sha1`, which the source says to override with `rsa-sha256`.
- Validate without `certificate` only with trusted thumbprints (`accept_thumbprints` / `accept_thumbprints_sha256`); the embedded certificate example pins a SHA-256 thumbprint for that reason.
- Private keys are loaded from flow variables (`{private.key.pem}`); the source does not say how to protect them.
- Source spelling kept verbatim: `issuer_name_dn_comparison_exclue_numeric_oids` is written that way in the option table, and the table text for the thumbprint options writes `accept-thumbprints` with hyphens while the option names use underscores. The option table of `wsSecRsaValidate` also writes its template characters as `'{'` and `''}'`. Not verified against a running Apigee environment.
- The sign sample comments out `elements_to_sign`; the source shows the form `'wsa:Timestamp, soap:Body'` there while the option table describes an array of XPath expressions.
- The `KeyInfo` and `BinarySecurityToken` output samples are XML fragments with undeclared namespace prefixes, so they are tagged `text`.

## Related

- [javascript-crypto-hash-date.md](./javascript-crypto-hash-date.md)
- [javascript-object-model.md](./javascript-object-model.md)
