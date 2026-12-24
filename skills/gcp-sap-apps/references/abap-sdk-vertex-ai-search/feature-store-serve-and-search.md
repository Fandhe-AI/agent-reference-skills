---
source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/vertex-ai-sdk/use-feature-store
---

# Feature Store: serve features and search nearest neighbors (Agent Platform SDK for ABAP)

With a `/GOOG/CL_FEATURE_STORE` instance (on-premises or any cloud edition v1.15; SAP BTP edition v1.1; see the sync page), the SDK serves feature values from an online store for real-time applications such as product recommendations, and searches approximate nearest neighbors by entity ID or embedding. Serving depends on the online serving type of the online store: Bigtable online serving, Optimized online serving with a public endpoint, or Optimized online serving with a Private Service Connect endpoint. Nearest-neighbor search is for online stores created for optimized online serving; Feature Store then generates a public endpoint domain name for the online store.

## Signature / Usage

### Find the endpoint of the online store

Create a connection to the endpoint of the online store and map it to the service `apiinvoker:v1`. For serving, the source says to create the RFC destination for the regional endpoint, the public endpoint domain name or the Private Service Connect endpoint of the online store (depending on the online serving type). For nearest-neighbor search, the source names only the public endpoint domain name that Feature Store generates for optimized online serving; it does not describe regional or Private Service Connect endpoints for search.

- On-premises or any cloud edition: in `/GOOG/SDK_IMG` (or `SPRO` > **SAP Reference IMG**) choose **ABAP SDK for Google Cloud > Utilities > Agent Platform SDK: Get RFC information for Feature Store and Vector Search**, select **Get Feature Store Details**, enter **Google Cloud Key Name**, **Location** and **Feature Store ID**, click **Execute** and note the public endpoint domain name next to the **Host** label. Then create an RFC destination in `SM59` (**Connection Type** `G - HTTP connection to external server`, **Target Host** the endpoint domain name, **Service No.** `443`, **SSL Certificate** `DFAULT SSL Client (Standard)`) and add the service mapping entry in **ABAP SDK for Google Cloud > Basic Settings > Configure Service Mapping**.
- SAP BTP edition: create the class below in a local package, pass a valid client key, the store ID and the location, activate and execute it. The class calls `/goog/cl_aiplatform_v1`, so the client key must have a communication map entry for `aiplatform:v1` (created on the feature-store-instantiate-and-sync page of this category).

SAP BTP edition class `ZCL_GET_FEATURE_STORE_PUB_EP` (the source shows the identical class for serving and for search):

```abap
CLASS zcl_get_feature_store_pub_ep DEFINITION
PUBLIC FINAL
CREATE PUBLIC.
PUBLIC SECTION.
   INTERFACES if_oo_adt_classrun.
ENDCLASS.
CLASS zcl_get_feature_store_pub_ep IMPLEMENTATION.
METHOD if_oo_adt_classrun~main.
   DATA lv_ckey        TYPE /goog/keyname.
   DATA lv_location_id TYPE string.
   DATA lv_fsid        TYPE string.
   DATA lv_project_id  TYPE string.
   DATA lv_msg         TYPE string.

   "TODO:Developer - Pass relevant values
   lv_ckey = 'CLIENT_KEY'.
   lv_fsid = 'FEATURE_ONLINE_STORE_NAME'.
   lv_location_id = 'LOCATION_ID'.
   TRY.
      DATA(lo_aip) = NEW  /goog/cl_aiplatform_v1( iv_key_name = lv_ckey ).
      lv_project_id = lo_aip->gv_project_id.
      " Call API method: aiplatform.projects.locations.featureOnlineStores.get
      lo_aip->get_feature_online_stores( EXPORTING iv_p_projects_id              = lv_project_id
                                                   iv_p_locations_id             = lv_location_id
                                                   iv_p_feature_online_stores_id = lv_fsid
                                          IMPORTING es_output                     = DATA(ls_output)
                                                   ev_ret_code                   = DATA(lv_ret_code)
                                                   ev_err_text                   = DATA(lv_err_text) ).
      IF lo_aip->is_success( lv_ret_code ) = abap_true.
         out->write( | Public endpoint is| ).
         out->write( ls_output-dedicated_serving_endpoint-public_endpoint_domain_name ).
      ENDIF.
      CATCH /goog/cx_sdk INTO DATA(lo_cx_sdk).
      lv_msg = lo_cx_sdk->get_text( ).
      out->write( |Exception occurred, reason: { lv_msg }| ).
   ENDTRY.
ENDMETHOD.
ENDCLASS.
```

