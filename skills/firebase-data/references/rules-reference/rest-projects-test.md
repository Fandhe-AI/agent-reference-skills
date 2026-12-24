---
source: https://firebase.google.com/docs/reference/rules/rest/v1/projects/test
---

# projects.test

Checks the syntax of rules and runs test cases against them.

## Signature / Usage

```http
POST /v1/{name=projects/**}:test
```

Request body:

```text
{
  "source": {
    object (Source)
  },
  "testSuite": {
    object (TestSuite)
  }
}
```

An item of `testSuite.testCases[]`:

```text
{
  "expectation": enum (Expectation),
  "request": value,
  "resource": value,
  "functionMocks": [
    {
      object (FunctionMock)
    }
  ],
  "pathEncoding": enum (PathEncoding),
  "expressionReportLevel": enum (ExpressionReportLevel)
}
```

Example of a source that lets users write images under their own ID:

Adapted (not in the official docs): the bucket path, the version line, the regular expressions and the content type property are corrected. See Notes.

```
rules_version = '2';
service firebase.storage {
  match /b/{bucket}/o {
    match /users/{userId}/images/{imageName} {
      allow write: if request.auth != null
          && userId == request.auth.uid
          && (imageName.matches('.*[.]png')
          || imageName.matches('.*[.]jpg'))
          && request.resource.contentType.matches('image/.*');
    }
  }
}
```

## Options / Props

### TestCase

| Field | Description |
| --- | --- |
| `expectation` | `ALLOW` or `DENY` |
| `request` | `auth.uid`, `auth.token`, `headers`, `method`, `params`, `path`, `time`, and what the service adds |
| `resource` | Stored value before the request |
| `functionMocks[]` | `function`, `args[]` (`exactValue` or `anyValue`), `result` (`value` or `undefined`) |
| `pathEncoding` | `URL_ENCODED` (default) or `PLAIN` |
| `expressionReportLevel` | `NONE` (default), `FULL`, `VISITED` |

### Response

| Field | Description |
| --- | --- |
| `issues[]` | `sourcePosition`, `description`, `severity` (`DEPRECATION`, `WARNING`, `ERROR`) |
| `testResults[].state` | `SUCCESS` or `FAILURE` |
| `testResults[].debugMessages[]` | Problems of the mocks, and runtime errors |
| `testResults[].errorPosition` | Position of the main runtime error |
| `testResults[].functionCalls[]` | Calls of service functions with their arguments |
| `testResults[].visitedExpressions[]` | Position and value of the permission expressions |
| `testResults[].expressionReports[]` | `sourcePosition`, `values[]` (`value`, `count`), `children[]` |

`sourcePosition` has `fileName`, `line` (from 1), `column`, `currentOffset` and `endOffset`.

## Notes

- Tests through this API use production databases and buckets and can cost money. Google recommends the Local Emulator Suite. See [Unit tests](../rules/unit-tests.md).
- An issue with the severity `ERROR` prevents the test run. The results have the order of the test cases.
- Without a mock, a service function such as `get()` returns an error.
- Rules deny by default, so a `DENY` expectation is met when the evaluation ends with an error. Read `errorPosition` to see whether the denial has the reason you expect.
- `VISITED` and `FULL` reports can contain user data from the request.
- Corrected: the official example matches `/users/...` directly under the service, but Cloud Storage paths start with `/b/{bucket}/o`. It uses `'*.png$'`, which is not a valid RE2 expression, and `'^image/'`, which cannot match because `matches()` tests the whole string. It reads `resource.mimeType`; the file being uploaded is `request.resource` and the property is `contentType`.
- Source: https://firebase.google.com/docs/storage/security/rules-conditions (path, request.resource and contentType, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/reference/rules/rules.String (matches(), retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/reference/rules/rest/v1/projects/test (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Firebase Rules REST API](./rest.md)
- [Storage rule conditions](../storage/security-rules-conditions.md)
