---
source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/message-template-intro
---

# Message Template Functions: Hash, String and Escape

Message template functions perform hashing, string manipulation, character escaping and other operations inside a message template. This page covers the hexadecimal and Base64 hash functions, the Base64 encode / decode, case conversion, substring and replace functions, and the character escape and encoding functions. It applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately).

## Signature / Usage

### Use a function in a template

```xml
<AssignMessage name="AM-Set-Custom-Response">
  <AssignTo createNew="false" type="response"/>
  <IgnoreUnresolvedVariables>true</IgnoreUnresolvedVariables>
  <Set>
    <Headers>
      <Header name="x-h1">Test header: {toLowerCase(foo.bar:FOO)}</Header>
    </Headers>
  </Set>
</AssignMessage>
```

If `foo.bar` resolves, its characters are lowercased; if it is unresolved, the default `FOO` is substituted and lowercased:

```text
Test header: foo
```

### Hash functions

```text
sha256Hex('abc')
```

Result:

```text
ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad
```

```text
sha256Base64('abc')
```

Result:

```text
ungWv48Bz+pBQUDeXa4iI7ADYaOWF3qctBD/YfIAFa0=
```

### Base64 decoding

```xml
<AssignMessage name="AM-Set-Custom-Response">
    <AssignTo createNew="false" type="response"/>
    <IgnoreUnresolvedVariables>true</IgnoreUnresolvedVariables>
    <Set>
       <Headers>
         <Header name="x-h1">Hello, {decodeBase64('d29ybGQK')}</Header>
       </Headers>
    </Set>
</AssignMessage>
```

### Escape JSON content

When a backend JSON response contains escaped quotes (`"Invalid value for \"logonId\" check your input."`), ExtractVariables removes the escapes and the custom payload becomes invalid JSON. Extract the value:

```xml
<ExtractVariables name="EV-BackendErrorResponse">
  <DisplayName>EV-BackendErrorResponse</DisplayName>
  <JSONPayload>
    <Variable name="standard.systemMessage">
      <JSONPath>$.user_message</JSONPath>
    </Variable>
  </JSONPayload>
</ExtractVariables>
```

Then escape it with `escapeJSON()` when you build the response payload:

```xml
<AssignMessage name="AM-SetStandardFaultResponse">
  <DisplayName>AM-SetStandardFaultResponse</DisplayName>
  <Set>
    <Payload contentType="application/json">
     {
       "systemMessage": "{escapeJSON(standard.systemMessage)}"
     }
    </Payload>
  </Set>
  <IgnoreUnresolvedVariables>true</IgnoreUnresolvedVariables>
  <AssignTo>response</AssignTo>
</AssignMessage>
```

The embedded quotes are escaped:

```text
{
  "systemMessage": "Invalid value for \"logonId\" check your input.",
}
```

### Escape / encode an HTML value

With a flow variable `food` whose value is `"bread" & "butter"`. The source's function table names the function `encodeHTML(string)`, while its example below calls `escapeHTML`; the source does not say which name the runtime accepts, so try the call in a test environment before relying on it:

```text
{escapeHTML(food)}
```

Results in:

```text
&quot;bread&quot; &amp; &quot;butter&quot;
```

### XML 1.1 character ranges

`escapeXML11()` removes characters that do not fit in:

```text
[#x1-#xD7FF] | [#xE000-#xFFFD] | [#x10000-#x10FFFF]
```

and escapes characters in these ranges:

```text
[#x1-#x8] | [#xB-#xC] | [#xE-#x1F] | [#x7F-#x84] | [#x86-#x9F]
```

## Options / Props

### Hash functions

Each takes one `string` argument: a literal in single quotes or a string flow variable.

| Function | Description |
|----------|-------------|
| `md5Hex(string)` | MD5 hash as a hexadecimal number. |
| `sha1Hex(string)` | SHA1 hash as a hexadecimal number. |
| `sha256Hex(string)` | SHA256 hash as a hexadecimal number. |
| `sha384Hex(string)` | SHA384 hash as a hexadecimal number. |
| `sha512Hex(string)` | SHA512 hash as a hexadecimal number. |
| `md5Base64(string)` | MD5 hash as a Base64 encoded value. |
| `sha1Base64(string)` | SHA1 hash as a Base64 encoded value. |
| `sha256Base64(string)` | SHA256 hash as a Base64 encoded value. |
| `sha384Base64(string)` | SHA384 hash as a Base64 encoded value. |
| `sha512Base64(string)` | SHA512 hash as a Base64 encoded value. |