The output, which is the public endpoint of your online store, uses this format:

```text
xxxxxxxxxx.LOCATION_ID-PROJECT_ID.featurestore.vertexai.goog
```

On SAP BTP, create a communication system whose **Host name** is that public endpoint (**Port** `443`, outbound authentication method **None**), a communication arrangement for the scenario **Authentication using Workload Identity Federation (`/GOOG/COM_SDK_SRV`)**, and a client key in **Google SDK: Main Configuration** (authentication type **W (Workload Identity Federation)**) with the communication map entries listed under Options / Props. The Fiori and SAP GUI click-paths are summarized, not reproduced.

### Fetch feature values

An entity is an item you track features for, such as a customer or a product. `SERVE_FEATURE_VALUES` fetches feature values for a single entity ID.

```abap
DATA(lt_features) = lo_client->serve_feature_values(
                         iv_feature_view_id = 'FEATURE_VIEW_NAME'
                             it_entity_id       = 'ENTITY_ID'
                )->get_features( ).
```

### Retrieve nearest neighbor matches of an embedding

`SEARCH_USING_EMBEDDINGS`:

```abap
DATA(lt_embeddings) = VALUE /goog/cl_aiplatform_v1=>ty_t_/goog/num_float( EMBEDDING_DATA ).

DATA(lt_neighbours) = lo_client->search_using_embeddings(
  EXPORTING
    iv_feature_view_id = 'FEATURE_VIEW_NAME'
    it_embeddings      = lt_embeddings
    is_search_params   = VALUE #( neighbor_count     = 'NEIGHBOR_COUNT'
                                  return_full_entity = 'RETURN_FULL_ENTITY' )
)->get_neighbours( ).
```

### Retrieve nearest neighbor matches of an entity

`SEARCH_USING_ENTITY`:

```abap
DATA(lt_neighbours) = lo_client->search_using_entity(
  EXPORTING
    iv_feature_view_id = 'FEATURE_VIEW_NAME'
    iv_entity_id       = 'ENTITY_ID'
    is_search_params   = VALUE #( neighbor_count     = 'NEIGHBOR_COUNT'
                                  return_full_entity = 'RETURN_FULL_ENTITY' )
)->get_neighbours( ).
```

## Options / Props

### Service mapping entry (on-premises or any cloud edition)

| Name | Service Name | RFC Destination |
| --- | --- | --- |
| Client key for authentication. | `apiinvoker:v1` | Name of the RFC destination. |

### SAP BTP communication map (verification table)

| Service name | Communication scenario | Communication arrangement |
| --- | --- | --- |
| `authentication` | `/GOOG/SDK_COM_WIF` | Communication arrangement that you've created for the `XSUAA` service. |
| `aiplatform:v1` | `/GOOG/COM_SDK_SRV` | Communication arrangement that you've set by using the communication system that contains the regional endpoint for `AI PLATFORM`. |
| `apiinvoker:v1` | `/GOOG/COM_SDK_SRV` | Communication arrangement that you've set up by using the communication system for the public endpoint for the Feature Store serving in the previous step. |

### Placeholders

