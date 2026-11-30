---
source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/java-callout-policy
---

# JavaCallout policy

The JavaCallout policy runs custom Java for behavior not covered by Apigee policies: access message properties, get / set flow variables, run custom logic and error handling. The policy contains no code; it references a JAR resource and defines the step where it runs. Supported Java versions include Oracle JDK 11 and OpenJDK 11. Extensible policy: use might have cost or utilization implications depending on your Apigee license. Applies to Apigee and Apigee hybrid (Apigee Edge is documented separately).

## Signature / Usage

### Element reference

```xml
<JavaCallout name="MyJavaCalloutPolicy">
   <ClassName>com.example.mypolicy.MyJavaCallout</ClassName>
   <ResourceURL>java://MyJavaCallout.jar</ResourceURL>
</JavaCallout>
```

### Retrieve properties in Java code

The property value must be a string; a flow variable cannot be referenced. Configure the property:

```xml
<JavaCallout async="false" continueOnError="false" enabled="true" name="JavaCallout">
    <DisplayName>JavaCallout</DisplayName>
    <ClassName>com.example.mypolicy.MyJavaCallout</ClassName>
    <ResourceURL>java://MyJavaCallout.jar</ResourceURL>
    <Properties>
        <Property name="source">response.status.code</Property>
    </Properties>
</JavaCallout>
```

Implement this constructor on the Execution class:

Adapted (not in the official docs): `Map<string, string>` is changed to `Map<String, String>`; Java has no `string` type.

```java
public class MyJavaCallout implements Execution{
    public MyJavaCallout(Map<String, String> props){

            // Extract property values from map.
    }
    ...
}
```

### Example fault rule

```xml
<FaultRule name="JavaCalloutFailed">
    <Step>
        <Name>AM-JavaCalloutError</Name>
    </Step>
    <Condition>(fault.name Matches "ExecutionError") </Condition>
</FaultRule>
```

### Example error response

```json
{
   "fault":{
      "faultstring":"Failed to execute JavaCallout. [policy_name]",
      "detail":{
         "errorcode":"javacallout.ExecutionError"
      }
   }
}
```

## Options / Props

### \<JavaCallout\> attributes

| Attribute | Description | Default | Presence |
|---|---|---|---|
| `name` | Internal name of the policy. Letters, numbers, spaces, hyphens, underscores and periods; cannot exceed 255 characters. | N/A | Required |
| `continueOnError` | `false` returns an error when the policy fails; `true` continues the flow. If the Java code throws an exception the flow goes to fault status even when `continueOnError` is `true`; catch exceptions and set a context variable instead. | false | Optional |
| `enabled` | `true` enforces the policy; `false` turns it off. | true | Optional |
| `async` | This attribute is deprecated. | false | Deprecated |

### Elements

| Element | Description | Default | Presence | Type |
|---|---|---|---|---|
| `<DisplayName>` | Label in the proxy editor; defaults to the `name` attribute. | name | Optional | String |
| `<ClassName>` | Java class executed by the policy; must be in the JAR given by `<ResourceURL>`. | N/A | Required | String |
| `<Properties>` / `<Property>` (attribute `name` required) | Properties readable from Java at runtime; a literal string value is required, flow variables cannot be referenced. | None | Optional | String |
| `<ResourceURL>` | JAR that runs; stored at proxy scope (`/apiproxy/resources/java`), environment or organization (for reuse). Format `java://MyJavaCallout.jar`. | None | Required | String |

### Runtime errors

| Fault code | HTTP status | Cause |
|---|---|---|
| `steps.javacallout.ExecutionError` | `500` | The Java code throws an exception or returns null during execution. |

### Deployment errors

| Error name | Fault string | Occurs when |
|---|---|---|
| `ResourceDoesNotExist` | `Resource with name [name] and type [type] does not exist` | The file in `<ResourceURL>` does not exist. |
| `JavaCalloutInstantiationFailed` | `Failed to instantiate the JavaCallout Class [classname]` | The class in `<ClassName>` is not in the jar. |
| `IncompatibleJavaVersion` | `Failed to load java class [classname] definition due to - [reason]` | See fault string. |
| `JavaClassNotFoundInJavaResource` | `Failed to find the ClassName in java resource [jar_name] - [class_name]` | See fault string. |
| `JavaClassDefinitionNotFound` | `Failed to load java class [class_name] definition due to - [reason]` | See fault string. |
| `NoAppropriateConstructor` | `No appropriate constructor found in JavaCallout class [class_name]` | See fault string. |
| `NoResourceForURL` | `Could not locate a resource with URL [string]` | See fault string. |

### Fault variables

| Variable | Description | Example |
|---|---|---|
| `fault.name="fault_name"` | Last part of the fault code from the runtime errors table. | `fault.name Matches "ExecutionError"` |
| `javacallout.policy_name.failed` | `policy_name` is the policy that threw the fault. | `javacallout.JC-GetUserData.failed = true` |

### Restrictions

| Restriction |
|---|
| Most system calls are disallowed (for example internal file system reads or writes). |
| Network access through sockets: Apigee restricts access to sitelocal, anylocal, loopback and linklocal addresses. |
| The callout cannot get information about the current process, the process list, or CPU / memory utilization; such calls are unsupported and liable to be disabled. |
| Relying on Java libraries included with Apigee is not supported. |
| Do not use `io.apigee` or `com.apigee` as package names; they are reserved. |

## Notes

- Applies to Apigee and Apigee hybrid.
- Apigee recommends the JavaScript policy instead of JavaCallout, or the ServiceCallout policy for HTTP calls to remote services. Apigee applies Java permission policies to all callout code, including imported packages; code that violates a permission policy fails (see the Java permission reference).
- Packaging: place the JAR and any third-party JARs in `/resources/java`; no policy change is needed for dependent JARs. Prefer environment-scoped resources for common JARs. Do not deploy multiple copies or versions of the same JAR (for example as proxy bundle and environment resource): this can cause non-deterministic behavior from ClassLoader conflicts.
- Source inconsistency: the page says "Supported Java versions include: Oracle JDK 11 and OpenJDK 11." while the `IncompatibleJavaVersion` row says "Supported Java versions include: Oracle JDK 7/8 and OpenJDK 7/8". Both are kept as written.
- Source inconsistency: the example error response shows `"errorcode":"javacallout.ExecutionError"` while the runtime errors table lists `steps.javacallout.ExecutionError`.
- Corrected from the official docs: the constructor was written `public MyJavaCallout(Map<string, string> props)`; the Java type is `String` (`java.lang.String`), so it is `Map<String, String>`. The `...` elision is kept as in the source.
- Deprecated: `async` - "This attribute is deprecated."
- Javadoc for callout code and compile / deploy steps (Maven or javac) are linked from the source, not reproduced.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/java-callout-policy (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [javascript-policy.md](./javascript-policy.md)
- [service-callout-policy.md](./service-callout-policy.md)