### String functions

| Function | Description |
|----------|-------------|
| `encodeBase64(string)` | Encodes a string with Base64. `encodeBase64(value)` with `value` holding `abc` returns `YWJj`. |
| `decodeBase64(string)` | Decodes a Base64 string. `decodeBase64(value)` with `value` holding `aGVsbG8sIHdvcmxk` returns `hello, world`. |
| `toUpperCase(string)` | Converts a string to uppercase. |
| `toLowerCase(string)` | Converts a string to lowercase. |
| `substring(str,start_index,end_index)` | Returns the characters between the start and end index. `end_index` is optional; if omitted it is the end of the string. |
| `replaceAll(string,regex,value)` | Applies a regular expression and replaces every match with `value`. |
| `replaceFirst(string,regex,value)` | Replaces only the first occurrence of the regular expression match. |

### substring() examples (`alpha` = ABCDEFGHIJKLMNOPQRSTUVWXYZ, `seven` = 7)

| Message template expression | Result |
|-----------------------------|--------|
| `{substring(alpha,22)}` | `WXYZ` |
| `hello {substring(alpha,22)}` | `hello WXYZ` |
| `{substring(alpha,-4)}` | `WXYZ ` |
| `{substring(alpha,-8,-4)}` | `STUV` |
| `{substring(alpha,0,10)}` | `ABCDEFGHIJ` |
| `{substring(alpha,0,seven)}` | `ABCDEFG` |

### replaceAll() examples (`header` = `Bearer ABCDEFGHIJKLMNOPQRSTUVWXYZ-9993 `, `regex1` = `"^Bearer "`, `replacement` = `"TOKEN: "`)

| Message template expression | Result |
|-----------------------------|--------|
| `{replaceAll(header,'9993','')}` | `Bearer ABCDEFGHIJKLMNOPQRSTUVWXYZ-` |
| `{replaceAll(header,regex1,'')}` | `ABCDEFGHIJKLMNOPQRSTUVWXYZ-9993` |
| `{replaceAll(header,regex1,replacement)}` | `TOKEN: ABCDEFGHIJKLMNOPQRSTUVWXYZ-9993` |

### Character escape and encoding functions

Each takes one `string` argument (a literal in single quotes or a string flow variable).

| Function | Description |
|----------|-------------|
| `escapeJSON(string)` | Backslash-escapes double-quotes. |
| `escapeXML(string)` | Replaces angle brackets, apostrophe, double-quote and ampersands with the XML entities. Use for XML 1.0 documents. |
| `escapeXML11(string)` | Works like `escapeXML`, but for XML v1.1 entities. |
| `encodeHTML(string)` | Encodes apostrophe, angle brackets and ampersand. |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/message-template-intro (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Spaces are not allowed anywhere within function expressions, and string literals use single quotes.
- Base64 encoding is different from Base64URL: attempting to decode a Base64URL encoded string produces an empty string.
- XML 1.1 can represent certain control characters but not the null byte or unpaired Unicode surrogate codepoints, even after escaping.
- Source inconsistency: the function table lists `encodeHTML(string)`, but the usage example calls `escapeHTML(food)`; both are copied as the source writes them. Not verified against a running Apigee environment.
- Source inconsistency: the `escapeJSON()` result sample ends with a trailing comma after the `systemMessage` value; it is an output sample, not valid JSON as written.
- The source also shows the AssignMessage policy before `escapeJSON()` (producing the invalid `"Invalid value for "logonId" check your input."`), and AssignMessage examples for `encodeBase64` / case conversion; they are omitted here.
- The hash sections of the source also show `sha256Hex(str)` and `sha256Base64(str)` with a variable `str` set to `'abc'`; the result is identical to the literal form.

## Related

- [message-template-overview.md](./message-template-overview.md)
- [message-template-functions-time-hmac.md](./message-template-functions-time-hmac.md)
- [message-template-functions-other.md](./message-template-functions-other.md)