| Placeholder | Description |
| --- | --- |
| `FEATURE_VIEW_NAME` | The name of the feature view from which to serve values or search for approximate nearest neighbor matches |
| `ENTITY_ID` | Serving: the value of the ID column in the feature record whose latest feature values are served; alternatively an array of parts to construct the Entity ID, with the ID columns in the same order as defined in the feature view. Search: the entity for which to retrieve matches |
| `EMBEDDING_DATA` | The embedding to match; an array of float values |
| `NEIGHBOR_COUNT` | Number of approximate nearest neighbors to retrieve |
| `RETURN_FULL_ENTITY` | Optional. `ABAP_TRUE` includes the features for the entities in the response. The default value is `ABAP_FALSE` |
| `CLIENT_KEY`, `FEATURE_ONLINE_STORE_NAME`, `LOCATION_ID` | As on the sync page (BTP class `ZCL_GET_FEATURE_STORE_PUB_EP`) |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/vertex-ai-sdk/use-feature-store (on-premises or any cloud edition v1.15) and https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/vertex-ai-sdk/use-feature-store (SAP BTP edition v1.1); retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0.
- Edition differences: the ABAP calls are identical. Only the endpoint lookup and connection setup differ (SAP GUI utility + RFC destination on-premises; class `ZCL_GET_FEATURE_STORE_PUB_EP` + communication system / arrangement / map on SAP BTP).
- Source inconsistency (SAP BTP): the step that creates the client key says to add a communication map entry for `aiplatform:v1`, while the verification table that follows requires `authentication`, `aiplatform:v1` and `apiinvoker:v1` (the latter for the public endpoint). The step text names the scenario `/GOOG/COM_SDK_SRV` for the WIF arrangement, while the table lists `/GOOG/SDK_COM_WIF` for `authentication`. Both left verbatim.
- In the endpoint-format block, `LOCATION_ID` is the region where your online store is located and `PROJECT_ID` is the project ID of the Google Cloud project where it is located.
- Source uses `DFAULT SSL Client (Standard)`; kept verbatim. Optimized online serving over Private Service Connect: this applies to the serving procedure only; the source tells you to create the RFC destination for the regional endpoint, public endpoint domain name or Private Service Connect endpoint of the online store. The nearest-neighbor search procedure names only the public endpoint domain name.
- Details of serving: https://docs.cloud.google.com/vertex-ai/docs/featurestore/latest/serve-feature-values. Feature Store itself is covered by the gcp-agent-platform-ml skill and Agent Platform by gcp-agent-platform.
- Source inconsistency (suspected, left verbatim): the embeddings sample uses the type `/goog/cl_aiplatform_v1=>ty_t_/goog/num_float`, which has a namespace prefix in the middle of the type name, and the placeholder `EMBEDDING_DATA`. The class reference was not collected, so the exact table type name is not confirmed; check `/GOOG/CL_AIPLATFORM_V1` in your system before using the sample.
- Search for nearest neighbors on a vector index (rather than a feature view) is on the vector search query page of this category.
- Class reference not collected: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/reference/overview (BTP: https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/reference/overview).
- Lifecycle: Optimized online serving is deprecated. The Feature Store documentation says: "Beginning on May 17, 2026, no new features will be added and only critical patches will be provided. On February 17, 2027, the capability will be fully sunset and APIs will no longer be available" (https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/online-serving-types, retrieved 2026-11-28; covered by the gcp-agent-platform-ml skill). Serve feature values from Bigtable online serving instead, and use Vector Search for embeddings search.
- On-premises or any cloud edition 1.16 and later: dialog and background users who call Google Cloud APIs need authorization object `S_RFC_ADM` with `ACTVT = 03` (display) on each configured RFC destination. Only this point was added from the newer source; the rest of the page is as of its own retrieval date.
- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/install-config (RFC destination authorization, v1.16; retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0).

## Related

- [feature-store-instantiate-and-sync.md](./feature-store-instantiate-and-sync.md)
- [vector-search-query.md](./vector-search-query.md)
