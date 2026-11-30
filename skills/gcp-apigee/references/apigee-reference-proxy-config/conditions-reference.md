---
source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/conditions-reference
---

# Conditions reference

Syntax of Apigee conditional statements: structure, where they are used (policy steps, flows, route rules), path expressions, operators, operands, null handling and literals. Conditions are boolean and always evaluate to `true` or `false`. Applies to Apigee and Apigee hybrid (Apigee Edge is documented separately).

## Signature / Usage

### Structure

```xml
<Condition>variable.name operator "value"</Condition>
```

```xml
<Condition>request.verb = "GET"</Condition>
```

Combine conditions with `AND` (both must be true):

```xml
<Condition>(proxy.pathsuffix MatchesPath "/statuses") and (request.verb = "GET")</Condition>
```

### Policy execution

```xml
<Step>
  <Condition>request.header.accept = "application/json"</Condition>
  <Name>XMLToJSON</Name>
</Step>
```

### Flow execution

Only named flows run conditionally; PreFlow and PostFlow run for every transaction.

```xml
<Flow name="GetRequests">
  <Condition>request.verb = "GET"</Condition>
  <Request>
    <Step>
      <Condition>request.path MatchesPath "/statuses/**"</Condition>
      <Name>StatusesRequestPolicy</Name>
    </Step>
  </Request>
  <Response>
    <Step>
      <Condition>(response.status.code = 503) or (response.status.code = 400)</Condition>
      <Name>MaintenancePolicy</Name>
    </Step>
  </Response>
</Flow>
```

### Target endpoint route selection

```xml
<RouteRule name="default">
 <!--this routing executes if the header indicates that this is an XML call. If true, the call is routed to the endpoint XMLTargetEndpoint-->
  <Condition>request.header.Content-Type = "text/xml"</Condition>
  <TargetEndpoint>XmlTargetEndpoint</TargetEndpoint>
</RouteRule>
```

### Literals

Besides string and numeric literals, `null`, `true` and `false` can be used, for example `request.header.host is null` and `flow.cachehit is true`.

## Options / Props

### Path expressions

`*` matches a single path element, `**` multiple URI levels. `{name}` matches a single element for readability only and does not populate a flow variable. `%` is an escape character: the pattern `%{user%}` matches `{user}` but not `user`.

| Pattern | Sample URI paths matched |
| --- | --- |
| `/*/a/` | `/x/a/` or `/y/a/` |
| `/*/a/*` | `/x/a/b` or `/y/a/foo` |
| `/*/a/**` | `/x/a/b/c/d` |
| `/*/a/{reader}/feed/` | `/x/a/b/feed/` or `/y/a/foo/feed/` |
| `/a/**/feed/**` | `/a/b/feed/rss/1234` |

### Operators

Use the symbol or the word.

| Symbol | Word | Description |
| --- | --- | --- |
| `!` | `Not`, `not` | Unary operator (takes a single input) |
| `=` | `Equals`, `Is` | Equals to (case sensitive) |
| `!=` | `NotEquals`, `IsNot` | Not equals (case sensitive) |
| `:=` | `EqualsCaseInsensitive` | Equals but is case insensitive |
| `>` or `&gt;` | `GreaterThan` | Greater than. In the Apigee UI, `>` is converted to `&gt;` |
| `>=` or `&gt;=` | `GreaterThanOrEquals` | Greater than or equal to. In the Apigee UI, `>=` is converted to `&gt;=` |
| `&lt;` | `LesserThan` | Lesser than. The Apigee UI does not support the literal `<` |
| `&lt;=` | `LesserThanOrEquals` | Lesser than or equal to. The Apigee UI does not support the literal `<=` |
| `&&` | `And`, `and` | And |
| `\|\|` | `Or` | Not case sensitive: `OR`, `Or` and `or` are all valid |
| `()` | — | Groups an expression |
| `~~` | `JavaRegex` | Matches a `javax.util.regex` compliant regular expression; case-sensitive |
| `~` | `Matches`, `Like` | Matches a glob-style pattern using the `*` wildcard; case-sensitive |
| `~/` | `MatchesPath`, `LikePath` | Matches a path expression; case-sensitive |
| `=\|` | `StartsWith` | Matches the first characters of a string; case-sensitive |

### Operand type adaptation

Numeric operands are integers unless terminated with `f` or `F` (float, `3.142f`), `d` or `D` (double, `3.142d`), `l` or `L` (long, `12321421312L`). A dash means the comparison is not performed and the result is `false`.

| RHS LHS | Boolean | Integer | Long | Float | Double | String | Comparable | Object |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Boolean | Boolean | Integer | Long | Float | Double | String | — | - |
| Integer | Integer | Integer | Long | Float | Double | String | Comparable | - |
| Long | Long | Long | Long | Float | Double | String | Comparable | - |
| Float | Float | Float | Float | Float | Double | String | Comparable | - |
| Double | Double | Double | Double | Double | Double | String | Comparable | - |
| String | String | String | String | String | String | String | Comparable | - |
| Comparable | Comparable | Comparable | Comparable | Comparable | Comparable | Comparable | Comparable | - |
| Object | - | - | - | - | - | - | - | - |

### Null operands

| Operator | LHS null | RHS null | LHS and RHS null |
| --- | --- | --- | --- |
| `=`, `==`, `:=` | false | false | true |
| `=\|` | false | false | false |
| `!=` | true | true | false |
| `>` or `&gt;` | true | false | false |
| `>=` or `&gt;=` | false | true | true |
| `&lt;` | true | false | false |
| `&lt;=` | true | false | true |
| `~` | false | N/A | false |
| `~~` | false | N/A | false |
| `!~` | true | false | false |
| `~/` | false | N/A | false |

## Notes

- Applies to Apigee and Apigee hybrid; Apigee Edge is documented separately.
- Operator restrictions: operators cannot be variable names; a space is required before and after an operator; to include an operator in a variable name, enclose the name in single quotes (for example `'request.header.help!me'`); arithmetic operators (`+ * - / %`) are not supported; Java precedence is used; regular expressions follow `java.util.regex`.
- Operands are adapted to a common type before comparison: with a response status code of `404`, `response.status.code = "400"` and `response.status.code = 400` are equivalent.
- The source's closing "Examples" section repeats the route and step snippets above and adds a flow example that uses `response.verb="GET"` and `request.path ~ "/statuses/**"`; it is omitted here (the earlier flow example uses `request.verb = "GET"` and `MatchesPath`). `response.verb` is not listed in the flow variables reference; left unresolved.
- Built-in variables are listed in the flow variables reference; custom variables are set with the ExtractVariables policy. The source also links a tutorial on pattern matching in conditionals.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/conditions-reference (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [variables-reference.md](./variables-reference.md)
- [api-proxy-configuration-reference.md](./api-proxy-configuration-reference.md)
