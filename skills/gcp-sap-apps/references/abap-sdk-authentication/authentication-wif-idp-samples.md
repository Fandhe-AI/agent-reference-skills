---
source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/authentication-wif
---

# Workload Identity Federation: external IdP sample classes (AWS, Azure)

Sample child classes of `/GOOG/CL_AUTH_WIF_BASE` from the on-premises or any cloud edition (v1.16) documentation. Each redefines `GET_EXT_IDP_TOKEN` to fetch a security token from the IdP and fill `CV_TOKEN` and `CV_TOKEN_TYPE`. Setup steps and the client key fields are in `authentication-wif.md`.

## Signature / Usage

### AWS: dynamic credential retrieval

The AWS sample signs an AWS STS `GetCallerIdentity` request (AWS Signature Version 4, `AWS4-HMAC-SHA256`) in `GET_EXT_IDP_TOKEN`, sets `cv_token_type` to `urn:ietf:params:aws:token-type:aws4_request`, and reads the instance credentials in the private method `FETCH_DYNAMIC_AWS_CREDS` below (IMDSv2 session token, then IAM role name, then credentials). In the source, the AWS Region is set in `GET_EXT_IDP_TOKEN` by `lv_region = '<Populate your AWS Region>'.   "Example: 'us-east-1'`. The class definition is shown in `authentication-wif.md`.

The block below is a fragment: it starts at the signature comment of `FETCH_DYNAMIC_AWS_CREDS` and does not include the `CLASS ZCL_AUTH_WIF_AWS IMPLEMENTATION.` statement or the `GET_EXT_IDP_TOKEN` method (where `lv_region` and the signing are done). Those parts are in the source page (https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/authentication-wif) and are not reproduced here, so the block cannot be activated as is.

```abap
* <SIGNATURE>---------------------------------------------------------------------------------------+
* | Static Private Method ZCL_AUTH_WIF_AWS=>FETCH_DYNAMIC_AWS_CREDS
* +-------------------------------------------------------------------------------------------------+
* | [<-->] PC_AWS_CREDS                   TYPE        T_AWS_CREDS_FETCH
* | [<-()] RV_SUCCESS                     TYPE        FLAG
* +--------------------------------------------------------------------------------------</SIGNATURE>
  METHOD fetch_dynamic_aws_creds.
    DATA: lo_http       TYPE REF TO if_http_client,
          lv_imds_token TYPE string,
          lv_role       TYPE string.

    " Phase 1: Get IMDSv2 Session Token (Security Requirement)
    cl_http_client=>create_by_url( EXPORTING url = 'http://169.254.169.254/latest/api/token'
                                   IMPORTING client = lo_http ).
    lo_http->request->set_method( 'PUT' ).
    lo_http->request->set_header_field( name = 'X-aws-ec2-metadata-token-ttl-seconds' value = '21600' ).
    lo_http->send( ). lo_http->receive( ).
    lv_imds_token = lo_http->response->get_cdata( ). lo_http->close( ).

    " Phase 2: Get IAM Role name
    cl_http_client=>create_by_url( EXPORTING url = 'http://169.254.169.254/latest/meta-data/iam/security-credentials/'
                                   IMPORTING client = lo_http ).
    lo_http->request->set_header_field( name = 'X-aws-ec2-metadata-token' value = lv_imds_token ).
    lo_http->send( ). lo_http->receive( ).
    lv_role = lo_http->response->get_cdata( ). lo_http->close( ).

    " Phase 3: Retrieve actual credentials into me->gs_aws_creds
    cl_http_client=>create_by_url( EXPORTING url = |http://169.254.169.254/latest/meta-data/iam/security-credentials/{ lv_role }|
                                   IMPORTING client = lo_http ).
    lo_http->request->set_header_field( name = 'X-aws-ec2-metadata-token' value = lv_imds_token ).
    lo_http->send( ). lo_http->receive( ).

    /ui2/cl_json=>deserialize( EXPORTING json = lo_http->response->get_cdata( )
                               CHANGING data = pc_aws_creds ).
    lo_http->close( ).
    rv_success = abap_true.

  ENDMETHOD.
ENDCLASS.
```

### Azure

