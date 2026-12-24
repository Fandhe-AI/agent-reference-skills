---
source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/developer
---

# ABAP SDK code constructs: client stub, constructor, API methods and data types

How an ABAP program or class talks to a Google Cloud API through the ABAP SDK for Google Cloud (on-premises or any cloud edition v1.16 and SAP BTP edition v1.1; the text is the same unless an edition is named). Intended for SAP ABAP developers.

## Signature / Usage

### Single-window of interaction

Each Google Cloud API enabled in the SDK is represented by one ABAP class (the API client stub) in the package `/GOOG/CLIENT`. Each public method of the class corresponds to one Google Cloud API method and has `IMPORTING` and `EXPORTING` parameters; the class also contains custom data types that map to the API schema definitions and are used to build those parameters. The corresponding ABAP class is the only interaction point with an API ("Single-window of interaction"). The interaction flow for calling an API method is:

1. Connect to an API.
2. Construct an input request using the ABAP types.
3. Call an API method.
4. Parse errors and exceptions.
5. Read the response using the ABAP types.

A typical client stub has three sections: the ABAP types that map to the API schemas, the constants and attributes for internal or external usage, and the API methods for interacting with API resources. The SDK provides HTTP communication, request marshaling (ABAP types to JSON), error and exception handling, unmarshalling of the response (JSON to ABAP types) and local error logging.

### Constructor

Every API class has a constructor with this pattern.

Adapted (not in the official docs): the source ends the `iv_log_subobj` line with a period, which ends the statement before `RAISING`; the period is removed so that `RAISING` belongs to the declaration.

```abap
    METHODS constructor
      IMPORTING
        !iv_key_name   TYPE /goog/keyname OPTIONAL "Google Cloud Key Name
        !iv_log_obj    TYPE balobj_d OPTIONAL      "Application log: Object name
        !iv_log_subobj TYPE balsubobj OPTIONAL     "Application log: Subobject
      RAISING
        /goog/cx_sdk .                 "Exception Classes
```

### API method naming

An API method is an action on a resource. Its description follows `<resource>.<method_verb>`, for example `pubsub.projects.topics.get` (`projects.topics` is the resource name, `get` the action). The ABAP method name follows `<method_verb>_<resource>`, for example `GET_TOPICS`.

### Check the result of a call

Use `IS_SUCCESS` with `ev_ret_code`; generally `2XX` is success.

Adapted (not in the official docs): the source writes `ELSE` without the closing period, which does not compile; `ELSE.` is used here.

```abap
IF lo_client->is_success( ev_ret_code ).
   "Success: Implement custom code
   ELSE.
   "Handle the HTTP error status code
ENDIF.
```

## Options / Props

### Constructor importing parameters

| Parameter name | Type | Required/Optional | Description |
| --- | --- | --- | --- |
| `iv_key_name` | `/GOOG/KEYNAME` | Required | Client key from the configuration used to create a connection to Google Cloud. |
| `iv_log_obj` | `balobj_d` | Optional | Application log object used to store SDK-generated errors. |
| `iv_log_subobj` | `balsubobj` | Optional | Application log subobject used to store SDK-generated errors. |

### API method importing parameters

All are optional and depend on the API method.

| Parameter name | Type | Category | Description |
| --- | --- | --- | --- |
| `iv_q_<name>` (`0` to `n`) | String | Query parameters | Appended to the API endpoint after `?`; used to define sort, pagination or filter. |
| `iv_p_<name>` (`0` to `n`) | String | Path parameters | Part of the endpoint; point to specific REST API resources. |
| `is_input` (`0` to `1`) | `TY_<CODE>` (class type) | Input structure parameters | Request body as a fully typed structure converted to JSON by the API class (no JSON handling needed). Example: type `/GOOG/CL_PUBSUB_V1=>TY_041` maps to the REST resource `Topic` and is passed as the JSON payload to `CREATE_TOPICS`. A method has at most one request body parameter; some have none. |

On-premises or any cloud edition 1.16 and later: all API client stubs automatically encode spaces and special characters in the path parameters `iv_p_*` and the query parameters `iv_q_*`, `it_q_*` and `ADD_COMMON_QPARAM`. Don't encode them yourself; remove existing `cl_http_utility=>escape_url` calls before upgrading, or requests fail with double-encoding `HTTP 400` or `HTTP 404` errors. With version 1.15 and earlier, escape a Cloud Storage object name that contains spaces before passing it to `DELETE_OBJECTS` (see `troubleshooting-on-premises-or-any-cloud.md` in the install and configuration category). The What's new entry is for the on-premises or any cloud edition only.

### API method exporting parameters

| Parameter name | Type | Category | Description |
| --- | --- | --- | --- |
| `es_raw` | data | Raw output | The JSON response (error or success) returned by the API method; map to a `String` variable. For other response types (for example `xstring` for file output of `/goog/cl_storage_v1->get_objects( )`) it returns an appropriate value. For advanced troubleshooting or advanced API scenarios. |
| `es_output` | `TY_<CODE>` (class type) | Output structure | JSON response deserialized into an ABAP structure; the primary way to read responses. |
| `ev_ret_code` | I (Integer) | Return code | Verifies whether the API method execution succeeded. |
| `ev_err_text` | String | Error text | Error message if the call failed. |
| `es_err_resp` | Error type = CHAR 60, Error description = STRING | Error response | Additional information about the error. |

