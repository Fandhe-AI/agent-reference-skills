---
source: https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/flow-variables-and-conditions
---

# Flow Variables and Conditions

Conditions evaluate flow variables to apply Flows, Steps and RouteRules dynamically, without code. This page applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately). It covers the `<Condition>` syntax, the operators `=`, `Matches`, `JavaRegex` and `MatchesPath`, conditional flows for backend API resources, and sample conditions.

## Signature / Usage

### Condition syntax

```xml
<Condition>VARIABLE_NAME OPERATOR "VALUE"</Condition>
```

Conditions attach to a Flow, a Step or a RouteRule. A condition on a Flow creates a conditional Flow that executes only when the condition is true.

```xml
<Flows>
  <Flow name="ExecuteForGETs">
    <Condition>request.verb="GET"</Condition>
  </Flow>
  <Flow name="ExecuteForPOSTs">
    <Condition>request.verb="POST"</Condition>
  </Flow>
</Flows>
```

A condition on a policy Step (the VerifyAPIKey policy runs only for a `POST`):

```xml
<PreFlow name="PreFlow">
    <Request>
        <Step>
            <Condition>request.verb equals "POST"</Condition>
            <Name>VerifyApiKey</Name>
        </Step>
    </Request>
</PreFlow>
```

### Example: convert XML to JSON only for some clients

The `Convert-for-devices` flow runs the `ConvertToJSON` (XMLToJSON) policy when the `User-Agent` header equals `Mozilla`. Otherwise the XML response is returned unmodified.

```xml
<Flows>
  <Flow name="Convert-for-devices">
  <Condition>(request.header.User-Agent = "Mozilla")</Condition>
    <Response>
      <Step><Name>ConvertToJSON</Name></Step>
    </Response>
  </Flow>
</Flows>
```

### Pattern matching

`Matches` compares a literal or a `*` wildcard (zero or more characters, case-sensitive, `%` escapes reserved characters such as `%*`):

```xml
<PreFlow name="PreFlow">
  <Request>
    <Step>
      <Condition>(proxy.pathsuffix Matches "/cat")</Condition>
      <Name>SomePolicy</Name>
    </Step>
  </Request>
  <Response/>
</PreFlow>
```

`JavaRegex` follows `java.util.regex` and tests the entire subject string (so `[a-z]` does not match `abc`, but `[a-z]+` does):

```xml
<PreFlow name="PreFlow">
    <Request>
        <Step>
            <Condition>(proxy.pathsuffix JavaRegex "/cat")</Condition>
            <Name>SomePolicy</Name>
        </Step>
    </Request>
    <Response/>
</PreFlow>
```

`MatchesPath` treats the path as parts: `*` matches one path element, `**` matches one or many.

```xml
<PreFlow name="PreFlow">
    <Request>
        <Step>
            <Condition>(proxy.pathsuffix MatchesPath "/animals/*/wild/**")</Condition>
            <Name>SomePolicy</Name>
        </Step>
    </Request>
    <Response/>
</PreFlow>
```

### Conditional flows for backend resources

The `proxy.pathsuffix` variable is the URI after the BasePath configured in the ProxyEndpoint.

```xml
<Flow name="Apps">
    <Description>Developer apps registered in Developer Services</Description>
    <Request/>
    <Response/>
    <Condition>(proxy.pathsuffix MatchesPath "/apps") and (request.verb = "POST")</Condition>
</Flow>
```

Match `/apps` with or without a trailing slash:

```xml
<Condition>(proxy.pathsuffix JavaRegex "/apps(/?)") and (request.verb = "POST")</Condition>
```

### More examples

A condition on a RouteRule:

```xml
<RouteRule name="default">
  <!--this routing executes if the header indicates that this is an XML call. If true, the
    call is routed to the endpoint XMLTargetEndpoint-->
  <Condition>request.header.content-type = "text/xml"</Condition>
  <TargetEndpoint>XmlTargetEndpoint</TargetEndpoint>
</RouteRule>
```

A flow with a flow condition and Step conditions:

