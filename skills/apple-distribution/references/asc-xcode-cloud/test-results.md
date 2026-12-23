# Test Results (ciTestResults)

The outcome of a single test case executed during a test action, including its pass/fail status and duration.

## Signature / Usage

```bash
# Read a test result
GET https://api.appstoreconnect.apple.com/v1/ciTestResults/{id}
```

## Options / Props

| Attribute | Description |
|-----------|--------------|
| `className` | Test class name |
| `name` | Test method/case name |
| `status` | Pass/fail/skip status |
| `message` | (no description in the source) |
| `fileSource` | Source file location of the test |
| `destinationTestResults` | Per destination: `uuid`, `deviceName`, `osVersion`, `status`, `duration` |

## Notes

- This resource supports JSON web tokens with a lifetime of up to six months
- List test results for a build action via `GET /v1/ciBuildActions/{id}/testResults`
- Source: https://developer.apple.com/sample-code/app-store-connect/app-store-connect-openapi-specification.zip (version 4.6.1) (fetched 2026-12-24)

## Related

- [Build Actions](./build-actions.md)
