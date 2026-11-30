---
source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/message-template-intro
---

# Message Template Functions: xpath() and jsonPath()

`xpath()` applies an XPath expression to an XML variable; `jsonPath()` evaluates a JSON Path expression (RFC 9535) against a JSON variable. Both return an empty string if the expression does not match. This page applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately).

## Signature / Usage

### xpath()

```text
xpath(xpath_expression,xml_string[,datatype])
```

With these context variables:

```text
xml = "<tag><tagid>250397</tagid><readerid>1</readerid><rssi>74</rssi><date>2019/06/15</date></tag>"
xpath = "/tag/tagid"
```

```xml
<AssignMessage>
  <AssignVariable>
    <Name>extracted_tag</Name>
    <Template>{xpath(xpath,xml)}</Template>
  </AssignVariable>
</AssignMessage>
```

The function returns `<tagid>250397</tagid>`, which is placed in `extracted_tag`.

### xpath() with XML namespaces

Append additional parameters of the form `prefix:namespaceuri`. This selects the child element of a SOAP body:

```xml
<AssignMessage>
  <AssignVariable>
    <Name>soapns</Name>
    <Value>soap:http://schemas.xmlsoap.org/soap/envelope/</Value>
  </AssignVariable>
  <AssignVariable>
    <Name>xpathexpression</Name>
    <Value>/soap:Envelope/soap:Body/*</Value>
  </AssignVariable>
  <AssignVariable>
    <Name>extracted_element</Name>
    <Template>{xpath(xpathexpression,xml,soapns)}</Template>
  </AssignVariable>
</AssignMessage>
```

Use a variable rather than a string literal for XPath expressions with special characters:

```text
{xpath(xpathexpression,xml,ns1)}
```

### xpath() with a return type

`count()` returns a number, and a comparison returns a boolean:

```text
count(//Record/Fields/Pair)
```

```text
count(//Record/Fields/Pair)>0
```

```text
{xpath(expression,xml,'number')}
{xpath(expression,xml,'boolean')}
```

### jsonPath()

```text
jsonPath(json-path,json-var,want-array)
```

Message template, with the JSON Path expression in the variable `the_path` (containing `$.results[?(@.name == "Mae West")].address.line1`), because the expression has spaces and special characters that are not allowed in a function literal:

Adapted (not in the official docs): the literal `'$.results[?(@.name == "Mae West")].address.line1'` was moved into the variable `the_path`.

```text
The address is {jsonPath(the_path,the_json_variable)}
```

with `the_json_variable` containing:

```json
{
  "results" : [
    {
      "address" : {
        "line1" : "18250 142ND AV NE",
        "city" : "Woodinville",
        "state" : "Washington",
        "zip" : "98072"
      },
      "name" : "Fred Meyer"
    },
    {
      "address" : {
        "line1" : "1060 West Addison Street",
        "city" : "Chicago",
        "state" : "Illinois",
        "zip" : "60613"
      },
      "name" : "Mae West"
    }
  ]
}
```

The result:

```text
The address is 1060 West Addison Street
```

Return the full array by passing `true` as the third parameter:

```text
{jsonPath('$.config.quota[?(@.operation=="ManageOrder")].appname',the_json_variable,true)}
```

With `the_json_variable` containing:

```json
{
  "config": {
    "quota": [
      {
        "appname": "A",
        "operation": "ManageOrder",
        "value": "900"
      },
      {
        "appname": "B",
        "operation": "ManageOrder",
        "value": "1000"
      },
      {
        "appname": "B",
        "operation": "SubmitOrder",
        "value": "800"
      }
    ]
  }
}
```

the result is:

```text
["A","B"]
```

Use a variable for the query (`the_query` containing `$.config.quota[?(@.operation=="ManageOrder")].appname`) so it can be built at runtime. With `operationname` set to `ManageOrder`, this policy sets `the_query`:

```xml
<AssignMessage>
    <AssignVariable>
      <Name>the_query</Name>
      <Template>$.config.quota[?(@.operation=="{operationname}")].appname</Template>
    </AssignVariable>
  </AssignMessage>
```

The template `{jsonPath(the_query,the_json_variable,true)}` then returns `["A","B"]`. The template splices `operationname` into the query, so a value containing `"` or `)]` changes the JSON Path expression: set `operationname` only from a trusted source, or check it against an allowlist (for example with a `JavaRegex` Condition, see flow-variables-and-conditions.md) before this policy runs.

## Options / Props

### xpath() arguments

| Argument | Description |
|----------|-------------|
| `xpath_expression` | An XPath expression. |
| `xml_string` | A flow variable or string containing XML. |
| `datatype` | Optional. Desired return type: `nodeset`, `node`, `number`, `boolean` or `string`. Default `nodeset`, which is usually the right choice. |

Up to 10 additional namespace parameters can be added. If the third parameter contains a colon it is interpreted as a namespace argument; otherwise it is the desired return type, and a value that is not one of the valid types (ignoring case) makes `xpath()` return a nodeset.

### jsonPath() arguments

| Argument | Required? | Description |
|----------|-----------|-------------|
| `json-path` | Required | (String) A JSON Path expression. |
| `json-var` | Required | (String) A flow variable or string containing JSON. |
| `want-array` | Optional | (String) If `true` and the result set is an array, all array elements are returned. If set to any other value or omitted, only the zeroth element of a result array is returned. Ignored if the result set is not an array. |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/message-template-intro (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Variables can be used for any of the arguments; fixed strings are enclosed in single quotes. Spaces are not allowed within function expressions and special characters in literals should be avoided, so keep XPath and JSON Path expressions with special characters in variables.
- By default `jsonPath` assumes a single value for string interpolation and returns only the zeroth element of an array result.
- The `the_query` variable can be assigned with the `<AssignVariable>` element of the AssignMessage policy (https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/assign-message-policy). Placing a runtime variable (`{operationname}`) inside the JSON Path expression builds the query from request data; the source does not discuss validating that value.
- The source's `count(...)>0` example shows a bare `>` inside a text block.
- JSON Path is described by https://www.rfc-editor.org/rfc/rfc9535.html.
- Corrected from the official docs: the `jsonPath()` example passes the literal `'$.results[?(@.name == "Mae West")].address.line1'`, which has spaces and special characters, contradicting the rule that function expressions contain no spaces and that such expressions belong in variables; it reads the expression from `the_path`.

## Related

- [message-template-overview.md](./message-template-overview.md)
- [message-template-functions-other.md](./message-template-functions-other.md)