```xml
<!-- this entire flow is executed only if the request verb is a GET-->
<Flow name="GetRequests">
  <Condition>request.verb="GET"</Condition>
  <Request>
    <Step>
<!-- this policy only executes if request path includes a term like statues-->
<Condition>request.path ~ "/statuses/**"</Condition>
      <Name>StatusesRequestPolicy</Name>
    </Step>
  </Request>
  <Response>
    <Step>
<!-- this condition has multiple expressions. The policy executes if the response code status is exactly 503 or 400-->
<Condition>(response.status.code = 503) or (response.status.code = 400)</Condition>
      <Name>MaintenancePolicy</Name>
    </Step>
  </Response>
</Flow>
```

Double quotes inside a JavaRegex expression cause an `Invalid Condition` error; use the Unicode escape `\u0022` instead:

```text
request.header.Content-Type ~~ "(multipart\/related)(; *type=\u0022application\/xop\+xml\u0022)"
```

## Options / Props

### Operators named in the source

| Operator | Alternate spelling | Meaning |
|---|---|---|
| `=` | `equals` | Equals |
| `!=` | `notequals` (also `NotEquals` in the samples) | Not equal |
| `>` | `greaterthan` | Greater than |
| `<` | n/a | Used in a sample (`request.header.content-length < 4096`) |
| `~` | `Matches` | Literal or `*` wildcard match, case-sensitive; not a regular expression |
| `~~` | `JavaRegex` | Java regular expression, whole-string match, case-sensitive |
| `~/` | `MatchesPath` | Path-part match with `*` and `**` |
| `and`, `or`, `&&`, `\|\|` | `OR` also appears | Combine expressions |

### Variables named in the source

| Variable | Description |
|---|---|
| `request.verb` | HTTP verb of the request |
| `request.header.HEADER_NAME` | Any request HTTP header (all headers are stored automatically) |
| `request.queryparam.NAME` | Any request query parameter (all are stored automatically) |
| `request.path` | Used in a sample condition (`request.path ~ "/statuses/**"`) |
| `proxy.pathsuffix` | Path suffix of the request after the BasePath; always starts with `/` |
| `response.status.code` | Response HTTP status code (for example `503`) |

### `Matches` vs `JavaRegex` vs `MatchesPath` on `proxy.pathsuffix`

| Condition | Matches | Does not match |
|---|---|---|
| `Matches "/cat"` | `/cat` | `/bat`, `/dog`, `/` |
| `Matches "/*at"` | `/cat`, `/bat` | `/owl` |
| `Matches "/cat*"` | `/cat`, `/cat123`, `/cat/bird/mouse` | `/bat` |
| `JavaRegex "/c*t"` | `/ccccct` | `/cat` |
| `JavaRegex "/ca?t"` | `/cat`, `/ct` | `/caat`, `/cAt` |
| `MatchesPath "/animals/*"` | `/animals/`, `/animals/cats` | `/animals`, `/animals/cats/wild` |
| `MatchesPath "/animals/**"` | `/animals/`, `/animals/cats`, `/animals/cats/wild` | `/animals` |

## Notes

- The source video was recorded with a previous Apigee UI; the concepts still apply.
- The source also shows the Console steps for adding a conditional flow (Develop tab, Proxy endpoints, default, Add Conditional Flow with Path or Path and Verb).
- If `<` or `>` cause a validation failure (bad XML) in a condition, use the word forms of the operators (stated on the fault-handling page of the source).
- Suspected errors in the source, left out of the fences: the `reports` / `XML-to-JSON-1` flow example lacks a closing `</Flows>`; the trailing-slash JavaRegex condition `(proxy.pathsuffix JavaRegex "/cat(/?)"` lacks a closing parenthesis; the text describing `(returned_roles ~~ "*editor*")` calls it the `Matches` operator while showing `~~`.
- The source gives no variable type / permission / scope columns on this page; see the Flow variables reference for those.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/flow-variables-and-conditions (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Conditions reference: https://docs.cloud.google.com/apigee/docs/api-platform/reference/conditions-reference
- Flow variables reference: https://docs.cloud.google.com/apigee/docs/api-platform/reference/variables-reference
- Flow configuration: https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/flow-configurations

## Related

- [fault-handling.md](./fault-handling.md)
- [what-you-need-know-about-policy-errors.md](./what-you-need-know-about-policy-errors.md)
