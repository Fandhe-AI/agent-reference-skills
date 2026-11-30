---
source: https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/flow-configurations
---

# Conditional Flow Configuration

In a conditional flow, policies run only if the flow's condition evaluates to `true` (unlike PreFlow and PostFlow, which always run). This page applies to Apigee and Apigee hybrid (Apigee Edge is documented separately).

## Signature / Usage

### Example 1: a flow for any HTTP GET request

```text
<ProxyEndpoint name="default">
  <PreFlow>
    <Request/>
    <Response/>
  </PreFlow>
  <Flows>
    <Flow name="Flow-1">
      <Condition>request.verb="GET"</Condition>
      <Request/>
      <Response/>
    </Flow>
  </Flows>
  <PostFlow>
    <Request/>
    <Response/>
  </PostFlow>
  ...
</ProxyEndpoint>
```

### Example 2: flows per resource

An API with weather resources is called with URLs of this form:

```text
http://myAPIs.myCo.com/weather/reports
```

```text
http://myAPIs.myCo.com/weather/forecasts
```

Conditional flows mapped to those resources use the `proxy.pathsuffix` flow variable:

```text
<ProxyEndpoint name="default">
  <PreFlow>
    <Request/>
    <Response/>
  </PreFlow>
  <Flows>
    <Flow name="Flow-1">
      <Condition>(proxy.pathsuffix MatchesPath "/reports")</Condition>
      <Request/>
      <Response/>
    </Flow>
    <Flow name="Flow-2">
      <Condition>(proxy.pathsuffix MatchesPath "/forecasts")</Condition>
      <Request/>
      <Response/>
    </Flow>
  </Flows>
  <PostFlow>
    <Request/>
    <Response/>
  </PostFlow>
  ...
</ProxyEndpoint>
```

## Options / Props

| Item | Detail |
|---|---|
| Executed flows | Only one conditional flow is executed per segment: the first flow whose condition evaluates to `true` |
| Operators | `\|\|` (OR) and `&&` (AND) |
| Precedence | The two official pages disagree (see Notes): this page says `\|\|` has higher precedence than `&&`, so ` A && B \|\| C && D` is evaluated as `A && (B \|\| C) && D`; the conditions reference says Java operator precedence is used, where `&&` binds tighter than `\|\|` (`(A && B) \|\| (C && D)`). Always write the parentheses so the grouping does not depend on either rule. |
| `request.verb` | Flow variable used in Example 1 |
| `proxy.pathsuffix` | Flow variable holding the suffix portion of the URL used to access the API proxy (Example 2) |

## Notes

- Parenthesize expressions to change the operator precedence.
- UI steps (Develop tab > Proxy endpoints > default > add conditional flow with Path and verb; then attach a Quota policy to `Flow-1` so that it is enforced for `GET` requests only) are in the source; the Console steps are omitted here.
- Source inconsistency: the UI steps say "If you don't want to include a path condition, simply enter **/** in the **Path** field, as shown below. This will be matched for any request." The generated `<Condition>` is shown only as an image. The `MatchesPath` description (https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/flow-variables-and-conditions#matchespath, retrieved 2026-11-30) matches a path element by element ("The single asterisk matches one path element. The double asterisk matches one or many path elements."), so a condition `(proxy.pathsuffix MatchesPath "/")` does not match a suffix with path elements such as `/animals/cats`. Check the `<Condition>` that the UI writes in the text editor; for a flow on every `GET` request, use a verb-only condition as in Example 1.
- With the Quota example, requests of other types do not contribute to the maximum number of requests in the Quota policy.
- The `ProxyEndpoint` fences are shown as `text` because the source blocks contain `...` elisions; the URL fences are not XML.
- Source inconsistency: this page says "by default, the `||` operator has higher precedence than the `&&` operator" (https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/flow-configurations, retrieved 2026-11-30), while the conditions reference (https://docs.cloud.google.com/apigee/docs/api-platform/reference/conditions-reference, retrieved 2026-11-30) says that Java precedence (https://docs.oracle.com/javase/tutorial/java/nutsandbolts/operators.html) is used for operators; in Java, `&&` has higher precedence than `||`. The Precedence row states both and recommends explicit parentheses. See conditions-reference.md.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/flow-configurations (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [what-are-flows.md](./what-are-flows.md)
- [attaching-policy-proxyendpoint-or-targetendpoint-flow.md](./attaching-policy-proxyendpoint-or-targetendpoint-flow.md)