### Class type

The SDK provides ABAP types and related table types that map to the JSON schema expected by the APIs; they are available as class types in every API class, for example `TY_041` in `/GOOG/CL_PUBSUB_V1` maps to the REST resource `Topic` passed to `CREATE_TOPICS`. `ABAP Doc` comments on all client API classes describe the class types in ABAP Development Tools (ADT).

### Data type mapping

`type` / `format` values of the Google APIs Discovery Service and the ABAP data type used.

| Type value | Format value | ABAP data type | Meaning |
| --- | --- | --- | --- |
| any |  | `TYPE REF TO DATA` | The property may have any type. |
| array |  | `TABLE TYPE WITH NON UNIQUE KEYS` | An array of values; `items` gives the schema of the values. |
| boolean |  | `ABAP_BOOL` (on-premises or any cloud) / `ABAP_BOOLEAN` (SAP BTP) | "true" or "false". |
| integer | int32 | `INT4` | 32-bit signed integer, -2,147,483,648 to 2,147,483,647. |
| integer | uint32 | `INT4` | 32-bit unsigned integer, 0 to 4,294,967,295. |
| number | double | `/GOOG/NUM_DOUBLE` (string) | Double-precision 64-bit IEEE 754 floating point. |
| number | float | `/GOOG/NUM_FLOAT` (string) | Single-precision 32-bit IEEE 754 floating point. |
| object |  | `TYPES` | A JavaScript object. |
| string |  | `STRING` | An arbitrary string. |
| string | byte | `STRING` | Padded base64-encoded bytes, URL and filename safe alphabet ("base64url", RFC 4648). |
| string | date | `STRING` | RFC 3339 date `YYYY-MM-DD`. |
| string | date-time | `STRING` | RFC 3339 timestamp in UTC, `yyyy-MM-ddTHH:mm:ss.SSSZ`; ".SSS" optional. |
| string | google-datetime | `STRING` | RFC 3339 timestamp in UTC, `yyyy-MM-ddTHH:mm:ss.SSSZ`; ".SSS" optional. |
| string | google-duration | `STRING` | Number of seconds with suffix "s", nanoseconds as fractional seconds; the period is always the decimal point. |
| string | google-fieldmask | `STRING` | Field names separated by a comma, in lower-camel naming. |
| string | int64 | `STRING` | 64-bit signed integer, -9,223,372,036,854,775,808 to 9,223,372,036,854,775,807. |
| string | uint64 | `STRING` | 64-bit unsigned integer, 0 to (2^64)-1. |

## Notes

- Source (on-premises or any cloud edition v1.16): https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/developer (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source (SAP BTP edition v1.1): https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/developer (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the source's constructor block writes `!iv_log_subobj TYPE balsubobj OPTIONAL.    "Application log: Subobject` followed by `RAISING /goog/cx_sdk .`; the period after `OPTIONAL` ends the `METHODS` statement and leaves `RAISING` orphaned, so this page removes it. The source's `IS_SUCCESS` example writes `ELSE` without a period; this page uses `ELSE.`.
- Edition differences: the data type `boolean` is `ABAP_BOOL` in the on-premises or any cloud source and `ABAP_BOOLEAN` in the SAP BTP source. Everything else on this page is identical in both sources.
- Source inconsistency: the constructor block names the parameters `iv_log_obj` and `iv_log_subobj`, but the source's parameter table calls them `iv_log_object` and `iv_log_subobject` (this page's table uses the code names).
- Source inconsistency: the source's exporting-parameter table lists `ev_err_resp` (this page's table uses `es_err_resp`), but the quickstarts and the source's error-handling text use `es_err_resp`; the source also writes `ev_error_text` in one list where the table and the code use `ev_err_text`.
- The parameter name `es_err_resp` is a structure with the fields `error_description` and `error`; see `abap-sdk-developer-errors-and-logging` in this category.
- The source also shows illustrations (omitted). The ABAP SDK class reference is not collected: for the on-premises or any cloud edition see https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/reference/overview, for the SAP BTP edition https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/reference/overview.
- Google API design guide: https://docs.cloud.google.com/apis/design; the Google API Explorer (https://developers.google.com/apis-explorer) lets you try API methods without code, to study the parameters you pass to the corresponding ABAP methods.
- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/whats-new#version-1-16 (What's new, version 1.16; retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0).

## Related

- [abap-sdk-developer-errors-and-logging.md](./abap-sdk-developer-errors-and-logging.md)
- [abap-sdk-developer-tools-and-customization.md](./abap-sdk-developer-tools-and-customization.md)
- [implement-gcs-sap-content-repository.md](./implement-gcs-sap-content-repository.md)