The Azure sample reads a token from the Azure instance metadata endpoint with the header `Metadata: true` and returns it as type `urn:ietf:params:oauth:token-type:jwt`. Replace `<APP_ID_URI>` in the URL with the Application ID URI of the application you configured for workload identity federation (the source's own comment says so).

```abap
class ZCL_AUTH_WIF_AZURE definition
  public
  inheriting from /GOOG/CL_AUTH_WIF_BASE
  final
  create public .

public section.
protected section.

  methods GET_EXT_IDP_TOKEN
    redefinition .
private section.
ENDCLASS.



CLASS ZCL_AUTH_WIF_AZURE IMPLEMENTATION.


  METHOD GET_EXT_IDP_TOKEN.
**********************************************************************
*  Copyright 2024 Google LLC                                         *
*                                                                    *
*  Licensed under the Apache License, Version 2.0 (the "License");   *
*  you may not use this file except in compliance with the License.  *
*  You may obtain a copy of the License at                           *
*      https://www.apache.org/licenses/LICENSE-2.0                   *
*  Unless required by applicable law or agreed to in writing,        *
*  software distributed under the License is distributed on an       *
*  "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND,      *
*  either express or implied.                                        *
*  See the License for the specific language governing permissions   *
*  and limitations under the License.                                *
**********************************************************************

    TYPES:
      BEGIN OF t_azure_resp,
        access_token TYPE string,
      END OF t_azure_resp.

    DATA: lo_client TYPE REF TO if_http_client.

    DATA: lv_url type string.
    lv_url = 'http://169.254.169.254/metadata/identity/oauth2/token?resource=<APP_ID_URI>&api-version=2018-02-01'.
    "Replace <APP_ID_URI> with the value of Application ID URI of the application that you've configured for workload identity federation.

    cl_http_client=>create_by_url(
       EXPORTING
         url                        = lv_url
       IMPORTING
         client                     = lo_client
       EXCEPTIONS
         argument_not_found         = 1
         plugin_not_active          = 2
         internal_error             = 3
         pse_not_found              = 4
         pse_not_distrib            = 5
         pse_errors                 = 6
         oa2c_set_token_error       = 7
         oa2c_missing_authorization = 8
         oa2c_invalid_config        = 9
         oa2c_invalid_parameters    = 10
         oa2c_invalid_scope         = 11
         oa2c_invalid_grant         = 12
         OTHERS                     = 13 ).

    IF sy-subrc <> 0.
      RETURN.
    ENDIF.

    lo_client->request->set_method( 'GET' ).
    lo_client->request->set_header_field( name = 'Metadata' value = 'true' ).

    lo_client->send(
      EXCEPTIONS
        http_communication_failure = 1
        http_invalid_state         = 2
        http_processing_failed     = 3
        http_invalid_timeout       = 4
        OTHERS                     = 5 ).

    lo_client->propertytype_logon_popup = lo_client->co_disabled.

    lo_client->receive(
      EXCEPTIONS
      http_communication_failure = 1
      http_invalid_state         = 2
      http_processing_failed     = 3 ).

    DATA: lv_json TYPE string.

    lv_json = lo_client->response->get_cdata( ).

    DATA: ls_azure_resp TYPE t_azure_resp.

    /goog/cl_json=>deserialize(
      EXPORTING
        json             = lv_json
      CHANGING
        data             = ls_azure_resp ).
    cv_token = ls_azure_resp-access_token.
    cv_token_type = 'urn:ietf:params:oauth:token-type:jwt'.

  ENDMETHOD.
ENDCLASS.
```

## Notes

- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/authentication-wif (on-premises or any cloud edition v1.16; retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0).
- The AWS block is a contiguous run of the source's single AWS code block (the `FETCH_DYNAMIC_AWS_CREDS` method and the closing `ENDCLASS.`); the long `GET_EXT_IDP_TOKEN` implementation (AWS SigV4 canonical request, HMAC chain, `Authorization` header, `x-goog-cloud-target-resource` header) is omitted for length. Read it in the source before using the class.
- The AWS and Azure samples call the instance metadata endpoint `169.254.169.254` over plain `http://`; that is a link-local metadata address on the host, as the source writes it. The class returns IdP credentials and tokens, so protect the class, its transport and who may execute it.
- In the source the AWS `lv_region` line holds a `<Populate your AWS Region>` placeholder, and the Azure URL holds `<APP_ID_URI>`; both must be replaced before activation.
- The Azure sample's `receive` error handling and `sy-subrc` checks are as the source writes them.
- Class name prefixes `ZCL_` mean customer-namespace classes; they are examples, not delivered by the SDK.

## Related

- [authentication-wif.md](./authentication-wif.md)
- [authentication-overview.md](./authentication-overview.md)
