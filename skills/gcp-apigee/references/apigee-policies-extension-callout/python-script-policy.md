---
source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/python-script-policy
---

# Python Script policy

The Python Script policy adds custom Python to an API proxy flow when the out-of-the-box policies are not enough. The policy contains no code: it references a Python resource and defines the step where the script runs. Python support is Jython version 2.5.2; third-party libraries must be pure Python. Extensible policy: use might have cost or utilization implications depending on your Apigee license, and the feature may not be available in all Apigee plans. Applies to Apigee and Apigee hybrid (Apigee Edge is documented separately).

## Signature / Usage

### Python Script policy

```xml
<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Script name="Python-1">
        <DisplayName>Python-1</DisplayName>
        <ResourceURL>py://myscript.py</ResourceURL>
</Script>
```

`<ResourceURL>` specifies the Python script resource.

### Python script

Adapted (not in the official docs): `base64.encodestring(...)[:-1]` is replaced with `base64.b64encode(...)`, and the result is stored in `private.authorizationParam`.

```python
import base64

username = flow.getVariable("request.formparam.client_id")
password = flow.getVariable("request.formparam.client_secret")

base64string = base64.b64encode('%s:%s' % (username, password))
authorization = "Basic "+base64string

flow.setVariable("private.authorizationParam",authorization)
```

### Element reference

```xml
<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Script name="Python-1">
    <DisplayName>Python-1</DisplayName>
    <ResourceURL>py://myscript.py</ResourceURL>
    <IncludeURL>py://myscript_dependency.py</IncludeURL>
</Script>
```

### Example fault rule

Adapted (not in the official docs): the conditions use `ScriptEvaluationFailed` from the runtime errors table and the policy name `Python-1` defined above.

```xml
<FaultRule name="PythonScript Policy Faults">
    <Step>
        <Name>AM-CustomErrorResponse</Name>
        <Condition>(fault.name Matches "ScriptEvaluationFailed") </Condition>
    </Step>
    <Condition>(pythonscript.Python-1.failed = true) </Condition>
</FaultRule>
```

### Example error response

```text
{
  "fault": {
    "faultstring": "Execution of SetResponse failed with error: Pythonscript runtime error: "ReferenceError: "status" is not defined.\"",
    "detail": {
      "errorcode": "steps.script.ScriptExecutionFailed"
    }
  }
}
```

## Options / Props

### \<Script\> attributes

| Attribute | Description | Default | Presence |
|---|---|---|---|
| `name` | Internal name of the policy. Letters, numbers, spaces, hyphens, underscores and periods; cannot exceed 255 characters. | N/A | Required |
| `continueOnError` | `false` returns an error when the policy fails; `true` continues the flow. | false | Optional |
| `enabled` | `true` enforces the policy; `false` turns it off. | true | Optional |
| `async` | This attribute is deprecated. | false | Deprecated |

### Elements

| Element | Description | Default | Presence | Type |
|---|---|---|---|---|
| `<DisplayName>` | Label in the proxy editor; defaults to the `name` attribute. | name | Optional | String |
| `<ResourceURL>` | Main Python file, for example `py://myscript.py`; stored at proxy scope (`/apiproxy/resources/py`), environment or organization. | None | Required | String |
| `<IncludeURL>` | Python file loaded as a dependency of the main file; evaluated in listed order; repeat for more. For example `py://myscript_dependency.py`. | None | Optional | String |

### Runtime errors

| Fault code | HTTP status | Cause |
|---|---|---|
| `steps.script.ScriptEvaluationFailed` | `500` | Several types of errors, commonly NameError and ZeroDivisionError. |

### Deployment errors

| Error name | Cause |
|---|---|
| `InvalidResourceUrlFormat` | The format of the URL in `<ResourceURL>` or `<IncludeURL>` is invalid. |
| `InvalidResourceUrlReference` | `<ResourceURL>` or `<IncludeURL>` refers to a Python file that does not exist; the file must exist at proxy, environment or organization level. |

### Fault variables

| Variable | Description | Example |
|---|---|---|
| `fault.name="fault_name"` | Last part of the fault code from the runtime errors table. | `fault.name Matches "ScriptEvaluationFailed"` |
| `pythonscript.policy_name.failed` | `policy_name` is the policy that threw the fault. | `pythonscript.PythonScript-1.failed = true` |

## Notes

- Applies to Apigee and Apigee hybrid.
- Source warning: "You should limit or disable SSH access to your security resources to prevent this policy from being used to access internal files, current user info, the process list, or CPU/memory utilization."
- Upload Python files at proxy or environment level with `cURL` using the `-F` option or as a file attachment (`Content-Type` is `multipart/form-data`). You can also upload the script in the proxy editor, or place it in `/resources/py` for locally developed proxies.
- Corrected from the official docs: the fault name example and the fault rule's step condition use `ScriptExecutionFailed`, which is not in the runtime errors table (`steps.script.ScriptEvaluationFailed`); both now use `ScriptEvaluationFailed`. The fault rule's outer condition `pythonscript.PythonScript-1.failed` named no policy on this page; it now uses `pythonscript.Python-1.failed` for the policy defined above. The fault variables table keeps the source's example name `PythonScript-1`; use your own policy name.
- Source inconsistency: the example error response shows `steps.script.ScriptExecutionFailed` with a "ReferenceError" message, while the runtime errors table lists `steps.script.ScriptEvaluationFailed`; the error response is kept as written.
- Corrected from the official docs: the example Python script reads `client_secret` from the request form parameters and builds a Basic authorization value with `base64.encodestring(...)[:-1]`. `encodestring` returns lines of at most 76 characters, each ending with a newline, and `[:-1]` strips only the last newline, so a `user:password` string longer than 57 bytes produces a header value with an embedded newline (checked with Python 3.12 `base64.encodebytes`, the renamed `encodestring`). The script uses `base64.b64encode`, which inserts no newlines.
- Adapted from the official docs: the script stores the Basic credential in `private.authorizationParam` instead of `authorizationParam`. The data masking page (https://docs.cloud.google.com/apigee/docs/api-platform/security/data-masking, retrieved 2026-11-30) says you can prevent sensitive data from appearing in the Trace tool and debug sessions "by choosing a name that begins with `private.` for your custom variables."
- Deprecated: `async` - "This attribute is deprecated."
- Pricing plans that include the feature: see the Apigee pricing page.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/python-script-policy (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [javascript-policy.md](./javascript-policy.md)
- [java-callout-policy.md](./java-callout-policy.md)
